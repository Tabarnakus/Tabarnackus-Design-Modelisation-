#!/usr/bin/env python3
"""
A0 — Ronde 3 : (1) recalage énergétique du cas Computer (100 m3/s)
                (2) fermeture du bilan d'eau par cellule de la simulation DA (100 ans, 50 m3/s)
Paramètres communs repris du script DA (qattara_unified_consensus_model.py) sauf mention.
"""
import os
import json, math

SEC = 365.0*86400.0          # s/an (même convention que DA et A1)
H_AN = 8760.0
S_IN, S_SAT = 38.0, 320.0
E_SW, E_BR = 1.75, 1.25       # m/an (table commune)
RHO_HAL, PHI = 2160.0, 0.25

def E_of_S(s):
    """Loi linéarisée E(S) de DA (Eizeldin)."""
    if s <= S_IN: return E_SW
    if s >= S_SAT: return E_BR
    return E_SW - (s-S_IN)/(S_SAT-S_IN)*(E_SW-E_BR)

# ---------------------------------------------------------------- (1) Computer
def recalage_computer():
    Q = 100.0
    out = {"Q_m3s": Q, "ED_sur_tout_le_debit": []}
    for sec in (2.5, 4.5, 7.0):
        P = Q*3600*sec/1000          # MW
        out["ED_sur_tout_le_debit"].append({"kWh_m3": sec, "MW": round(P,1),
            "TWh_an": round(P*H_AN/1e6,3)})
    # Paragraphe « Réponse à la revue » : 39 -> 20 g/L, 2,5 kWh/m3 traité
    P = Q*3600*2.5/1000; TWh = P*H_AN/1e6
    kg_s = Q*(39.0-20.0)
    purge_39 = 39.0/50.0; purge_20 = 20.0/50.0
    eau_liberee_km3 = (purge_39-purge_20)*Q*SEC/1e9
    out["reponse_review"] = {
        "puissance_corrigee_MW": round(P,1), "energie_corrigee_TWh_an": round(TWh,3),
        "valeur_erronee_du_log": "250 MW / 2,19 TWh/an",
        "kWh_par_kg_sel_retire": round(P*1000/(kg_s*3600),3),
        "eau_maintenue_au_lac_km3_an": round(eau_liberee_km3,3),
        "kWh_par_m3_eau_maintenue": round(TWh*1e9/(eau_liberee_km3*1e9),2),
        "note": "6,6 kWh/m3 et 0,13 kWh/kg du log étaient déjà cohérents avec 900 MW ; seule la ligne 250 MW / 2,19 TWh est fausse."}
    # Avec récupération ED de 80 % : le concentré emporte de l'eau
    feed = Q/0.80
    out["avec_recuperation_ED_80pct"] = {"prise_m3s": feed, "concentre_m3s": feed-Q,
        "MW_si_kWh_par_m3_livre": round(P,1),
        "MW_si_kWh_par_m3_traite": round(feed*3600*2.5/1000,1)}
    # Couverture hydro (92 MW, log Computer) pour 10 m3/s traités
    out["couverture_hydro_10m3s"] = {f"{s}_kWh_m3": f"{92/(10*3600*s/1000)*100:.0f} %" for s in (2.5,4.5,7.0)}
    # Recalage à E commun 1,75 m/an
    out["surface_lac_100m3s"] = {"E_2.2_km2": round(Q*SEC/2.2/1e6,0), "E_1.75_km2": round(Q*SEC/1.75/1e6,0)}
    out["chapeau_121km2_appoint_m3s"] = {"E_2.2": round(121e6*2.2/SEC,2), "E_1.75": round(121e6*1.75/SEC,2)}
    return out

# ---------------------------------------------------------------- (2) DA fermé
def residu_DA_original():
    """Reproduit l'état final publié par DA et calcule le résidu d'eau."""
    Q = 50*SEC/1e9
    a1,a2,a3 = 200.,250.,178.
    s1,s2,s3 = 48.7,61.2,320.0
    ev1,ev2,ev3 = E_of_S(s1)*a1/1e3, E_of_S(s2)*a2/1e3, E_of_S(s3)*a3/1e3
    q12 = Q-ev1; q23 = q12-ev2
    return {"Q_km3_an": round(Q,4), "evap_cellules_km3_an": [round(ev1,4),round(ev2,4),round(ev3,4)],
            "capacite_evap_totale_km3_an": round(ev1+ev2+ev3,4),
            "residu_cellule3_km3_an": round(q23-ev3,4), "residu_m3s": round((q23-ev3)*1e9/SEC,2),
            "causes": ["Cellule 3 sans bilan d'eau (volume fixe, pas d'évaporation calculée)",
                       "Piège de fond qui déplace 18 % du sel SANS eau",
                       "628 km2 correspondent à 35,8 m3/s (cascade DA), pas aux 50 m3/s injectés"]}

