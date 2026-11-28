"""Independent wall, freshwater, hydropower and harvest experiments for Qattara."""

import json

import numpy as np
from scipy.optimize import brentq
from shapely.geometry import Point
from shapely.ops import transform as project

from .basins import LAYOUTS, Storage, footprint, tree
from .cells_model import DENSITY, SAT, SEC, SIN, TRAPS, evaporation, simulate
from .dem import CACHE, OUT, row_areas, transform
from .overlays import GEO, TO_UTM, WATER_WELLS, polygon

FLOW = SEC / 1e9
FW, K = TRAPS["central"]
FRESH_SALT = 0.5
AREA_RESOLUTION = 0.008  # About one posting on the 3-arcsecond grid at Moghra.
RHO, GRAVITY, EFFICIENCY = 1025.0, 9.81, 0.85


def loaded_inputs():
    from .basins import drainage
    from .dem import prepare

    if not (CACHE / "coarse.npy").exists():
        prepare()
    nodes = tree()
    terrain = np.load(CACHE / "coarse.npy", mmap_mode="r")
    if not (CACHE / "drain_level.bin").exists():
        if not (CACHE / "areas3.npy").exists():
            np.save(CACHE / "areas3.npy", row_areas(terrain.shape[0], transform(3)))
        drainage(nodes)
    access = np.memmap(CACHE / "drain_level.bin", mode="r", dtype="float32", shape=terrain.shape)
    geoms = {name: Storage(nodes[ids[2]], terrain, access) for name, ids in LAYOUTS.items()}
    return nodes, terrain, geoms


def startup_flow(a1, a2):
    """Strict lower bound for positive initial q23 with both cells at feed salinity."""
    return evaporation(SIN) * (a1 + a2 / (1 - FW)) / (1000 * FLOW)


def wall(node, geom):
    area, vol = node["A"], node["V"]
    depth = 1000 * vol / area
    parts = list(geom.geoms) if geom.geom_type == "MultiPolygon" else [geom]
    outer = sum(GEO.geometry_length(p.exterior) for p in parts) / 1000
    inner = sum(GEO.geometry_length(r) for p in parts for r in p.interiors) / 1000

    def state(h):
        return dict(
            raise_m=h,
            z_m=node["z"] + h,
            A_km2=area,
            V_km3=vol + area * h / 1000,
            added_A_km2=0.0,
            added_V_km3=area * h / 1000,
            mean_depth_m=depth + h,
        )

    lift = max(0.0, 4.0 - depth)
    return dict(
        node=node["id"],
        outer_km=outer,
        interior_km=inner,
        perimeter_km=outer + inner,
        min_raise_for_4m=lift,
        already_at_least_4m=depth >= 4,
        levels=[state(float(h)) for h in np.arange(0, 10.01, 0.5)],
        design=state(lift),
    )


def marsh_geometry(n, terrain, weights, target):
    """Find a fixed-level connected wetland to within one raster cell."""

    def at(z):
        mask, r, c = footprint(n, terrain, z)
        area = weights[r : r + len(mask)] @ mask.sum(axis=1)
        return float(area), mask, r, c

    lo, hi = n["bottom_m"], n["z"]
    amax, _, _, _ = at(hi)
    info = dict(node=n["id"], target_A_km2=target, natural_rim_m=hi, rim_area_km2=amax)
    if amax < target - AREA_RESOLUTION:
        return dict(**info, status="emprise_insuffisante"), None
    for _ in range(45):
        mid = (lo + hi) / 2
        if at(mid)[0] < target:
            lo = mid
        else:
            hi = mid
    z = min([lo, hi], key=lambda level: abs(at(level)[0] - target))
    area, mask, r, c = at(z)
    if abs(area - target) > AREA_RESOLUTION:
        return dict(
            **info,
            status="saut_de_connectivite",
            lower_area_km2=at(lo)[0],
            upper_area_km2=at(hi)[0],
            join_m=z,
        ), None
    local = terrain[r : r + mask.shape[0], c : c + mask.shape[1]]
    moment = local.sum(axis=1, where=mask, dtype="float64")
    volume = (z * area - weights[r : r + len(mask)] @ moment) / 1000
    shape = polygon(mask, r, c)
    metric = project(TO_UTM, shape)
    wells = []
    for i, xy in enumerate(WATER_WELLS, 1):
        p = project(TO_UTM, Point(xy))
        wells.append(
            dict(
                well=i,
                distance_shore_km=metric.boundary.distance(p) / 1000,
                distance_wet_area_km=metric.distance(p) / 1000,
                inside=metric.covers(p),
            )
        )
    return dict(
        **info,
        status="emprise_identifiee",
        z_m=z,
        A_raster_km2=area,
        V_km3=float(volume),
        wells=wells,
        nearest_well_km=min(w["distance_wet_area_km"] for w in wells),
    ), shape


