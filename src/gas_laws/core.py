"""Core computations for ARA 1606 (standard library only)."""
R=8.314462618
def compute(d):
    p=float(d.get("pressure_kpa",101.325)); v=float(d.get("volume_l",24.0)); t=float(d.get("temp_k",293.15)); n=float(d.get("moles",1.0))
    if min(p,v,t,n)<=0: raise ValueError("all values must be positive")
    return {"ideal_pressure_kpa":round(n*R*t/v,4),"boyle_half_volume_kpa":round(p*2,4),
      "charles_plus50k_l":round(v*(t+50)/t,4),"gay_lussac_plus50k_kpa":round(p*(t+50)/t,4),
      "pv_over_nrt":round((p*v)/(n*R*t),4)}

DEMO_INPUT={'pressure_kpa': 101.325, 'volume_l': 24.0, 'temp_k': 293.15, 'moles': 1.0}
def demo():
    return {"input":DEMO_INPUT,"result":compute(DEMO_INPUT)}
