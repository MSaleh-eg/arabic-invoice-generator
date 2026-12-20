#!/usr/bin/env python3
"""Generate a printable Arabic invoice/quotation HTML file from JSON.

Usage:
    python3 generate_invoice.py invoice.json --out invoice.html

Prints a WhatsApp-ready summary to stdout. No third-party packages needed.
"""
import argparse
import html
import json
import sys
from datetime import date, timedelta
from pathlib import Path


def money(value, currency):
    return f"{value:,.2f} {currency}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file with invoice data")
    parser.add_argument("--out", default="invoice.html", help="Output HTML path")
    args = parser.parse_args()

    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    items = data.get("items") or []
    if not data.get("client_name") or not items:
        sys.exit("client_name and at least one item are required")

    doc_type = data.get("doc_type", "فاتورة")
    currency = data.get("currency", "ج.م")
    number = data.get("number", "INV-001")
    issued = data.get("date") or date.today().isoformat()
    due = data.get("due_date") or (date.today() + timedelta(days=14)).isoformat()
    discount_pct = float(data.get("discount_percent", 0) or 0)
    tax_pct = float(data.get("tax_percent", 0) or 0)

    rows = []
    subtotal = 0.0
    for item in items:
        qty = float(item.get("quantity", 1) or 0)
        price = float(item.get("unit_price", 0) or 0)
        line_total = qty * price
        subtotal += line_total
        rows.append((str(item.get("description", "—")), qty, price, line_total))

    discount = subtotal * discount_pct / 100
    tax = (subtotal - discount) * tax_pct / 100
    total = subtotal - discount + tax

    esc = lambda v: html.escape(str(v or ""))
    contact = " • ".join(
        filter(None, [data.get("business_phone"), data.get("business_email")])
    )
    item_rows = "\n".join(
        f"<tr><td>{esc(desc)}</td><td>{qty:g}</td>"
        f"<td>{money(price, currency)}</td><td><strong>{money(line, currency)}</strong></td></tr>"
        for desc, qty, price, line in rows
    )
    totals_rows = f"<div><span>المجموع الفرعي</span><strong>{money(subtotal, currency)}</strong></div>"
    if discount:
        totals_rows += f"<div><span>الخصم</span><strong>- {money(discount, currency)}</strong></div>"
    if tax:
        totals_rows += f"<div><span>الضريبة</span><strong>{money(tax, currency)}</strong></div>"
    totals_rows += (
        f"<div class='grand'><span>الإجمالي المستحق</span>"
        f"<span>{money(total, currency)}</span></div>"
    )

    page = f"""<!doctype html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(doc_type)} {esc(number)}</title>
<style>
body{{font-family:system-ui,Tahoma,Arial,sans-serif;color:#172033;margin:0;background:#f4f6fb}}
.sheet{{max-width:820px;margin:28px auto;background:#fff;padding:42px;border-radius:10px;box-shadow:0 18px 45px rgba(16,24,40,.10)}}
.head{{display:flex;justify-content:space-between;gap:20px;border-bottom:3px solid #6d28d9;padding-bottom:20px}}
.biz{{font-size:27px;font-weight:900}}.title{{font-size:34px;font-weight:900;color:#6d28d9}}
.muted{{color:#667085;line-height:1.7;font-size:14px}}
.meta{{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin:24px 0}}
.box{{background:#f9fafb;border:1px solid #e4e7ec;border-radius:13px;padding:15px}}
.box b{{display:block;margin-bottom:6px;color:#6d28d9}}
table{{width:100%;border-collapse:collapse}}th{{background:#f5f3ff;color:#4c1d95;text-align:right;padding:12px 10px}}
td{{border-bottom:1px solid #e4e7ec;padding:12px 10px}}
.totals{{margin:22px auto 0 0;width:min(340px,100%)}}
.totals div{{display:flex;justify-content:space-between;padding:8px 2px}}
.totals .grand{{border-top:2px solid #172033;margin-top:6px;padding-top:13px;font-size:20px;font-weight:900}}
.notes{{margin-top:30px;border-top:1px dashed #cfd4dc;padding-top:16px;white-space:pre-wrap;line-height:1.8}}
@media print{{body{{background:#fff}}.sheet{{box-shadow:none;margin:0;max-width:none}}@page{{size:A4;margin:12mm}}}}
</style></head><body><article class="sheet">
<div class="head"><div><div class="biz">{esc(data.get('business_name') or 'اسم نشاطك')}</div>
<div class="muted">{esc(contact)}</div></div><div class="title">{esc(doc_type)}</div></div>
<div class="meta">
<div class="box"><b>إلى</b><div>{esc(data['client_name'])}</div>
<div class="muted">{esc(data.get('client_phone'))}</div></div>
<div class="box"><b>تفاصيل المستند</b>
<div>الرقم: {esc(number)}</div><div>التاريخ: {esc(issued)}</div>
<div>الاستحقاق: {esc(due)}</div></div></div>
<table><thead><tr><th>الوصف</th><th>الكمية</th><th>سعر الوحدة</th><th>الإجمالي</th></tr></thead>
<tbody>{item_rows}</tbody></table>
<div class="totals">{totals_rows}</div>
<div class="notes">{esc(data.get('notes'))}</div>
</article></body></html>
"""
    Path(args.out).write_text(page, encoding="utf-8")

    lines = [f"{doc_type} {number}", f"من: {data.get('business_name') or '—'}",
             f"إلى: {data['client_name']}", ""]
    lines += [f"• {desc} × {qty:g} = {money(line, currency)}"
              for desc, qty, _price, line in rows]
    lines += ["", f"الإجمالي: {money(total, currency)}", f"الاستحقاق: {due}"]
    print("\n".join(lines))
    print(f"\nHTML: {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
