# Invoice JSON schema

```json
{
  "doc_type": "فاتورة",
  "number": "INV-001",
  "business_name": "استوديو نور للتصميم",
  "business_phone": "",
  "business_email": "",
  "client_name": "شركة الأفق",
  "client_phone": "",
  "date": "2026-12-20",
  "due_date": "2027-01-03",
  "currency": "ج.م",
  "discount_percent": 0,
  "tax_percent": 0,
  "items": [
    {"description": "تصميم هوية بصرية", "quantity": 1, "unit_price": 5000},
    {"description": "منشورات سوشيال ميديا", "quantity": 10, "unit_price": 250}
  ],
  "notes": "الدفع عبر التحويل البنكي خلال 14 يومًا."
}
```

Required: `client_name`, and `items` with at least one entry containing
`description` and `unit_price`. Everything else has a sensible default.
Use `"doc_type": "عرض سعر"` for a quotation.
