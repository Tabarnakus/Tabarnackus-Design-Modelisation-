"""Build and evaluate the three configurations using the routed merge tree."""

import numpy as np

from .basins import LAYOUTS, Storage, drainage, possible_layouts
from .cells_model import TRAPS, simulate
from .dem import CACHE, OUT


def run(nodes, terrain):
    down = drainage(nodes)
    options = set(possible_layouts(nodes, terrain, down))
    access = np.memmap(CACHE / "drain_level.bin", dtype="float32", mode="r", shape=terrain.shape)
    geometries = {}
    results = []
    for label, ids in LAYOUTS.items():
        if ids not in options:
            raise ValueError(f"Route does not traverse the selected intermediate basin: {label}")
        n1, n2, n3 = [nodes[i] for i in ids]
        geom = Storage(n3, terrain, access)
        assert abs(geom.capacity - n3["V"]) < 0.005
        np.savetxt(
            OUT / f"storage_{label}.csv.gz",
            np.column_stack([geom.volumes, geom.areas, geom.heights, geom.secondary]),
            delimiter=",",
            header="V_occupied_km3,A_km2,z_main_m,z_side_m",
            comments="",
            fmt="%.14g",
        )
        geometries[label] = geom
        for q in [10, 25, 50, 100]:
            for setting, (fw, k) in TRAPS.items():
                data = dict(
                    layout=label,
                    ids=ids,
                    Q_m3s=q,
                    trap=setting,
                    fw=fw,
                    k=k,
                    A1_km2=n1["A"],
                    A2_km2=n2["A"],
                    z1_m=n1["z"],
                    z2_m=n2["z"],
                    V1_km3=n1["V"],
                    V2_km3=n2["V"],
                    terminal_sill_m=n3["z"],
                )
                for coupled, key in [(False, "fixed_bed"), (True, "sediment_displacement")]:
                    data[key] = simulate(
                        q, n1["A"], n1["V"], n2["A"], n2["V"], geom, fw, k, coupled=coupled
                    )
                results.append(data)
    return results, geometries
