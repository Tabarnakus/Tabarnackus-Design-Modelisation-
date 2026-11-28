"""Fetch the GLO-30 tiles and assemble the working terrain."""

import hashlib
import json
import subprocess
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from pathlib import Path

import numpy as np
from osgeo import gdal
from scipy import ndimage

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "cache"
OUT = ROOT / "out"
ATTR = (
    "Produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 "
    "and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS "
    "by the European Union and ESA; all rights reserved."
)


@lru_cache(maxsize=1)
def expected_hashes():
    entries = (ROOT / "inputs" / "dem_sha256.txt").read_text().splitlines()
    return {entry.split()[1]: entry.split()[0] for entry in entries}


def valid_tile(path, name):
    with path.open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest() == expected_hashes()[name]


def download_tile(name):
    path = CACHE / (name + ".tif")
    if not path.exists() or not valid_tile(path, path.name):
        url = f"https://copernicus-dem-30m.s3.amazonaws.com/{name}/{name}.tif"
        temp = path.with_suffix(".part")
        subprocess.run(
            ["curl", "-fsSL", "--retry", "3", "--max-time", "300", "-o", str(temp), url], check=True
        )
        subprocess.run(["gdalinfo", str(temp)], check=True, stdout=subprocess.DEVNULL)
        if not valid_tile(temp, path.name):
            raise ValueError(f"Public tile changed or incomplete: {path.name}")
        temp.replace(path)
    return path


def tiles():
    CACHE.mkdir(exist_ok=True)
    names = [
        f"Copernicus_DSM_COG_10_N{lat}_00_E{lon:03}_00_DEM"
        for lat in range(28, 31)
        for lon in range(25, 30)
    ]
    with ThreadPoolExecutor(max_workers=4) as pool:
        return list(pool.map(download_tile, names))


gdal.UseExceptions()
STEP = 1 / 3600
LANDMARKS = {
    "Siwa": (25.52, 29.20),
    "Qara": (26.50, 29.60),
    "Moghra": (28.931, 30.255),
    "El Alamein": (28.95, 30.83),
}


def assemble(paths):
    """Preserve point postings on the nominal 1-arcsecond geographic lattice."""
    vrt = gdal.BuildVRT(
        str(CACHE / "dem.vrt"), list(map(str, paths)), resolution="highest", resampleAlg="near"
    )
    vrt.FlushCache()
    return vrt


def prepare():
    paths = tiles()
    vrt = assemble(paths)
    gt = vrt.GetGeoTransform()
    assert abs(gt[1] - STEP) < 1e-10 and vrt.RasterXSize == 18000
    if vrt.RasterYSize != 10800:
        raise ValueError("Unexpected raster height")
    shape = (10800, 18000)
    raw = np.lib.format.open_memmap(CACHE / "raw.npy", mode="w+", dtype="float32", shape=shape)
    smooth = np.lib.format.open_memmap(
        CACHE / "smooth.npy", mode="w+", dtype="float32", shape=shape
    )
    coarse = np.empty((3600, 6000), dtype="float32")
    holes = changed = 0
    band = vrt.GetRasterBand(1)
    missing = band.GetNoDataValue()
    for start in range(0, shape[0], 90):
        lo, hi = max(0, start - 16), min(shape[0], start + 106)
        chunk = band.ReadAsArray(0, lo, shape[1], hi - lo)
        invalid = ~np.isfinite(chunk) | (chunk < -1000)
        if missing is not None:
            invalid |= chunk == missing
        sl = slice(start - lo, start - lo + 90)
        holes += int(invalid[sl].sum())
        if invalid.any():
            dist, indices = ndimage.distance_transform_edt(invalid, return_indices=True)
            if np.any(dist[sl] > 15):
                raise ValueError("Terrain void larger than the documented 15-pixel fill radius")
            chunk[invalid] = chunk[tuple(indices[:, invalid])]
        # Smooth only flat inland depressions; preserve extrema for an independent audit.
        local_range = ndimage.maximum_filter(chunk, 3) - ndimage.minimum_filter(chunk, 3)
        flat = (local_range <= 2) & (chunk < 0)
        filtered = np.where(flat, ndimage.uniform_filter(chunk, 3), chunk)
        raw[start : start + 90] = chunk[sl]
        smooth[start : start + 90] = filtered[sl]
        changed += int((filtered[sl] != chunk[sl]).sum())
        coarse[start // 3 : (start + 90) // 3] = (
            filtered[sl].reshape(30, 3, 6000, 3).mean(axis=(1, 3))
        )
    # Protect the measured low point: smoothing a nearly level salt flat can
    # otherwise switch the seed to a different hollow.
    rr, cc = np.unravel_index(raw.argmin(), shape)
    unconstrained = np.unravel_index(smooth.argmin(), shape)
    before = {
        "min": float(smooth[unconstrained]),
        "row": int(unconstrained[0]),
        "col": int(unconstrained[1]),
    }
    smooth[rr, cc] = raw[rr, cc]
    br, bc = rr // 3, cc // 3
    coarse[br, bc] = smooth[3 * br : 3 * br + 3, 3 * bc : 3 * bc + 3].mean()
    np.save(CACHE / "coarse.npy", coarse)
    stats = {"transform": gt, "unprotected": before, "void_count": holes, "changed_pixels": changed}
    for label, terrain in [("raw", raw), ("smooth", smooth), ("coarse", coarse)]:
        pos = np.unravel_index(int(terrain.argmin()), terrain.shape)
        stats[label] = {"min": float(terrain[pos]), "row": int(pos[0]), "col": int(pos[1])}
    (CACHE / "grid.json").write_text(json.dumps(stats))
    return stats


def row_areas(rows, gt):
    """Exact area between parallels on the WGS84 ellipsoid, km2."""
    a, e2 = 6378137.0, 6.6943799901413165e-3
    e = np.sqrt(e2)
    sine = np.sin(np.deg2rad(gt[3] + np.arange(rows + 1) * gt[5]))
    primitive = sine / (1 - e2 * sine * sine) + np.arctanh(e * sine) / e
    return -np.diff(primitive) * (a * a * (1 - e2) / 2) * np.deg2rad(gt[1]) / 1e6


def transform(scale=1):
    gt = list(json.loads((CACHE / "grid.json").read_text())["transform"])
    gt[1] *= scale
    gt[5] *= scale
    return gt


def lonlat(index, shape, gt):
    r, c = divmod(int(index), shape[1])
    return gt[0] + (c + 0.5) * gt[1], gt[3] + (r + 0.5) * gt[5]


def pixel(xy, gt):
    return int((xy[1] - gt[3]) / gt[5]), int((xy[0] - gt[0]) / gt[1])
