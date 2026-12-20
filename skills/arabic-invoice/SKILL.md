---
name: arabic-invoice
description: Create professional Arabic invoices and quotations (فاتورة أو عرض سعر) as printable RTL HTML plus a WhatsApp-ready summary. Use when the user asks to make, draft, calculate, or send an invoice or quote in Arabic, or gives a client, items, prices, discount, or tax.
license: MIT
compatibility: Requires Python 3.9+ to run the bundled generator script. No network access or third-party packages needed.
metadata:
  author: MSaleh-eg
  version: "0.1.0"
---

# Arabic Invoice (فاتورتي)

Create a clean Arabic invoice or quotation from the details in the conversation.

## Workflow

1. Collect only what is missing. Required: client name and at least one item with a price. Ask one short question if either is missing; do not invent prices.
2. Use sensible defaults for the rest: document type `فاتورة`, currency `ج.م`, quantity `1`, discount `0`, tax `0`, date today, due date 14 days later, number `INV-001` unless the user gives one.
3. Write the collected data as JSON matching `references/schema.md`, save it to a temporary file, then run:

   ```bash
   python3 scripts/generate_invoice.py invoice.json --out invoice.html
   ```

   Run the script from this skill's folder, or pass the full path to it.
4. Give the user the generated HTML file (it prints cleanly to PDF from any browser) and paste the WhatsApp summary the script prints to stdout.
5. Confirm the total, currency, and due date in one line. Never state a total you did not get from the script output.

## Rules

- Keep all user-facing text in Arabic unless the user writes in another language.
- Prices, quantities, discount, and tax come from the user. Flag anything ambiguous instead of guessing.
- Do not publish the user's email or phone number in the document unless they explicitly provide it for the invoice.
- The generated file is self-contained: no external fonts, scripts, or network calls.
