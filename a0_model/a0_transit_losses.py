"""A0 — Order-of-magnitude transit losses on the ~160 km C1->C2 (and trap C1->C3) transfer, Ouest 50 m3/s.
Steady-state cell balances (Props 1-2) with fixed terrain-branch areas; E(S) linear (shared table)."""
SEC=365*86400
def E(s): return 1.75 if s<=38 else (1.25 if s>=320 else 1.75-(s-38)/282*0.5)
A1,A2=45.75843737364,345.89036090448   # km2 (terrain branch, Ouest)
Q,Sin,fw,k=50.0,38.0,0.12,1.5
L=160e3
def run(seep_mm_d, w_main=40.0, P_main=50.0, w_trap=15.0, P_trap=20.0):
    s1=Sin
    for _ in range(200):
        e1=E(s1)*A1*1e6/SEC; qo1=Q-e1; s1=Q*Sin/qo1
    q13=fw*qo1; q12=qo1-q13; st=k*s1; ss=s1*(qo1-k*q13)/q12
    # transit losses main channel C1->C2
    et=E(ss)*w_main*L/SEC; sp=seep_mm_d/1000*P_main*L/86400
    et3=E(st)*w_trap*L/SEC; sp3=seep_mm_d/1000*P_trap*L/86400
    W2=q12-et-sp; S2=(q12-sp)*ss         # seepage leaves at ~channel salinity
    W3t=q13-et3-sp3; S3t=(q13-sp3)*st
    if W2<=0: return dict(seep=seep_mm_d,status='channel dries')
    s2=ss
    for _ in range(500):
        e2=E(s2)*A2*1e6/SEC; q23=W2-e2
        if q23<=0: return dict(seep=seep_mm_d,status='C2 not sustained',W2=round(W2,2))
        s2=S2/q23
    A3=(q23+max(W3t,0))/1.25*1e3/1e6*1e6  # km2 = km3/yr /(m/yr) *1e3
    A3=(q23+max(W3t,0))*SEC/1e9/1.25*1e3
    salt_ground=(sp*ss+sp3*st)*SEC/1e9  # Mt/yr into ground
    return dict(seep_mm_d=seep_mm_d,evap_m3s=round(et+et3,2),seep_m3s=round(sp+sp3,2),
                loss_pct_of_qo1=round(100*(et+et3+sp+sp3)/qo1,1),s1=round(s1,1),s2=round(s2,1),
                A3_km2=round(A3),salt_to_ground_Mt_yr=round(salt_ground,2),
                R2=('ok' if 60<=s2<=120 else 'FAIL'))
for s in (0,1,10,50,100,300):
    print(run(s))
# critical seepage where R2 fails
lo,hi=0,1000
for _ in range(60):
    m=(lo+hi)/2; r=run(m)
    ok = r.get('R2')=='ok'
    lo,hi=(m,hi) if ok else (lo,m)
print('critical seepage mm/d for R2 (s2<=120):',round(lo,1))
print('evap per 100 m width over 160 km (m3/s):',round(1.75*100*160e3/SEC,2))
