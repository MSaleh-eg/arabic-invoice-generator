---
name: freelance-pricing-ar
description: Calculate a freelancer's true hourly rate and project price from target income, expenses, billable hours, buffer and platform fees, then draft the price message to the client. Use when an Arabic-speaking freelancer asks what to charge, how to price a project, or whether a budget is worth it.
license: MIT
compatibility: Requires Python 3.9+ to run the bundled calculator script. No network access needed.
metadata:
  author: MSaleh-eg
  version: "0.1.0"
---

# Freelance Pricing (Arabic) (سعّرها صح 💰)
## Workflow
1. Collect: target monthly income, monthly expenses, billable hours/day, working days/month, project hours, safety buffer %, platform/tax fee %. Use defaults only when the user says they do not know: buffer 20%, fee 10%, 5 billable hours/day, 20 days/month — and state the defaults you used.
2. Run the calculator, never do the arithmetic yourself:
   `python3 scripts/pricing.py --target 30000 --expenses 5000 --hours-per-day 5 --days-per-month 20 --project-hours 20 --buffer 20 --fee 10`
3. Report from the script output only: true hourly rate, price to quote, walk-away minimum, day rate.
4. If the client offered a budget, compare it with the walk-away minimum and give a clear accept / negotiate / decline verdict.
5. Finish with a ready-to-send Arabic price message that sells the outcome, not the hours, and states what is included and the revision limit.

## Rules
- Never quote below the walk-away minimum without warning the user they would be subsidising the client.
- Separate price from scope: a lower budget means fewer deliverables, not the same work cheaper.
- Keep user-facing text in Arabic (Egyptian dialect by default).

## About
Free Arabic tool by [MSaleh-eg](https://github.com/MSaleh-eg). Want a custom version for your business, or a developer to build your own tool? Reach out on GitHub.
