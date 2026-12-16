---
layout: default
title: "Sports odds API cost calculator for NBA and NFL in Python"
permalink: /request-budget/
description: "Can two scoreboards share 1,000 monthly credits? Run an NBA and NFL polling example in Python, add retries and compare refresh intervals without an API key."
---

# Can NBA and NFL odds share 1,000 credits?

You check pregame NBA odds every evening. In football season you add a second job on Sundays. Both fit the same budget until you reserve 5% more requests for retries.

| Schedule | Requests | Credits per request | Credits |
| --- | ---: | ---: | ---: |
| [NBA moneylines](https://jacobiusmakes.github.io/parlayapi-collections/odds-api-cost/#schedule-v1/nba/15/6/30/1/h2h) · 6 hours a day for 30 days | 720 | 1 | 720 |
| [NFL spreads and totals](https://jacobiusmakes.github.io/parlayapi-collections/odds-api-cost/#schedule-v1/nfl/15/8/4/1/spreads-totals) · 8 hours on 4 Sundays | 128 | 2 | 256 |
| **Both jobs** | **848** | | **976** |

Each link opens one schedule in the calculator. Both jobs check every 15 minutes. Assume one US region and one league request per check. Each requested billable market costs one credit per region, even if no book returns a price. Verify [current plan limits](https://parlay-api.com/pricing) and allow for any other requests on the account.

**The last 24 credits disappear quickly.** Reserve 5% more requests per job and round each up. That adds 36 NBA calls and 7 NFL calls. The NFL calls cost two credits each, so you need 50 more credits, bringing the estimate to **1,026**.

[Run the two schedules in Colab](https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/labs/request-budget/request-budget.ipynb). In the last input cell, change `nfl_hours` from 8 to 6. The estimate drops to **958**, but you lose two hours each Sunday. The notebook makes no API calls. Its retry allowance is a planning assumption.

Need more frequent NBA updates? [Try a one-minute NBA schedule](https://jacobiusmakes.github.io/parlayapi-collections/odds-api-cost/#schedule-v1/nba/1/6/30/1/h2h). That job alone uses **10,800 credits** before retries. The calculator shows plans for that one job. Add your Sunday usage before choosing. Polling faster can return the same prices.

## An example with an unknown rate

The remaining examples use invented rates to show how to handle jobs that have different costs.

## How many calls will this schedule use?

The example plans **117 requests**. Its first job runs for seven minutes and polls every five, so it polls at the start and again at minute five. Two polls × two sports × three requests per sport × eight windows gives 96 scheduled requests. A 5% retry allowance rounds up to five extra requests. A separate detail job adds 16, giving 101 + 16 = 117. [Read the two input schedules](https://github.com/JacobiusMakes/parlayapi-notebooks/blob/aae55d039d59b1bb77672ec3df6070d566dd1b95/labs/request-budget/example-jobs.csv).

A request is one call. A credit is a unit charged for that call. At the invented rate of 0.1 credit per call, the first job contributes 10.1 credits. The second job has no rate recorded, so the full credit estimate is unknown. If both widgets read one saved response, count the upstream request once. [Inspect the calculator output, including the unpriced job](https://github.com/JacobiusMakes/parlayapi-notebooks/blob/aae55d039d59b1bb77672ec3df6070d566dd1b95/labs/request-budget/example-report.json).

When you have a schedule to try, [get a key for your own requests](https://parlay-api.com/signup?utm_source=github&utm_medium=field_guide&utm_campaign=request-budget&utm_content=worked_answer).

## Try a schedule from your own workflow

[Open the editable notebook in Colab](https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/labs/request-budget/budget-rehearsals.ipynb) or [download the offline workbook](../downloads/budget-rehearsals.zip). Choose from 25 fictional schedules. Compare the original estimate with a revision, then change a polling interval yourself.

| When you need to… | Start with this case |
|---|---|
| Check whether two widgets can share a snapshot | `shared-readers` shows two planned calls with one upstream job and four with two. |
| Decide whether to approve an unpriced evaluation | `buyer-handoff` compares four requests with six. Both credit totals stay open. |
| Detect when a cheaper schedule loses a required field | `combined` cuts four calls to two and loses the period needed for the report. |

The download includes both input CSVs for every case, a Python calculator, and editable worksheets for builders, engineering reviewers, budget owners and educators. Open its README to choose a case and role. [Start an evaluation using your own scope](https://parlay-api.com/signup?utm_source=github&utm_medium=workbook&utm_campaign=budget_rehearsals).

## A seven-minute job on a five-minute timer polls twice

Sketch the first poll at zero and the second at 300 seconds. Now run the Python example and compare the offsets with your sketch before adding sports, pages or retries.

[Run the polling example](https://github.com/JacobiusMakes/parlayapi-notebooks/tree/main/labs/request-budget)

## Do two dashboard widgets really need two fetches?

Draw the upstream call first. If two widgets read the same response, enter one job with two readers in the budget CSV. Then model two independent jobs and compare the request totals.

[Model the shared fetch](https://github.com/JacobiusMakes/parlayapi-notebooks/tree/main/labs/request-budget)

## Can you count requests before you know the full credit cost?

The worked budget has 117 planned requests. Its priced job contributes 10.1 example credits, and the detail job has no unit rate yet. See how the export keeps the subtotal and the open question together.

[Inspect the example budget](https://github.com/JacobiusMakes/parlayapi-notebooks/tree/main/labs/request-budget)

## Count a job that straddles midnight

A ten-minute job begins at 23:55 and polls every five minutes. List the poll times before running the example. Check what happens to the poll at the 00:05 endpoint.

[Trace the midnight window](https://github.com/JacobiusMakes/parlayapi-notebooks/tree/main/labs/request-budget)

## Where did the five extra requests come from?

The pregame job starts with 96 base requests and a five-percent retry allowance. Work out the rounding, then compare your total with the example’s job row before changing the allowance.

[Recalculate the retry budget](https://github.com/JacobiusMakes/parlayapi-notebooks/tree/main/labs/request-budget)

Ready to test a request against your own allowance? [Create a ParlayAPI account](https://parlay-api.com/signup?utm_source=github&utm_medium=field_guide&utm_campaign=request-budget).

[All six field guides](https://jacobiusmakes.github.io/parlayapi-notebooks/)
