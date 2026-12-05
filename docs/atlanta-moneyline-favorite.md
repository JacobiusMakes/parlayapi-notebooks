---
layout: default
title: Which team was favored when both moneylines had a minus sign?
description: "Four BetRivers prices from Philadelphia at Atlanta show how the favorite changed in the pregame market. Download both sides and check the math."
permalink: /atlanta-moneyline-favorite/
field_note_updated: "2026-12-05T07:15:00Z"
---

# Which team was favored when both moneylines had a minus sign?

Atlanta was −110. Philadelphia was −113. Both teams had a minus sign, but Philadelphia paid slightly less on a win. At that moment, it was the narrow favorite at BetRivers.

Four minutes earlier, the same book had Atlanta favored. Here are the two pregame observations from December 4, 2026. The times are the update times reported for that market in the public NBA preview.

| Market time (UTC) | Atlanta | Philadelphia | Favorite at this book |
| --- | ---: | ---: | --- |
| 20:04:07 | −122 | −103 | Atlanta |
| 20:08:07 | −110 | −113 | Philadelphia |

[Download the four observations as CSV]({{ '/downloads/atlanta-two-sided-moneyline.csv' | relative_url }}). Each row includes the event ID, side, sportsbook, market time and HTTP response time. The two snapshots show that the favorite changed between observations. They leave the exact instant and cause unknown.

## Why do both teams look more than 50% likely?

A price of −110 means risking $110 for $100 in net profit on a win. Its break-even rate is 110 ÷ 210, or **52.38%**. Philadelphia at −113 implies **53.05%**. Add the two and you get **105.43%**. That excess over 100% is the overround in this two-way quote.

One way to compare the sides is to divide each implied rate by their sum. Under that proportional adjustment, Atlanta’s share went from **51.99%** to **49.68%**. Those figures describe the book’s prices under one margin-removal convention. The team’s actual chance of winning remains unknown.

## Try it with another game

[Open the public NBA preview](https://parlay-api.com/try?utm_source=field_notes&utm_medium=basketball_example&utm_campaign=two_sided_moneyline). Choose one event, one book and its two team moneylines from the same market update. [Copy the moneyline worksheet](https://docs.google.com/spreadsheets/d/1SsyR_17CCVkrwuzmt_BD57pOOvFDIFJ0SVhQXyh-_pg/edit) and paste the prices into adjacent rows in column A. Add the two break-even percentages in column D. Subtract 100 percentage points to measure the overround. In the later Atlanta example, it was 5.43 percentage points.
