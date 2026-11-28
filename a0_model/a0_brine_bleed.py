#!/usr/bin/env python3
"""A0 — T9: terminal-cell brine bleed on the real Ouest terrain.

Adds to the closed water-salt balance of the terrain-branch cell model a constant withdrawal b
(m3/s) of C3 brine at its own salinity s3, returned to the sea. The bleed starts at the
first saturation of C3 (before that it would export near-marine water). Geometry of C3 is
the terrain-branch connected-storage curve out/storage_Ouest.csv.gz (volume, area, level).

Non-regression: with b = 0 the script must reproduce the terrain-branch Ouest 50 m3/s results
(fixed bed and sediment displacement) to better than 1e-6 relative.
"""
import csv, gzip, json, math, os, sys
from bisect import bisect_right

HERE = os.path.dirname(os.path.abspath(__file__))
TERRAIN = os.path.join(HERE, "..", "terrain", "qattara_hypsometry")
SEC = 31536000
SIN, SAT = 38.0, 320.0
DENSITY = 2160 * (1 - 0.25)          # Mt per km3 of deposit (terrain-branch convention)
RHO_B, G, ETA = 1200.0, 9.81, 0.80


def evaporation(s):
    return 1.75 - 0.5 * min(1.0, max(0.0, (s - SIN) / (SAT - SIN)))


class Curve:
    def __init__(self, path):
        v, a, z = [], [], []
        with gzip.open(path, "rt") as f:
            for r in csv.DictReader(f):
                v.append(float(r["V_occupied_km3"])); a.append(float(r["A_km2"])); z.append(float(r["z_main_m"]))
        self.v, self.a, self.z = v, a, z
        self.capacity = v[-1]
        self.slope = [(a[i + 1] - a[i]) / (v[i + 1] - v[i]) for i in range(len(v) - 1)] + [0.0]

    def _i(self, x):
        return max(0, min(len(self.v) - 1, bisect_right(self.v, x) - 1))

    def area(self, x):
        i = self._i(x); return self.a[i] + (x - self.v[i]) * self.slope[i]

    def height(self, x):
        i = self._i(x)
        if i >= len(self.v) - 1: return self.z[-1]
        t = (x - self.v[i]) / (self.v[i + 1] - self.v[i]); return self.z[i] + t * (self.z[i + 1] - self.z[i])


def simulate(q_m3s, a1, v1, a2, v2, geom, bleed_m3s=0.0, fw=0.12, k=1.5, years=300,
             coupled=False, v3_initial=3.56):
    q = q_m3s * SEC / 1e9
    b_rate = bleed_m3s * SEC / 1e9
    v = v0 = v3_initial
    m1, m2, m3 = v1 * SIN, v2 * SIN, v * SIN
    m0 = m1 + m2 + m3
    h = evap = t = out_w = out_s = 0.0
    first = None; status = "horizon"; last = 0; rec = []
    s1 = s2 = s3 = SIN
    base_dt = min(0.01, 0.095 * v1 / q, 0.095 * v2 / q)
    max_w = max_s = 0.0
    while t < years:
        occ = v + (h / DENSITY if coupled else 0.0)
        a = geom.area(occ)
        e1, e2, e3 = evaporation(s1) * a1 / 1000, evaporation(s2) * a2 / 1000, evaporation(s3) * a / 1000
        out = q - e1; bypass = fw * out; q12 = out - bypass; q23 = q12 - e2
        if q23 <= 0: status = "C2_not_sustained"; break
        trap = min(k * s1, SAT)
        surf = (out * s1 - bypass * trap) / q12
        b = b_rate if first is not None else 0.0
        d1 = q * SIN - out * s1
        d2 = q12 * surf - q23 * s2
        d3 = q23 * s2 + bypass * trap - b * s3
        dv = q23 + bypass - e3 - b
        dt = min(base_dt, 0.095 * v / max(q23 + bypass, e3 + b), last + 1 - t, years - t)
        old_excess = m3 - SAT * v
        v += dv * dt; m1 += d1 * dt; m2 += d2 * dt; m3 += d3 * dt
        evap += (e1 + e2 + e3) * dt; out_w += b * dt; out_s += b * s3 * dt
        excess = m3 - SAT * v
        if excess > 0:
            if first is None:
                first = t + dt * max(0.0, -old_excess) / (excess - old_excess)
            h += excess; m3 = SAT * v
        t += dt
        if abs(t - (last + 1)) < 1e-12: t = float(last + 1)
        s1, s2, s3 = m1 / v1, m2 / v2, m3 / v
        wr = abs(q * t - (v - v0) - evap - out_w) / (q * t)
        sr = abs(m0 + q * SIN * t - m1 - m2 - m3 - h - out_s) / (m0 + q * SIN * t)
        max_w, max_s = max(max_w, wr), max(max_s, sr)
        if t >= last + 1:
            last += 1
            occ = v + (h / DENSITY if coupled else 0.0)
            rec.append(dict(year=last, s3=s3, A3=geom.area(occ), z3=geom.height(occ), halite_Mt=h,
                            occupied=occ))
        if occ > geom.capacity: status = "C3_overflow"; break
        if v < 1e-6: status = "C3_dry"; break
    return dict(status=status, first_saturation=first, annual=rec, res_water=max_w, res_salt=max_s)