def fresh_design(area):
    e = evaporation(1.0) * area / 1000
    qf = e / (1 - FRESH_SALT / 1.0)
    mw = 3.0 * qf / FLOW * 3.6
    return dict(
        A0_km2=area,
        Qf_m3s=qf / FLOW,
        q01_m3s=(qf - e) / FLOW,
        continuous_MW=mw,
        PV_GWp=mw / (0.25 * 1000),
    )


def upstream(q_m3s, a1, a2, fresh_area=0.0):
    """Steady fluxes; annual flows in km³/y unless labelled otherwise."""
    q = q_m3s * FLOW
    fresh = fresh_design(fresh_area)
    overflow = fresh["q01_m3s"] * FLOW
    source = q + overflow
    salt = q * SIN + fresh["Qf_m3s"] * FLOW * FRESH_SALT
    s1 = brentq(lambda s: (source - evaporation(s) * a1 / 1000) * s - salt, 0.0, 1e5)
    out = source - evaporation(s1) * a1 / 1000
    q13 = FW * out
    q12 = out - q13
    ds = out * s1 - q13 * min(K * s1, SAT)
    s2 = brentq(lambda s: (q12 - evaporation(s) * a2 / 1000) * s - ds, 0.0, 1e5)
    q23 = q12 - evaporation(s2) * a2 / 1000
    return dict(s1=s1, s2=s2, q12=q12, q13=q13, q23=q23)


