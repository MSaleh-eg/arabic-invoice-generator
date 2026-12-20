#!/usr/bin/env python3
import argparse, json
p=argparse.ArgumentParser()
for a in ["price","cost","shipping","packaging","ad-cost","delivery-rate","return-shipping"]:
    p.add_argument("--"+a,type=float,required=True)
x=p.parse_args(); s=min(max(x.delivery_rate,1),100)/100
profit=s*(x.price-x.cost)-x.shipping-x.packaging-x.ad_cost-(1-s)*x.return_shipping
max_ad=s*(x.price-x.cost)-x.shipping-x.packaging-(1-s)*x.return_shipping
be=x.cost+(x.shipping+x.packaging+x.ad_cost+(1-s)*x.return_shipping)/s
print(json.dumps({"expected_profit_per_order":round(profit,2),"max_ad_cost_per_order":round(max_ad,2),
"break_even_price":round(be,2),"profitable":profit>0},ensure_ascii=False,indent=2))