def main():
    geom = Curve(os.path.join(TERRAIN, "out", "storage_Ouest.csv.gz"))
    a1, v1, a2, v2 = 45.75843737364, 0.050398031596079, 345.89036090448, 1.008586980104
    Q = 50.0
    b_full = Q * SIN / SAT                      # 5.9375 m3/s: whole salt input at saturation
    out = {"inputs": dict(Q_m3s=Q, bleed_full_m3s=b_full, a1=a1, a2=a2)}
    # Non-regression against the terrain branch (b = 0)
    ref = json.load(open(os.path.join(TERRAIN, "out", "scenarios_results.json")))
    r = next(x for x in ref if x["layout"] == "Ouest" and x["Q_m3s"] == 50 and x["trap"] == "central")
    checks = {}
    for coupled, key in [(False, "fixed_bed"), (True, "sediment_displacement")]:
        s = simulate(Q, a1, v1, a2, v2, geom, 0.0, coupled=coupled)["annual"][-1]
        cf = r[key]["final"]
        checks[key] = dict(A3_A0=s["A3"], A3_branchT=cf["A3_km2"], halite_A0=s["halite_Mt"], halite_branchT=cf["halite_Mt"],
                           rel_err_A3=abs(s["A3"] - cf["A3_km2"]) / cf["A3_km2"],
                           rel_err_halite=abs(s["halite_Mt"] - cf["halite_Mt"]) / cf["halite_Mt"])
    out["non_regression_b0"] = checks
    cases = {}
    for frac in [0.0, 0.5, 1.0]:
        b = frac * b_full
        row = {}
        for coupled, key in [(False, "fixed_bed"), (True, "sediment_displacement")]:
            sim = simulate(Q, a1, v1, a2, v2, geom, b, coupled=coupled)
            ann = sim["annual"]; y100 = ann[99]; fin = ann[-1]
            dep_rate = (ann[-1]["halite_Mt"] - ann[-11]["halite_Mt"]) / 10.0
            row[key] = dict(status=sim["status"], first_saturation_yr=sim["first_saturation"],
                            A3_100=y100["A3"], z3_100=y100["z3"], halite_100_Mt=y100["halite_Mt"],
                            A3_300=fin["A3"], z3_300=fin["z3"], halite_300_Mt=fin["halite_Mt"],
                            deposition_rate_yr290_300_Mt_yr=dep_rate, s3_300=fin["s3"],
                            res_water=sim["res_water"], res_salt=sim["res_salt"])
        # pumping for the bleed: 3 m pipe in tunnel, T6 friction (66.67 m at 5.9375 m3/s), scales ~Q^2
        hf = 66.67 * (b / b_full) ** 2 if b else 0.0
        lift = -row["fixed_bed"]["z3_300"]
        row["pump_MW_3m_tunnel"] = RHO_B * G * b * (lift + hf) / ETA / 1e6 if b else 0.0
        row["salt_exported_Mt_yr"] = b * SAT * SEC / 1e9 if b else 0.0
        cases[f"bleed_{frac:.1f}"] = dict(b_m3s=b, **row)
    out["cases"] = cases
    # Analytic steady A3 with full bleed: A3 = (q23 + bypass - b)/E(SAT)
    p = os.path.join(HERE, "a0_brine_bleed_results.json")
    json.dump(out, open(p, "w"), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
