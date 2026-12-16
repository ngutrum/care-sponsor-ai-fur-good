"""Transparent monthly scenarios only; no observed real conversion or staff time."""
import json,csv,math
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def camera_cost(hours,pets,life=36,watts=25,kwh_price=.15):
    amort=(50+300)/life
    power=watts*hours*30/1000*kwh_price
    hosting_storage=1.0
    return {'amort_usd':amort,'energy_usd':power,'allocation_usd':hosting_storage,'total_usd':amort+power+hosting_storage,'per_pet_usd':(amort+power+hosting_storage)/pets}
def scenario(mau,pets,pets_per_camera,conversion,review_fraction,hours=14,review_seconds=45,wage_rm=10,price_rm=20,fx=4.18):
    sponsors=round(mau*conversion);gross=sponsors*price_rm
    fees=sponsors*(price_rm*.023+1.25)
    cams=math.ceil(pets/pets_per_camera);tech=cams*camera_cost(hours,pets_per_camera)['total_usd']*fx
    reviewed=pets*30*review_fraction
    review_hours=reviewed*review_seconds/3600
    review_cost=review_hours*wage_rm
    return {'mau':mau,'eligible_pets':pets,'assumed_pets_per_camera':pets_per_camera,'camera_count':cams,'hours_per_day':hours,'conversion_assumption':conversion,'sponsors':sponsors,'avg_shares_per_pet':sponsors/pets,'review_fraction':review_fraction,'review_hours':review_hours,'gross_rm':gross,'payment_fee_rm':fees,'technology_rm':tech,'review_labor_rm':review_cost,'remaining_for_care_rm':gross-fees-tech-review_cost,'gross_to_tech':gross/tech,'tech_usd_per_pet':tech/fx/pets,'review_share_of_gross':review_cost/gross if gross else None}
def evaluate_economics():
    assumptions={'scope':'Hypothetical deployment; no actual hardware, staff wages, payment approval, conversion or electricity measured. $0 prototype API/hosting cash incurred. No profit or real funds claimed.',
    'hardware':'USD50 camera + USD300 compute per camera; life 36 months, replace/repair not priced; 25W at $0.15/kWh; $1 shared hosting/storage/network allocation per camera-month; camera & compute assumed same life.',
    'pricing':'RM20/share, 4.18 RM/USD scenario, payment fee 2.3% + RM1.25 per successful MYR monthly single-share transaction (Billplz public Basic Auto-Deduct list price; separate approval, terms/tax not known). Bundles save fixed fees but discounts reduce revenue.',
    'review':'One proposed clip/pet/day at most, example 45s per reviewed candidate incl check/action, RM10/hour labor assumption (not salary advice or actual wage); 10/50/100% candidate review incidence. All proposed releases reviewed, not sampling published clips. Feeding/play/care cost excluded.',
    'coverage':'100 eligible pets and 1,000 MAU, 2/5/10/20 nominal pets per camera. Only two-pet synthetic fixture tested. Density >=10 unvalidated, not capacity guarantee; 2 also not validated at shelter.',
    'network':'Example retained approved clip 0.5MB, 1 clip/pet/day, 7-day retention -> 350 MB for 100 pets; 5 views/MAU/month -> 2.5GB egress; raw continuous video stays local; assumptions, not provider quote.'}
    rows=[scenario(1000,100,p,conv,review,h) for p in (2,5,10,20) for conv in (.02,.10,.20,.35) for review in (.1,.5,1) for h in (8,14,24)]
    costs=[{'pets_per_camera':p,'hours':h,'life_months':life,**camera_cost(h,p,life)} for p in (2,5,10,20) for h in (8,14,24) for life in (24,36,60)]
    for fn,rs in [('economics-scenarios.csv',rows),('camera-costs.csv',costs)]:
        with (ROOT/'results'/fn).open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(rs[0]));w.writeheader();w.writerows(rs)
    summary={'assumptions':assumptions,'camera_cost_at_14h':{str(p):camera_cost(14,p) for p in (2,5,10,20)},
        'examples':[scenario(1000,100,p,c,.5) for p,c in [(2,.02),(2,.35),(10,.02),(10,.20),(20,.35)]],
        'scenario_count':len(rows),'camera_sensitivity_count':len(costs)}
    (ROOT/'results/economics.json').write_text(json.dumps(summary,indent=2))
    return summary
if __name__=='__main__':print(json.dumps(evaluate_economics(),indent=2))
