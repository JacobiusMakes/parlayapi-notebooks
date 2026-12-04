---
layout: default
field_note_updated: "2026-12-04T13:43:21Z"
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
| How old was the update when the sheet received it? | Receipt at 17:59:59 minus source update at 17:58:35 | 84 seconds |
| How long has the row been in the sheet? | Review minus receipt at 17:59:59 | 1 second |

A 60-second source-age limit excludes East. If the source update field is empty or its meaning is undocumented, source age stays unknown. You can still report the receipt time. [Check the six fictional rows and formulas in the workbook](https://github.com/JacobiusMakes/parlayapi-sheets/blob/5858106d3f75414917d2236ef97353027e11cd2b/workbooks/quote-freshness/quote-freshness.xlsx).

To inspect the timestamp fields on a response for your project, [get a ParlayAPI key](https://parlay-api.com/signup?utm_source=github&utm_medium=field_guide&utm_campaign=quote-freshness&utm_content=worked_answer).

If only some venues appear in a response, [compare the visible average age with a complete fictional feed]({{ '/missing-observations/' | relative_url }}). You can remove the oldest rows or an entire venue.

## Check a market time in a real spreadsheet row

[Download a public NBA moneyline sample as CSV](https://jacobiusmakes.github.io/parlayapi-sheets/). Choose **Fetch NBA preview**, then **Download CSV** if the response has prices. Open the file in Sheets or Excel and choose one event ID, bookmaker and team outcome.

Column F gives the American price. Column G copies the market update time supplied with that price. Record your own UTC review time in a separate column. A blank G leaves the market age unknown. Another bookmaker can report a different time for the same game.

## Can I tell whether the API took 84 seconds?

East’s source update and your receipt are 84 seconds apart. That interval includes any time the price was already sitting in a feed or cache before your request. To time the request itself, start a monotonic timer on the client immediately before sending it and stop it after reading the full response body.

Suppose the client log adds a request start and the server supplies a documented timestamp for when it prepared this response. For this fictional timeline, the UTC clocks are synchronized.

| Observation | Time (UTC) | What it measures |
| --- | --- | --- |
| Source records the price update | 17:58:35.000 | Start of the quote-age calculation |
| Client starts the request | 17:59:58.500 | Start of this client's request timer |
| Server prepares the response | 17:59:58.800 | The update is already 83.8 seconds old |
| Client finishes reading the body | 17:59:59.000 | End of the request timer, 0.500 seconds after it started |
| Analyst reviews the row | 18:00:00.000 | The quote is 85 seconds old |

The half-second includes work by the client, server and network. Measuring network time alone would take additional instrumentation. If the source timestamp is absent, you can still measure the half-second request but quote age stays unknown. If the response has a generic HTTP date, check what it means before treating it as a server observation of the price.

<video controls playsinline preload="none" width="288" height="512" style="max-width:100%;height:auto" aria-label="Quote age and request duration walkthrough" poster="{{ "/downloads/quote-age-poster.jpg" | relative_url }}">
  <source src="{{ "/downloads/quote-age-and-request-time.mp4" | relative_url }}" type="video/mp4">
  <track kind="captions" srclang="en" label="English" src="{{ "/downloads/quote-age-and-request-time.vtt" | relative_url }}" default>
  <track kind="captions" srclang="es" label="Español" src="{{ "/downloads/quote-age-and-request-time.es.vtt" | relative_url }}">
</video>

[Download the 43-second walkthrough]({{ '/downloads/quote-age-and-request-time.mp4' | relative_url }}) or [download the English captions]({{ "/downloads/quote-age-and-request-time.vtt" | relative_url }}).

[Download the corrected workbook](https://github.com/JacobiusMakes/parlayapi-sheets/releases/download/quote-freshness-v1.1/quote-freshness.xlsx)

To inspect an actual response, [open the public NBA preview](https://parlay-api.com/try?utm_source=github&utm_medium=field_guide&utm_campaign=quote-freshness&utm_content=video_preview) and load one board. Record a named bookmaker’s moneyline price and its available market update time. Report missing timestamps as unknown.

## It arrived one second ago. How old is it?

East reached the sheet at 17:59:59. Its source last changed at 17:58:35. At 18:00:00, calculate its age at review and the lag from update to receipt, then check the workbook’s two answers.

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

Jump to A17, enter a fictional source, price and two UTC times, then tab across. Column E calculates age at the fixed review time. Column F subtracts the source update from the time the sheet received the row.

[Add a quote to the workbook](https://github.com/JacobiusMakes/parlayapi-sheets/tree/main/workbooks/quote-freshness)

Connecting a workbook to your own account? [Create a ParlayAPI account](https://parlay-api.com/signup?utm_source=github&utm_medium=field_guide&utm_campaign=quote-freshness).

[All six field guides](https://jacobiusmakes.github.io/parlayapi-notebooks/)

[Test your clock and fixture decisions in the sports desk quiz]({{ '/sports-data-quiz/' | relative_url }}).

## What if I have a source report?

A sportsbook-level poll and an individual quote have different clocks. [Open the source report reader]({{ "/source-quality-reader/" | relative_url }}) to compare the latest source signal with the latest priced archive write. The fictional Harbor example shows a two-second poll age alongside an 81-second archive write age.
