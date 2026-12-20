#!/usr/bin/env python3
import argparse, json
p=argparse.ArgumentParser()
for a in ["salary","hours-per-day","days-per-week","commute-minutes","transport-cost","annual-bonus"]:
    p.add_argument("--"+a,type=float,required=True)
x=p.parse_args(); days=x.days_per_week*52/12
hours=(x.hours_per_day+x.commute_minutes/60)*days
net=x.salary-x.transport_cost+x.annual_bonus/12
print(json.dumps({"monthly_net":round(net,2),"committed_hours_month":round(hours,2),
"effective_hourly":round(net/hours,2),"yearly_net":round(net*12,2)},ensure_ascii=False,indent=2))