def extended_run(
    q_m3s,
    n1,
    n2,
    geom,
    *,
    marsh=None,
    harvest=None,
    years=300,
    fresh_initial=FRESH_SALT,
    concentrate=None,
):
    """C0 adds a distinct fresh source. Harvest is limited by available solid.

    With neither extension, call the original fixed-bed solver without any change.
    Passing harvest=0 selects the original physical case with deposit displacement.
    """
    a1, v1, a2, v2 = n1["A"], n1["V"], n2["A"], n2["V"]
    if concentrate is not None:
        destination, brine_m3s, concentration = concentrate
        if destination not in ("C2", "C3") or brine_m3s <= 0 or concentration <= 0:
            raise ValueError("Invalid brine inlet")
    else:
        destination, brine_m3s, concentration = None, 0.0, 0.0
    b2 = brine_m3s * FLOW if destination == "C2" else 0.0
    b3 = brine_m3s * FLOW if destination == "C3" else 0.0
    if marsh is None and harvest is None and concentrate is None:
        return simulate(q_m3s, a1, v1, a2, v2, geom, years=years)
    if harvest is not None and harvest < 0:
        raise ValueError("Negative harvest capacity")
    a0, v0, qf = (0.0, 0.0, 0.0) if marsh is None else marsh
    if marsh and min(marsh) <= 0:
        raise ValueError("C0 requires positive area, volume and flow")
    q = q_m3s * FLOW
    qf *= FLOW
    v_initial = v = 3.56
    total_in = q + qf + b2 + b3
    salt_in = q * SIN + qf * FRESH_SALT + (b2 + b3) * concentration
    s0, s1, s2, s3 = fresh_initial, SIN, SIN, SIN
    m0, m1, m2, m3 = v0 * s0, v1 * s1, v2 * s2, v * s3
    initial_mass = m0 + m1 + m2 + m3
    stock = exported = precip_total = evap = t = 0.0
    max_w = max_s = 0.0
    first = None
    status = "horizon"
    annual = []
    dt_base = min(0.01, 0.095 * v1 / total_in, 0.095 * v2 / total_in)
    if marsh:
        dt_base = min(dt_base, 0.095 * v0 / qf)
    rate = 0.0 if harvest is None else harvest

    def occupied():
        return v + stock / DENSITY if harvest is not None else v

    def record():
        occ = occupied()
        return dict(
            year=t,
            s0_g_L=s0 if marsh else None,
            s1_g_L=s1,
            s2_g_L=s2,
            s3_g_L=s3,
            water_km3=v,
            occupied_km3=occ,
            z3_m=geom.height(occ),
            A3_km2=geom.area(occ),
            gross_precip_Mt=precip_total,
            deposit_Mt=stock,
            exported_Mt=exported,
        )

    annual.append(record())
    while t < years:
        e0, e1, e2, e3 = (
            evaporation(s) * a / 1000
            for s, a in ((s0, a0), (s1, a1), (s2, a2), (s3, geom.area(occupied())))
        )
        q01 = qf - e0
        out = q + q01 - e1
        bypass = FW * out
        q12 = out - bypass
        q23 = q12 + b2 - e2
        if (marsh and q01 <= 0) or out <= 0 or q23 <= 0:
            status = (
                "debit_C0_non_positif"
                if marsh and q01 <= 0
                else "debit_C1_non_positif"
                if out <= 0
                else "debit_C2_non_positif"
            )
            break
        trap = min(K * s1, SAT)
        surf = (out * s1 - bypass * trap) / q12
        d0 = qf * FRESH_SALT - q01 * s0
        d1 = q * SIN + q01 * s0 - out * s1
        d2 = q12 * surf + b2 * concentration - q23 * s2
        d3 = q23 * s2 + bypass * trap + b3 * concentration
        dv = q23 + bypass + b3 - e3
        next_year = annual[-1]["year"] + 1
        dt = min(dt_base, 0.095 * v / max(q23 + bypass + b3, e3), next_year - t, years - t)

        def future_occupied(step):
            water = v + dv * step
            if harvest is None:
                return water
            precip = max(0.0, m3 + d3 * step - SAT * water)
            return water + max(0.0, stock + precip - rate * step) / DENSITY

        if future_occupied(dt) > geom.capacity:
            dt = brentq(lambda step: future_occupied(step) - geom.capacity, 0.0, dt)
            status = "debordement_C3"
        old_excess = m3 - SAT * v
        v += dt * dv
        m0 += dt * d0
        m1 += dt * d1
        m2 += dt * d2
        m3 += dt * d3
        evap += dt * (e0 + e1 + e2 + e3)
        excess = m3 - SAT * v
        if excess > 0:
            if first is None:
                first = t + dt * max(0.0, -old_excess) / (excess - old_excess)
            precip_total += excess
            stock += excess
            m3 = SAT * v
        removed = min(stock, rate * dt)
        stock -= removed
        exported += removed
        t += dt
        if abs(next_year - t) < 1e-12:
            t = next_year
        if marsh:
            s0 = m0 / v0
        s1, s2, s3 = m1 / v1, m2 / v2, m3 / v
        w = abs(total_in * t - (v - v_initial) - evap) / max(total_in * t, 1e-30)
        s = abs(initial_mass + salt_in * t - m0 - m1 - m2 - m3 - stock - exported) / (
            initial_mass + salt_in * t
        )
        assert w < 1e-9 and s < 1e-9, (t, w, s)
        max_w, max_s = max(max_w, w), max(max_s, s)
        if t >= next_year:
            annual.append(record())
        if status != "horizon":
            break
        if v < 1e-8:
            status = "assechement_C3"
            break
        if max(s1, s2) > SAT:
            status = "saturation_amont_hors_modele"
            break
    return dict(
        status=status,
        year_saturation=first,
        end=record(),
        year100=next((x for x in annual if x["year"] == 100), None),
        annual=annual,
        max_relative_water_residual=max_w,
        max_relative_salt_residual=max_s,
    )


def power(q, z1, z2, z3, flux):
    heads = [-z1, z1 - z2, z2 - z3]
    if min(heads) < 0:
        raise ValueError("Non-descending hydraulic path")
    factor = RHO * GRAVITY * EFFICIENCY / 1e6
    bound = [factor * q * h for h in heads]
    actual = [
        factor * q * heads[0],
        factor * flux["q12"] / FLOW * heads[1],
        factor * flux["q23"] / FLOW * heads[2],
        factor * flux["q13"] / FLOW * (z1 - z3),
    ]
    return dict(
        z1_m=z1,
        z2_m=z2,
        z3_m=z3,
        head_m=heads,
        Pmax_MW=factor * q * (-z3),
        ceiling_by_stage_MW=bound,
        available_by_path_MW=actual,
        available_total_MW=sum(actual),
        flows_m3s=[q, flux["q12"] / FLOW, flux["q23"] / FLOW, flux["q13"] / FLOW],
    )


