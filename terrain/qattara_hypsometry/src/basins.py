"""Significant branches of the connected Qattara depression and local geometry."""

import csv
import json
import subprocess

import numpy as np
from scipy import ndimage

from .dem import CACHE, OUT, lonlat, row_areas, transform
from .hypsometry import compile_cpp


def build_tree():
    terrain = np.load(CACHE / "coarse.npy", mmap_mode="r")
    ny, nx = terrain.shape
    gt = transform(3)
    np.save(CACHE / "areas3.npy", row_areas(ny, gt))
    subprocess.run(
        [
            compile_cpp("merge"),
            str(CACHE / "coarse.npy"),
            str(CACHE / "areas3.npy"),
            str(ny),
            str(nx),
            str(CACHE / "merges.csv"),
            str(CACHE / "root.txt"),
        ],
        check=True,
    )
    root = int((CACHE / "root.txt").read_text())
    all_nodes = {}
    with (CACHE / "merges.csv").open() as f:
        for r in csv.DictReader(f):
            node = {k: float(v) if k in ("A", "V", "z") else int(v) for k, v in r.items()}
            all_nodes[node["id"]] = node

    def descends(i):
        while i in all_nodes:
            if i == root:
                return True
            i = all_nodes[i]["parent"]
        return False

    nodes = {i: n for i, n in all_nodes.items() if descends(i)}
    for n in nodes.values():
        n["bottom_lonlat"] = lonlat(n["seed"], terrain.shape, gt)
        n["bottom_m"] = float(terrain.flat[n["seed"]])
        n["spill_lonlat"] = lonlat(n["spill"], terrain.shape, gt) if n["spill"] >= 0 else None
        if n["parent"] >= 0:
            nodes[n["parent"]].setdefault("offspring", []).append(n["id"])
    for n in nodes.values():
        n["children"] = n.pop("offspring", [])
    (OUT / "basin_tree.json").write_text(
        json.dumps({"root": root, "nodes": list(nodes.values())}, indent=1)
    )
    return nodes


def footprint(n, terrain, level=None):
    r0, c0 = n["r0"], n["c0"]
    tile = terrain[r0 : n["r1"] + 1, c0 : n["c1"] + 1]
    r, c = divmod(n["seed"], terrain.shape[1])
    z = n["z"] if level is None else level
    labels, _ = ndimage.label(tile < z)
    key = labels[r - r0, c - c0]
    return (labels == key if key else np.zeros(tile.shape, bool)), r0, c0


def tree():
    obj = json.loads((OUT / "basin_tree.json").read_text())
    return {n["id"]: n for n in obj["nodes"]}


def drainage(nodes):
    import os

    terrain = np.load(CACHE / "coarse.npy", mmap_mode="r")
    root = next(n for n in nodes.values() if n["parent"] == -1)
    subprocess.run(
        [
            compile_cpp("flood"),
            str(CACHE / "coarse.npy"),
            str(CACHE / "areas3.npy"),
            *map(str, terrain.shape),
            str(root["seed"]),
            str(CACHE / "coarse_curve.csv"),
            str(CACHE / "coarse_joins.txt"),
        ],
        env={**os.environ, "QATTARA_DRAINAGE": str(CACHE / "drain")},
        check=True,
    )
    return np.memmap(CACHE / "drain_next.bin", dtype="int32", mode="r", shape=terrain.shape)


def possible_layouts(nodes, terrain, down):
    root = next(n for n in nodes.values() if n["parent"] == -1)
    trunk = root["seed"]
    second = []
    for n in nodes.values():
        if n["parent"] < 0 or n["seed"] == trunk:
            continue
        if nodes[n["parent"]]["seed"] != trunk:
            continue
        sibling = next(i for i in nodes[n["parent"]]["children"] if i != n["id"])
        if nodes[sibling]["seed"] != trunk:
            continue
        mask, r, c = footprint(n, terrain)
        second.append((n, nodes[sibling], mask, r, c))
    options = []
    for inlet in nodes.values():
        if inlet["bottom_lonlat"][0] < 28 or inlet["seed"] == trunk or inlet["spill"] < 0:
            continue
        path = []
        i = inlet["spill"]
        while i != -1:
            path.append(i)
            i = down.flat[i]
        ys, xs = np.divmod(path, terrain.shape[1])
        for mid, terminal, mask, r, c in second:
            if inlet["z"] <= mid["z"] or inlet["bottom_lonlat"][0] <= mid["bottom_lonlat"][0]:
                continue
            # Exclude nested inlets: both fixed-level water bodies must be distinct.
            if inlet["parent"] < 0 or nodes[inlet["parent"]]["seed"] != trunk:
                continue
            inside = (ys >= r) & (ys < r + mask.shape[0]) & (xs >= c) & (xs < c + mask.shape[1])
            if inside.any() and mask[ys[inside] - r, xs[inside] - c].any():
                options.append((inlet["id"], mid["id"], terminal["id"]))
    return options


