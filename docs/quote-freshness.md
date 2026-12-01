---
layout: default
title: Checking quote freshness
permalink: /quote-freshness/
description: "Use a spreadsheet to compare source and receipt times, test a 60-second age limit, and distinguish a missing timestamp from a missing price."
---

# Checking quote freshness

For spreadsheet users checking two UTC clocks against a fixed review time. All six quotes are invented.

## Which timestamp tells me how old a quote is?

Subtract the source’s last update time from your review time. A receipt time tells you when your system saw the record. In this fictional example, all three clocks use UTC.

| Question at 18:00:00 | Calculation | Answer |
| --- | --- | --- |
| How old is East’s quoted price? | Review minus source update at 17:58:35 | 85 seconds |
| How much time elapsed before receipt? | Receipt at 17:59:59 minus source update at 17:58:35 | 84 seconds |
| How long has the row been in the sheet? | Review minus receipt at 17:59:59 | 1 second |

A 60-second source-age limit excludes East. If the source update field is empty or its meaning is undocumented, source age stays unknown. You can still report the receipt time. [Check the six fictional rows and formulas in the workbook](https://github.com/JacobiusMakes/parlayapi-sheets/blob/22e1e641f504a1827caab0ce8bd8db0ac9dfa287/workbooks/quote-freshness/quote-freshness.xlsx).

To inspect the timestamp fields on a response for your project, [get a ParlayAPI key](https://parlay-api.com/signup?utm_source=github&utm_medium=field_guide&utm_campaign=quote-freshness&utm_content=worked_answer).

## It arrived one second ago. How old is it?

East reached the sheet at 17:59:59. Its source last changed at 17:58:35. At 18:00:00, calculate its age and its time in transit, then check the workbook’s two answers.

[Open the freshness workbook](https://github.com/JacobiusMakes/parlayapi-sheets/tree/main/workbooks/quote-freshness)

## Which quote joins when the limit moves from 60 to 90?

Change D5 from 60 to 90 in the sample workbook. The qualifying count goes from two to three. Find the newly eligible source and explain why West still misses the review.

[Change the age limit](https://github.com/JacobiusMakes/parlayapi-sheets/tree/main/workbooks/quote-freshness)

## Does exactly 60 seconds count?

Central sits right on the example’s 60-second limit. Move the limit down by one second and watch its status change. That single row makes the boundary easy to check.

[Test the boundary in the sheet](https://github.com/JacobiusMakes/parlayapi-sheets/tree/main/workbooks/quote-freshness)

## A blank timestamp and a blank price need different fixes

Compare South and Coastal in the six-row sheet. South needs a source update time. Coastal needs a price. Use the status column to decide what you would ask each source for.

[Inspect the two missing fields](https://github.com/JacobiusMakes/parlayapi-sheets/tree/main/workbooks/quote-freshness)

## Make row 17 your first test case

Jump to A17, enter a fictional source, price and two UTC times, then tab across. The formulas calculate age and transit against the same review time as the six worked rows.

[Add a quote to the workbook](https://github.com/JacobiusMakes/parlayapi-sheets/tree/main/workbooks/quote-freshness)

Connecting a workbook to your own account? [Create a ParlayAPI account](https://parlay-api.com/signup?utm_source=github&utm_medium=field_guide&utm_campaign=quote-freshness).

[All six field guides](https://jacobiusmakes.github.io/parlayapi-notebooks/)
