from dataclasses import dataclass
@dataclass
class ValuationInput:
    year:int; make:str; model:str; trim:str|None; mileage:int; zipcode:str; findings:list[dict]; recon_low:float=0.0; recon_high:float=0.0
PENALTIES={"dent":150,"scratch":80,"crack":250,"chip":60,"glass_shatter":600,"tire_wear":400,"stain_tear":200,"rust":500,"mold_mildew_odor":350,"broken_missing_component":120}
SEV_MULT={"minor":1.0,"moderate":1.6,"severe":2.4}
LENDER_LTV_CAP=1.2; BUY_RATE=0.079
def base_value_stub(year:int,mileage:int)->float:
    age=max(0,2025-year); v=max(1000,30000*(0.85**age)-0.06*mileage); return float(v)
def value_vehicle(vin:ValuationInput):
    base=base_value_stub(vin.year,vin.mileage); cond_pen=0.0
    for f in vin.findings:
        p=PENALTIES.get(f.get("type"),0); cond_pen+=p*SEV_MULT.get(f.get("severity","minor"),1.0)
    recon_est=0.5*cond_pen
    low=max(0,base-cond_pen-recon_est); mid=max(0,base-0.8*cond_pen-0.5*recon_est); high=max(0,base-0.6*cond_pen-0.3*recon_est)
    list_price=mid*1.1; ltv=list_price/max(1.0,base); term=60; r=BUY_RATE/12; pmt=list_price*(r*(1+r)**term)/(((1+r)**term)-1)
    return {"base":round(base,2),"cond_penalty":round(cond_pen,2),"recon_est":round(recon_est,2),"retail_suggested":round(list_price,2),"ltv":round(ltv,3),"monthly_payment_est":round(pmt,2),"bands":{"low":round(low,2),"mid":round(mid,2),"high":round(high,2)}}
