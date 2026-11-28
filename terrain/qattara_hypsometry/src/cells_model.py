"""Closed water and salt balances, Euler integration with local turnover control."""

import math

from scipy.optimize import brentq

SEC = 31536000
SIN, SAT = 38.0, 320.0
DENSITY = 2160 * (1 - 0.25)
TRAPS = {"central": (0.12, 1.5), "sans_piege": (0.0, 1.0), "sans_enrichissement": (0.12, 1.0)}


def evaporation(s):
    return 1.75 - 0.5 * min(1.0, max(0.0, (s - SIN) / (SAT - SIN)))


class Prism:
    capacity = math.inf

    def area(self, v):
        return v * 50.0

    def height(self, v):
        return None


def steady_upstream(q, a1, a2, fw, k):
    """Analytic steady upstream salinities (the evaporation is salinity dependent)."""
    if q <= evaporation(SIN) * a1 / 1000:
        return None
    s1 = brentq(lambda s: (q - evaporation(s) * a1 / 1000) * s - q * SIN, 0, 1e6)
    o = q - evaporation(s1) * a1 / 1000
    surface = (1 - fw) * o
    if surface <= evaporation(SIN) * a2 / 1000:
        return None
    salt = o * (s1 - fw * min(k * s1, SAT))
    s2 = brentq(lambda s: (surface - evaporation(s) * a2 / 1000) * s - salt, 0, 1e6)
    a3 = (o - evaporation(s2) * a2 / 1000) * 1000 / evaporation(SAT)
    return s1, s2, a3


def simulate(
    q_m3s, a1, v1, a2, v2, geom, fw=0.12, k=1.5, years=300, coupled=False, v3_initial=3.56
):
    q = q_m3s * SEC / 1e9
    v = v0 = v3_initial
    m1, m2, m3 = v1 * SIN, v2 * SIN, v * SIN
    m0 = m1 + m2 + m3
    h = evap = t = 0.0
    max_w = max_s = 0.0
    first = None
    trend = []
    s1 = s2 = s3 = SIN
    status = "horizon"
    if v > geom.capacity:
        raise ValueError("Initial water exceeds terminal capacity")
    # Bound the fastest upstream turnover using the entire feed.
    base_dt = min(0.01, 0.095 * v1 / q, 0.095 * v2 / q)
    base = steady_upstream(q, a1, a2, 0.0, 1.0)
    steady = steady_upstream(q, a1, a2, fw, k)
    limit = base[1] / base[0] if base else None
    last = 0

    def record():
        occupied = v + (h / DENSITY if coupled else 0.0)
        a = geom.area(occupied)
        return dict(
            year=t,
            s1_g_L=s1,
            s2_g_L=s2,
            s3_g_L=s3,
            V3_km3=v,
            A3_km2=a,
            A_total_km2=a1 + a2 + a,
            z3_m=geom.height(occupied),
            occupied_km3=occupied,
            halite_Mt=h,
            mean_halite_m=h / DENSITY * 1000 / a if a else None,
        )

    trend.append(record())
    while t < years:
        a = geom.area(v + (h / DENSITY if coupled else 0.0))
        e1, e2, e3 = (
            evaporation(s1) * a1 / 1000,
            evaporation(s2) * a2 / 1000,
            evaporation(s3) * a / 1000,
        )
        out = q - e1
        if out <= 0:
            status = "debit_C1_non_positif"
            break
        bypass = fw * out
        q12 = out - bypass
        q23 = q12 - e2
        if q23 <= 0:
            status = "debit_C2_non_positif"
            break
        trap = min(k * s1, SAT)
        surf = (out * s1 - bypass * trap) / q12
        d1 = q * SIN - out * s1
        d2 = q12 * surf - q23 * s2
        d3 = q23 * s2 + bypass * trap
        dv = q23 + bypass - e3
        dt = min(base_dt, 0.095 * v / max(q23 + bypass, e3), last + 1 - t, years - t)

        # Clip the last step to the first sill crossing, including displaced brine.
        def occupied_after(step):
            water = v + dv * step
            precip = max(0.0, m3 + d3 * step - SAT * water)
            return water + ((h + precip) / DENSITY if coupled else 0.0)

        stop = False
        if math.isfinite(geom.capacity) and occupied_after(dt) > geom.capacity:
            dt = brentq(lambda x: occupied_after(x) - geom.capacity, 0, dt)
            stop = True
        old_excess = m3 - SAT * v
        v += dv * dt
        m1 += d1 * dt
        m2 += d2 * dt
        m3 += d3 * dt
        evap += (e1 + e2 + e3) * dt
        excess = m3 - SAT * v
        if excess > 0:
            if first is None:
                first = t + dt * max(0.0, -old_excess) / (excess - old_excess)
            h += excess
            m3 = SAT * v
        t += dt
        if abs(t - (last + 1)) < 1e-12:
            t = float(last + 1)
        s1, s2, s3 = m1 / v1, m2 / v2, m3 / v
        water_res = abs(q * t - (v - v0) - evap) / max(q * t, 1e-30)
        salt_res = abs(m0 + q * SIN * t - m1 - m2 - m3 - h) / (m0 + q * SIN * t)
        max_w, max_s = max(max_w, water_res), max(max_s, salt_res)
        assert water_res < 1e-9 and salt_res < 1e-9, (t, water_res, salt_res)
        if t >= last + 1:
            last += 1
            trend.append(record())
        if stop:
            status = "debordement_C3"
            break
        if v < 1e-8:
            status = "assechement_C3"
            break
        if s1 > SAT or s2 > SAT:
            status = "saturation_amont_hors_modele"
            break
    end = record()
    if trend[-1]["year"] != t:
        trend.append(end)
    reached = (
        not coupled
        and status == "horizon"
        and steady
        and max(
            abs(s1 - steady[0]) / steady[0],
            abs(s2 - steady[1]) / steady[1],
            abs(s3 - SAT) / SAT,
            abs(end["A3_km2"] - steady[2]) / steady[2],
        )
        < 1e-4
    )
    return dict(
        status=status,
        equilibrium_verified=bool(reached),
        year_saturation=first,
        k_threshold_no_trap=limit,
        steady_upstream_and_A3=steady,
        year100=next((r for r in trend if r["year"] == 100), None),
        final=end,
        max_relative_water_residual=max_w,
        max_relative_salt_residual=max_s,
        annual=trend,
    )
