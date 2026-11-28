"""Clip the Geofabrik Egypt extract to the specified rectangle."""

import gzip
import json
import subprocess

import osmium
from osgeo import ogr

from .dem import CACHE, ROOT

SOURCE = "https://download.geofabrik.de/africa/egypt-latest.osm.pbf"
EXTRACT = ROOT / "inputs" / "osm.geojson.gz"


def extract():
    if EXTRACT.exists():
        return
    path = CACHE / "egypt.osm.pbf"
    if not path.exists():
        temp = path.with_suffix(".part")
        subprocess.run(["curl", "-fLsS", "--retry", "2", SOURCE, "-o", str(temp)], check=True)
        temp.replace(path)
    bounds = ogr.CreateGeometryFromWkt("POLYGON ((25 28,30 28,30 31,25 31,25 28))")
    features = []

    class Handler(osmium.SimpleHandler):
        def save(self, obj, coords, typ):
            tags = dict(obj.tags)
            kind = tags.get("man_made")
            if kind not in ("petroleum_well", "pipeline"):
                if tags.get("landuse") == "industrial":
                    kind = "industrial"
                elif tags.get("natural") == "coastline":
                    kind = "coastline"
                else:
                    return
            if not coords:
                return
            if typ == "way":
                xs, ys = zip(*coords)
                if max(xs) < 25 or min(xs) > 30 or max(ys) < 28 or min(ys) > 31:
                    return
                poly = (
                    coords[0] == coords[-1]
                    and kind in ("industrial", "petroleum_well")
                    and len(coords) >= 4
                )
                spec = {
                    "type": "Polygon" if poly else "LineString",
                    "coordinates": [coords] if poly else coords,
                }
            else:
                if not (25 <= coords[0] <= 30 and 28 <= coords[1] <= 31):
                    return
                spec = {"type": "Point", "coordinates": coords}
            g = ogr.CreateGeometryFromJson(json.dumps(spec))
            if not g.IsValid():
                g = g.MakeValid()
            clip = g.Intersection(bounds)
            if not clip or clip.IsEmpty():
                return
            features.append(
                dict(
                    type="Feature",
                    geometry=json.loads(clip.ExportToJson()),
                    properties=dict(osm_id=f"{typ}/{obj.id}", kind=kind, tags=tags),
                )
            )

        def node(self, obj):
            if any(k in obj.tags for k in ("man_made", "landuse", "natural")):
                self.save(obj, (obj.location.lon, obj.location.lat), "node")

        def way(self, obj):
            if (
                obj.tags.get("man_made") in ("petroleum_well", "pipeline")
                or obj.tags.get("landuse") == "industrial"
                or obj.tags.get("natural") == "coastline"
            ):
                self.save(obj, [(p.lon, p.lat) for p in obj.nodes if p.location.valid()], "way")

    # Prefilter tag keys inside libosmium. The location handler still sees all nodes.
    Handler().apply_file(
        str(path),
        locations=True,
        idx="sparse_mem_array",
        filters=[osmium.filter.KeyFilter("man_made", "landuse", "natural")],
    )
    reader = osmium.io.Reader(str(path))
    time = reader.header().get("osmosis_replication_timestamp")
    reader.close()
    EXTRACT.parent.mkdir(exist_ok=True)
    with gzip.open(EXTRACT, "wt", encoding="utf-8") as f:
        json.dump(
            dict(type="FeatureCollection", source=SOURCE, snapshot=time, features=features), f
        )
