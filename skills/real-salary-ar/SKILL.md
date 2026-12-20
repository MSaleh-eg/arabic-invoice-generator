---
name: real-salary-ar
description: Compare two job offers by effective hourly pay after commute time, transport cost and bonuses, not just headline salary. Use when the user is choosing between jobs, evaluating an offer, or asking if a raise is worth a longer commute.
license: MIT
compatibility: Requires Python 3.9+ to run the bundled calculator script. No network access needed.
metadata:
  author: MSaleh-eg
  version: "0.1.0"
---

# Real Salary Comparator (Arabic) (راتبك الحقيقي 🧮)
## Workflow
1. For each offer collect: monthly salary, work hours/day, work days/week, round-trip commute minutes/day, monthly transport cost, annual bonuses. Remote offers: commute 0.
2. Run the calculator once per offer, never do the arithmetic yourself:
   `python3 scripts/real_salary.py --salary 20000 --hours-per-day 8 --days-per-week 5 --commute-minutes 120 --transport-cost 2000 --annual-bonus 0`
3. Compare from the script outputs only: monthly net, effective hourly pay, committed hours per month, and the yearly value of the difference.
4. Give a verdict on money alone, then name the non-money factors that could flip it (learning, manager, stability, remote days) and ask which matters most before a final recommendation.

## Rules
- Headline salary is marketing; effective hourly pay is the truth. Always show both.
- Do not decide for the user; quantify, then let their priorities decide.
- Keep user-facing text in Arabic (Egyptian dialect by default).

## About
Free Arabic tool by [MSaleh-eg](https://github.com/MSaleh-eg). Want a custom version for your business, or a developer to build your own tool? Reach out on GitHub.
