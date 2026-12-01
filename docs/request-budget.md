---
layout: default
title: Budgeting API requests
permalink: /request-budget/
description: "Count actual polls across partial windows, shared widgets, retries and midnight. Work out what can be estimated when the credit rate is unknown."
---

# Budgeting API requests

For teams estimating the requests behind a polling schedule. The worked credit rates are invented.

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
