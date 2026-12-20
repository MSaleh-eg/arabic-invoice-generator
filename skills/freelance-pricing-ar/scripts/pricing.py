#!/usr/bin/env python3
import argparse, json
p=argparse.ArgumentParser()
for a in ["target","expenses","hours-per-day","days-per-month","project-hours","buffer","fee"]:
    p.add_argument("--"+a,type=float,required=True)
x=p.parse_args()
billable=x.hours_per_day*x.days_per_month
base=(x.target+x.expenses)/billable
loaded=base*(1+x.buffer/100)/(1-min(x.fee,90)/100)
print(json.dumps({"billable_hours_month":billable,"base_hourly":round(base,2),
"true_hourly":round(loaded,2),"project_price":round(loaded*x.project_hours,2),
"walk_away_minimum":round(base*x.project_hours,2),"day_rate":round(loaded*x.hours_per_day,2)},ensure_ascii=False,indent=2))
