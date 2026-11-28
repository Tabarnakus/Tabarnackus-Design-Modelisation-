"""A0 — Closed-conduit sensitivity for the ~160 km C1->C2 transfer (Ouest, 50 m3/s).
Full-pipe gravity flow, Manning n=0.012. Available head C1(-43.6)->C2(-82.45) = 38.85 m.
Cost anchors (USD/km) scaled by cross-section area:
  low  = 40 M$/km for ~10 m urban rail tunnel (Barcelona Sants-La Sagrera, 2010 USD, Transit-cost compilation)
  high = 279 M$/km for 11 m water tunnel (California Delta Conveyance: 20.1 B$ / 72 km)"""
import math
n=0.012; L=160e3; H=38.85; Q=41.8; rho=1025; g=9.81; eta=0.85
lo_ref=(40e6,10.0); hi_ref=(20.1e9/72e3,11.0)
print("D_m | Qcap_at_full_gradient m3/s | hf_at_41.8 m | residual head m | C1->C2 turbine MW | cost B$ low-high")
for D in (5.0,6.0,7.0,8.0):
    A=math.pi*D*D/4; R=D/4
    Qcap=A/n*R**(2/3)*(H/L)**0.5
    hf=(Q*n/(A*R**(2/3)))**2*L
    res=H-hf
    P=rho*g*Q*max(res,0)*eta/1e6 if res>0 else 0
    c_lo=lo_ref[0]*(D/lo_ref[1])**2*(L/1e3)/1e9; c_hi=hi_ref[0]*(D/hi_ref[1])**2*L/1e9
    print(f"{D:.0f} | {Qcap:6.1f} | {hf:6.1f} | {res:6.1f} | {P:5.1f} | {c_lo:4.1f}-{c_hi:4.1f}")
# sealed channel: lining cost Elkamhawy et al. 2021 (Egypt) 18-26 USD/m2, wetted perimeter 50 m; earthworks 150 m2 section at 3-10 USD/m3
lin=(18*50*L/1e9, 26*50*L/1e9); ew=(150*L*3/1e9,150*L*10/1e9)
print("sealed channel lining B$",[round(x,2) for x in lin],"earthworks",[round(x,2) for x in ew],"x2 for double lining+leak detection")
# dikes: USBR Salton Sea habitat ponds 13,473 USD/acre incl. 18,800 ft embankment per 500 acres
per_km=13473*500/(18800*0.3048/1000)
print("dike USD/km (USBR habitat pond basis)",round(per_km/1e6,2),"M; 540 km ->",round(per_km*540/1e9,2),"B$ (pre-inflation)")
# tunnel 80 km 6-8 m
for D in (6,8):
    print('tunnel',D,'m 80 km B$', round(lo_ref[0]*(D/10)**2*80/1e9,1),'-',round(hi_ref[0]*(D/11)**2*80e3/1e9,1))
