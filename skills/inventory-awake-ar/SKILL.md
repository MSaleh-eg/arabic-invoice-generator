---
name: inventory-awake-ar
description: Calculate reorder point, safety stock and order quantity for a small shop or e-commerce product from daily sales, supplier lead time and current stock. Use when a seller asks when to reorder, how much stock to hold, or keeps running out / overstocking.
license: MIT
compatibility: Requires Python 3.9+ to run the bundled calculator script. No network access needed.
metadata:
  author: MSaleh-eg
  version: "0.1.0"
---

# Inventory Awake (Arabic) (مخزونك صاحي 🏪)
## Workflow
1. Collect: average daily sales, supplier lead time in days, safety days the user wants, current stock, pack/carton size if any, and target cover days (default 30).
2. Run the calculator, never do the arithmetic yourself:
   `python3 scripts/inventory.py --daily-sales 20 --lead-days 7 --safety-days 3 --current-stock 120 --pack-size 12 --cover-days 30`
3. Report from the script output only: reorder point, safety stock, days of stock left, whether to order now, and order quantity rounded to packs.
4. Add one practical warning if relevant: seasonality, a promotion coming, or cash tied up in overstock.

## Rules
- Averages hide spikes: if sales are seasonal or ad-driven, tell the user to use peak-week daily sales, not the monthly average.
- Never recommend an order the numbers do not support.
- Keep user-facing text in Arabic (Egyptian dialect by default).

## About
Free Arabic tool by [MSaleh-eg](https://github.com/MSaleh-eg). Want a custom version for your business, or a developer to build your own tool? Reach out on GitHub.