# Candidate IDs are stable for the specified tiles, filter and deterministic sweep.
LAYOUTS = {"Ouest": (261, 96, 92), "Est": (335, 261, 259), "Moghra": (324, 63, 65)}


class Storage:
    """Connected storage in the trunk, with side hollows filling at their sill."""

    def __init__(self, node, terrain, access, step=0.05, gt=None):
        from bisect import bisect_right

        self.node = node
        mask, r, c = footprint(node, terrain)
        self.r, self.c = r, c
        tile = terrain[r : r + mask.shape[0], c : c + mask.shape[1]]
        self.tile = tile
        self.mask = mask
        threshold = access[r : r + mask.shape[0], c : c + mask.shape[1]]
        self.sill = np.full(mask.shape, np.inf, dtype="float32")
        self.sill[mask] = np.minimum(
            np.ceil(threshold[mask].astype("float64") / step) * step, node["z"]
        )
        levels = self.sill[mask].astype("float64")
        bed = tile[mask].astype("float64")
        weights = row_areas(terrain.shape[0], transform(3) if gt is None else gt)[np.nonzero(mask)[0] + r]
        order = np.lexsort((bed, levels))
        levels, bed, weights = levels[order], bed[order], weights[order]
        starts = np.r_[0, 1 + np.flatnonzero(np.diff(levels)), len(levels)]
        base_a = base_v = 0.0
        previous = float(bed.min())
        rows = [(0.0, 0.0, previous, previous, previous)]
        for lo, hi in zip(starts[:-1], starts[1:]):
            head = levels[lo]
            local = bed[lo:hi]
            area = np.r_[0.0, np.cumsum(weights[lo:hi])]
            moment = np.r_[0.0, np.cumsum(weights[lo:hi] * local)]
            base_v += base_a * (head - previous) / 1000
            # First lift the occupied pool, then progressively fill newly accessible pockets.
            if base_v > rows[-1][0]:
                rows.append((base_v, base_a, head, head, float(local[0])))
            secondary = np.r_[np.arange(local[0] + step, head, step), head]
            count = np.searchsorted(local, secondary, side="right")
            volumes = base_v + (secondary * area[count] - moment[count]) / 1000
            for v, a, h in zip(volumes, area[count], secondary):
                if v > rows[-1][0] + 1e-14:
                    rows.append((float(v), base_a + a, head, head, float(h)))
            base_a += area[-1]
            base_v += (head * area[-1] - moment[-1]) / 1000
            previous = head
        arr = np.array(rows)
        self.volumes, self.areas, self.heights, self.groups, self.secondary = arr.T
        self.capacity = float(self.volumes[-1])
        self.x = self.volumes.tolist()
        self.a = self.areas.tolist()
        self.slopes = (np.diff(self.areas) / np.diff(self.volumes)).tolist() + [0.0]
        self.bisect = bisect_right

    def area(self, volume):
        i = max(0, self.bisect(self.x, volume) - 1)
        return self.a[i] + (volume - self.x[i]) * self.slopes[i]

    def state(self, volume):
        i = max(0, min(len(self.x) - 2, self.bisect(self.x, volume) - 1))
        t = np.clip((volume - self.x[i]) / (self.x[i + 1] - self.x[i]), 0, 1)
        head = (1 - t) * self.heights[i] + t * self.heights[i + 1]
        if self.groups[i] == self.groups[i + 1]:
            group = self.groups[i]
            secondary = (1 - t) * self.secondary[i] + t * self.secondary[i + 1]
            mask = (self.sill < group) | ((self.sill == group) & (self.tile <= secondary))
        else:
            secondary = head
            mask = self.sill <= self.groups[i]
        if volume >= self.capacity:
            mask = self.mask
        return float(head), float(secondary), mask & self.mask

    def height(self, volume):
        return float(np.interp(volume, self.volumes, self.heights))