def harvest_search(q, n1, n2, geom, baseline):
    """Find the first 300-y viable capacity in a failure/success bracket."""
    salt = q * FLOW * SIN
    zero = extended_run(q, n1, n2, geom, harvest=0.0)
    long = extended_run(q, n1, n2, geom, harvest=salt)
    assert (
        zero["status"] == baseline["status"]
        and abs(zero["end"]["year"] - baseline["final"]["year"]) < 1e-6
    )
    assert long["status"] == "horizon"
    low = 0.0
    hi = 0.0 if zero["status"] == "horizon" else salt
    selected = zero if hi == 0.0 else long
    failed = zero if hi else None
    audit = []
    while hi - low > 0.02:
        mid = (hi + low) / 2
        trial = extended_run(q, n1, n2, geom, harvest=mid)
        audit.append(
            dict(
                R=mid,
                status=trial["status"],
                last_year=trial["end"]["year"],
                water_residual=trial["max_relative_water_residual"],
                salt_residual=trial["max_relative_salt_residual"],
            )
        )
        if trial["status"] == "horizon":
            hi, selected = mid, trial
        else:
            low, failed = mid, trial

    def short(run):
        return {k: v for k, v in run.items() if k != "annual"}

    # The zero-stock initial condition can make actual harvest less than capacity.
    for run in [selected, long]:
        old = run["annual"][-11]
        run["occupied_drift_last10_km3_y"] = (run["end"]["occupied_km3"] - old["occupied_km3"]) / 10
        run["solid_drift_last10_Mt_y"] = (run["end"]["deposit_Mt"] - old["deposit_Mt"]) / 10
    return dict(
        Q_m3s=q,
        incoming_Mt_y=salt,
        minimum_300_Mt_y=hi,
        minimum_fraction=hi / salt,
        lower_failed_Mt_y=low if failed else None,
        lower_failed=short(failed) if failed else None,
        minimum_run=short(selected),
        sustainable_capacity_Mt_y=salt,
        sustainable_fraction=1.0,
        sustainable_run=short(long),
        zero_run=short(zero),
        bisection=audit,
    )


def _compact(run):
    return {k: v for k, v in run.items() if k != "annual"}