def simulate(Q_m3s=50.0, S_in=S_IN, A1=200., A2=250., h1=12., h2=15., h3=20.,
             f_w=0.12, k=1.5, A3_0=178., years=100, dt=0.01):
    """
    Cellules 1-2 : niveau tenu par seuils (volume fixe), cellule 3 : terminale, volume libre
    (A3 = V3/h3, profondeur moyenne constante). Piège de fond : fraction f_w du débit sortant
    de la cellule 1, à salinité k*s1, envoyée directement en cellule 3 ; la surface sort à
    salinité réduite pour conserver le sel. Unités : km3, km2, Mt, g/L.
    """
    Q = Q_m3s*SEC/1e9
    V1, V2 = A1*h1/1e3, A2*h2/1e3
    V3 = A3_0*h3/1e3
    M1, M2, M3 = V1*S_in, V2*S_in, V3*S_in
    P_cum = 0.0; W_evap = 0.0; S_tot_in = 0.0
    V0 = V1+V2+V3; M0 = M1+M2+M3
    traj = []; n = int(round(years/dt))
    for i in range(n+1):
        t = i*dt
        s1, s2, s3 = M1/V1, M2/V2, M3/V3
        A3 = V3/h3*1e3
        if any(abs(t-y) < dt/2 for y in (0,5,10,20,30,50,75,100)):
            wres = Q*t - ((V1+V2+V3)-V0) - W_evap
            sres = (M0 + S_tot_in) - (M1+M2+M3+P_cum)
            traj.append({"an": round(t), "s1": round(s1,1), "s2": round(s2,1), "s3": round(s3,1),
                         "A3_km2": round(A3,1), "A_tot_km2": round(A1+A2+A3,1),
                         "halite_cum_Mt": round(P_cum,1),
                         "residu_eau_km3": float(f"{wres:.2e}"), "residu_sel_Mt": float(f"{sres:.2e}")})
        if i == n: break
        e1, e2, e3 = E_of_S(s1)*A1/1e3, E_of_S(s2)*A2/1e3, E_of_S(s3)*A3/1e3
        qo1 = Q - e1                                   # V1 fixe
        q13 = f_w*qo1; q12 = qo1 - q13
        s_trap = min(k*s1, S_SAT)
        s_surf = (qo1*s1 - q13*s_trap)/q12
        q23 = q12 - e2                                 # V2 fixe
        assert q23 > 0, "cellule 2 à sec : surface trop grande pour le débit"
        dM1 = Q*S_in - qo1*s1
        dM2 = q12*s_surf - q23*s2
        dM3 = q23*s2 + q13*s_trap
        dV3 = q23 + q13 - e3
        M1 += dM1*dt; M2 += dM2*dt; M3 += dM3*dt; V3 += dV3*dt
        W_evap += (e1+e2+e3)*dt; S_tot_in += Q*S_in*dt
        if M3/V3 > S_SAT:
            p = M3 - S_SAT*V3; M3 -= p; P_cum += p
    A3 = V3/h3*1e3
    hal_km3_an = (traj[-1]["halite_cum_Mt"]-traj[-2]["halite_cum_Mt"])/25*1e9/(RHO_HAL*(1-PHI))/1e9
    return {"params": dict(Q_m3s=Q_m3s, S_in=S_in, A1=A1, A2=A2, h1=h1, h2=h2, h3=h3, f_w=f_w, k=k),
            "trajectoire": traj,
            "A3_equilibre_analytique_km2": None,
            "halite_m_par_siecle_sur_A3_final": round(hal_km3_an*100*1e9/(A3*1e6),1)}

def main():
    res = {"recalage_Computer": recalage_computer(), "residu_DA_original": residu_DA_original()}
    runs = {
        "R1_50m3s_brut_piege_k1.5": simulate(),
        "R2_50m3s_brut_sans_stratif_k1": simulate(k=1.0, f_w=0.18),
        "R3_35.82m3s_22.23gL_cascade_DA": simulate(Q_m3s=35.82, S_in=22.23),
    }
    res["simulations_fermees"] = runs
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"a0_bilan_ferme_resultats.json"),"w",encoding="utf-8") as f:
        json.dump(res, f, indent=1, ensure_ascii=False)
    print(json.dumps(res, indent=1, ensure_ascii=False))

if __name__ == "__main__":
    main()
