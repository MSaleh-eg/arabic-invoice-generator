#!/usr/bin/env python3
import argparse, json, math
p=argparse.ArgumentParser()
for a in ["daily-sales","lead-days","safety-days","current-stock","pack-size","cover-days"]:
    p.add_argument("--"+a,type=float,required=True)
x=p.parse_args()
rop=x.daily_sales*(x.lead_days+x.safety_days)
qty=max(0,x.daily_sales*x.cover_days-x.current_stock)
if x.pack_size>0: qty=math.ceil(qty/x.pack_size)*x.pack_size
print(json.dumps({"reorder_point":round(rop,2),"safety_stock":round(x.daily_sales*x.safety_days,2),
"days_of_stock_left":round(x.current_stock/x.daily_sales,2) if x.daily_sales else None,
"order_now":x.current_stock<=rop,"suggested_order_quantity":round(qty,2)},ensure_ascii=False,indent=2))