def run_extensions(nodes=None, terrain=None, geoms=None, reference=None):
    if nodes is None:
        nodes, terrain, geoms = loaded_inputs()
    if reference is None:
        reference = json.loads((OUT / "scenarios_results.json").read_text())
    central = {(r["layout"], r["Q_m3s"]): r for r in reference if r["trap"] == "central"}
    n1, n2 = (nodes[i] for i in LAYOUTS["Ouest"][:2])
    wet_shapes = {}
    walls = {}
    for i in (261, 96, 335, 324):
        mask, r, c = footprint(nodes[i], terrain)
        wet_shapes[i] = polygon(mask, r, c)
        walls[i] = wall(nodes[i], wet_shapes[i])
        walls[i]["roles"] = [
            f"{name} C{j}"
            for name, ids in LAYOUTS.items()
            for j, idx in enumerate(ids[:2], 1)
            if idx == i
        ]

    def fortified(n):
        if n["id"] not in walls:
            return n
        design = walls[n["id"]]["design"]
        return {**n, "V": design["V_km3"], "z": design["z_m"]}

    base = central["Ouest", 50]["fixed_bed"]
    replay = extended_run(50, n1, n2, geoms["Ouest"])
    assert replay["annual"] == base["annual"] or all(
        all(x[k] == v for k, v in y.items())
        for x, y in zip(base["annual"], replay["annual"], strict=True)
    )
    sites = {}
    site_shapes = {}
    weights = row_areas(terrain.shape[0], transform(3))
    for label, i, a in [
        ("Moghra_10", 324, 10),
        ("Moghra_20", 324, 20),
        ("Moghra_50", 324, 50),
        ("Ouest_10", 303, 10),
        ("Ouest_20", 303, 20),
        ("Ouest_50", 303, 50),
        ("Moghra_12", 286, 12),
        ("Moghra_8", 287, 8),
    ]:
        data, shape = marsh_geometry(nodes[i], terrain, weights, a)
        sites[label] = data
        if shape is not None:
            site_shapes[label] = shape
            data["outlet_head_to_West_C1_m"] = data["z_m"] - n1["z"]
            data["bottom_lonlat"] = nodes[i]["bottom_lonlat"]
        if label == "Moghra_50":
            data["design_scope"] = "sensibilite_hors_plage_10_20"
    assert site_shapes["Moghra_12"].intersection(site_shapes["Moghra_8"]).area == 0
    sites["Moghra_20_deux_biefs"] = dict(
        status="deux_exutoires_controles",
        target_A_km2=20,
        components=["Moghra_12", "Moghra_8"],
        A_raster_km2=sum(sites[k]["A_raster_km2"] for k in ("Moghra_12", "Moghra_8")),
        V_km3=sum(sites[k]["V_km3"] for k in ("Moghra_12", "Moghra_8")),
        nearest_well_km=min(sites[k]["nearest_well_km"] for k in ("Moghra_12", "Moghra_8")),
        wells=[
            dict(
                well=i + 1,
                distance_wet_area_km=min(
                    sites[k]["wells"][i]["distance_wet_area_km"] for k in ("Moghra_12", "Moghra_8")
                ),
            )
            for i in range(4)
        ],
    )
    fresh = []
    old = upstream(50, n1["A"], n2["A"])
    for a, site in [
        (10, "Moghra_10"),
        (20, "Moghra_20_deux_biefs"),
        (50, "Moghra_50"),
        (10, "Ouest_10"),
    ]:
        des = fresh_design(a)
        ss = upstream(50, n1["A"], n2["A"], a)
        # A marsh already at its target stays at that salinity under Qf_min.
        # Two pools with separate feeds proportional to area then aggregate exactly.
        run = extended_run(
            50,
            n1,
            n2,
            geoms["Ouest"],
            marsh=(a, sites[site]["V_km3"], des["Qf_m3s"]),
            fresh_initial=1.0,
        )
        fresh.append(
            dict(
                **des,
                site=site,
                steady=ss,
                delta_s1=ss["s1"] - old["s1"],
                delta_s2=ss["s2"] - old["s2"],
                simulation=_compact(run),
            )
        )
    comparison = {}
    hydropower = []
    for (name, q), ref in central.items():
        g = geoms[name]
        upstream_nodes = [nodes[i] for i in LAYOUTS[name][:2]]
        for variant in ("naturel", "remparts_T1"):
            u, v = upstream_nodes if variant == "naturel" else map(fortified, upstream_nodes)
            model = ref["fixed_bed"] if variant == "naturel" else extended_run(q, u, v, g)
            row = dict(
                layout=name,
                Q_m3s=q,
                variant=variant,
                status=model["status"],
                end_year=model["final"]["year"],
            )
            if model["status"] == "horizon":
                ss = upstream(q, u["A"], v["A"])
                ae = (ss["q13"] + ss["q23"]) * 1000 / evaporation(SAT)
                if ae > g.areas[-1]:
                    row["status"] = "equilibre_au_dela_du_seuil"
                else:
                    z3 = g.height(float(np.interp(ae, g.areas, g.volumes)))
                    row.update(power(q, u["z"], v["z"], z3, ss))
            hydropower.append(row)
            if (name, q) == ("Ouest", 50):
                comparison[variant] = dict(
                    A1=u["A"],
                    A2=v["A"],
                    V1=u["V"],
                    V2=v["V"],
                    z1=u["z"],
                    z2=v["z"],
                    Qmin_strict_m3s=startup_flow(u["A"], v["A"]),
                    steady=upstream(q, u["A"], v["A"]),
                    year100=model["year100"],
                    final=model["final"],
                    max_relative_water_residual=model["max_relative_water_residual"],
                    max_relative_salt_residual=model["max_relative_salt_residual"],
                )
    harvest = [
        harvest_search(q, n1, n2, geoms["Ouest"], central["Ouest", q]["sediment_displacement"])
        for q in (25, 50, 100)
    ]
    data = dict(
        T1_walls=list(walls.values()),
        T1_Ouest_50=comparison,
        T2_sites=sites,
        T2_freshwater=fresh,
        T3_power=hydropower,
        T4_harvest=harvest,
    )
    (OUT / "extensions_results.json").write_text(
        json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False)
    )
    from .extensions_report import deliver

    deliver(data, wet_shapes, site_shapes)
    return data


if __name__ == "__main__":
    run_extensions()
