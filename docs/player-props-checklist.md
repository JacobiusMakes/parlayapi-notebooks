---
layout: default
title: Can your application use this player prop?
permalink: /player-props-checklist/
description: Test a sports data API against one player-points report. Check identity, access, paging cost, observation time and permission to display the result.
---

# Can your application use this player prop?

[Download the six-page buyer checklist (PDF)]({{ "/downloads/player-props-buyer-checklist.pdf" | relative_url }}). Use it with the analyst, engineer and editor who will sign off on the same report.

## Inspect one row

[Open the keyless NBA player-points sample](https://parlay-api.com/v1/sandbox/sports/basketball_nba/props?markets=player_points). In the December 1, 2026 check, the synthetic response contained a row for Sandbox Tatum, bookmaker key `fanduel`, market `player_points`, and a line of 37.5. The sandbox demonstrates how to parse the response. To evaluate a real report, verify a matching row on your own account.

## Resolve the player before selecting a price

Suppose a fictional roster has Jordan Lee (roster ID 17) and Jamie Lee (roster ID 34). The editor asks for Jordan's full-game points. Both display names abbreviate to J. Lee.

| Field | Record A | Record B | Required for the report |
|---|---|---|---|
| Fixture | Training game 7 | Training game 7 | Training game 7 |
| Display name | J. Lee | J. Lee | Jordan Lee |
| Verified local roster ID | 34 | Unknown | 17 |
| Market and period | Points, full game | Points, full game | Points, full game |
| Can this row be used? | Different player | Identity unresolved | Match all required fields |

The smallest missing piece for B is the link between that source row and roster ID 17. A search that returns either abbreviated name has not supplied that link. These local roster IDs belong only to this fictional exercise. They make no claim about which identifiers a provider supplies.

[Try the player identity and price exercises]({{ "/report-scope-practice/" | relative_url }}) to test your team on a matched row, a conflicting row and a missing field.

## Check the request and its cost

Use a server-side environment variable for your account key. An empty HTTP 200 returned no matching observation. For a 401, check the credential. For a 429, respect the supplied wait and your deadline. If the example says to wait 12 seconds but the report expires in five, end that run.

The documented props request costs 3 credits per page. The default limit is 5,000 rows and the maximum page limit is 10,000. Four pages per refresh cost 12 credits in this example. Two such refreshes cost 24 before retries. Use the [workload calculator](https://parlay-api.com/tools/api-workload?utm_source=field_guide&utm_medium=checklist&utm_campaign=props_buyer_checklist) with your own schedule, and check the [API reference](https://parlay-api.com/docs?utm_source=field_guide&utm_medium=checklist&utm_campaign=props_buyer_checklist) for the current rules.

## Check time and permission

A quote stamped 14:00:03 and received at 14:00:06 was unavailable at the analyst's 14:00:04 decision. [Run the six-message replay](https://jacobiusmakes.github.io/parlayapi-notebooks/point-in-time-replay/) to see where the answer changes. For actual prop rows, use `last_observed` when a provider observation time is available. The row age can fall back to time since the last write. Keep the receipt time recorded by your own collector.

Write down the intended audience, display or redistribution use, and the permission your project relies on. Check the [applicable terms](https://parlay-api.com/terms?utm_source=field_guide&utm_medium=checklist&utm_campaign=props_buyer_checklist) and plan for that use. Retain the report that the intended recipient actually accepted, including missing prices and unresolved fields.

When you have a specific player, event, book and market to check, [set up your own account](https://parlay-api.com/signup?utm_source=field_guide&utm_medium=checklist&utm_campaign=props_buyer_checklist).
