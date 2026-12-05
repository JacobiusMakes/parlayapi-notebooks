---
layout: default
field_note_updated: "2026-12-04T18:44:00Z"
title: Picking the right game
permalink: /fixture-selection/
description: "Choose the right game and reporting deadline. Try a football classroom exercise where the same home and away teams appear in two divisions on the same date."
---

# Picking the right game

For editors deciding which prices belong in a pregame report. The teams, bookmakers and prices in these exercises are fictional.

## Which event and market should I request first?

Choose one scheduled game, bookmaker, market and period. Write down the time at which you will make your decision. In the fictional Harbour League report, the brief calls for North Dock–East Bank on October 3 at 19:00 UTC, priced by Pier Desk for the full game including overtime.

- **Identify the game.** October 3 has fixture ID `HL-103`. The same teams play again on October 10 under `HL-110`. [Compare the two fixture records](https://github.com/JacobiusMakes/parlayapiR/blob/7462d8079d4c4e2131a6c2352fc559e96819a4fb/tutorials/fixture-report/fixtures.csv).
- **Check what the desk could see.** At the 18:55:00 UTC cutoff, the home price is 1.91. The matching away price, 2.02, first reaches the desk at 18:55:06. Leave the away cell empty in the earlier report. The apparent 2.25 belongs to the rematch. [Inspect the timestamped observations](https://github.com/JacobiusMakes/parlayapiR/blob/7462d8079d4c4e2131a6c2352fc559e96819a4fb/tutorials/fixture-report/observations.csv).

For your own event, [get an API key to check its coverage](https://parlay-api.com/signup?utm_source=github&utm_medium=field_guide&utm_campaign=fixture-selection&utm_content=worked_answer).

## Which game owns that 2.25?

North Dock plays East Bank twice. The away price of 2.25 belongs to next week’s game. Use the two start times to find what an editor could publish about tonight.

[Match the fixture](https://github.com/JacobiusMakes/parlayapiR/tree/main/tutorials/fixture-report)

For a doubleheader, even date, division and team order can agree twice. [Replay both baseball games]({{ "/fixture-lifecycle/" | relative_url }}) and check that your join retains their separate fixture IDs.

## Three away prices. Can any go in tonight’s report?

One is for the rematch, one comes from another bookmaker and one covers only the first half. Make your call at 18:55 UTC, then open the worked answer.

[Check the editor’s answer](https://github.com/JacobiusMakes/parlayapiR/tree/main/tutorials/fixture-report)

## Six seconds change the story

Freeze the fictional desk log at 18:55:00. Home is 1.91 and away is blank. Advance to 18:55:06 and the missing side arrives. Which timestamp would you put in the caption?

[Replay both deadlines](https://github.com/JacobiusMakes/parlayapiR/tree/main/tutorials/fixture-report)

## What breaks if you erase kickoff?

Make a copy of the scope card and clear the scheduled start. The same teams appear twice in the catalogue. Run the report and find the one field the editor needs to supply.

[Try the missing-field exercise](https://github.com/JacobiusMakes/parlayapiR/tree/main/tutorials/fixture-report)

## Hand an editor a CSV that says what was missing

Run the sample with base R and redirect the output to report.csv. The away row keeps its team, deadline and state even when its price cell is empty.

[Download the R exercise](https://github.com/JacobiusMakes/parlayapiR/releases/tag/fixture-report-v1)

## Which closing draw price belongs in the football report?

Your assignment is Harbor FC at home to Valley FC in division T0 on 16 August 2024. Two fictional rows have that date and those teams. One gives the closing draw as 3.25, the other as 3.55. What field settles it?

[Download the classroom workshop (ZIP)](https://github.com/JacobiusMakes/parlayapi-notebooks/releases/download/football-fixture-workshop-v1/football-fixture-workshop.zip). Unzip it and open `closing-odds.ipynb` in Jupyter. Set `SOURCE = "local"` and run all cells to read the included `season.csv`. The division selects 3.25 for T0. Change the division in `LOCAL_MATCH` to T1 and rerun to reproduce 3.55.

For a second round, return to T0 and set the date in `LOCAL_MATCH` to `30/08/2024`. This time even the division, date and ordered teams match two rows with conflicting prices. The notebook reports the ambiguity. The ZIP includes a printable worksheet and instructor key.

Need API access for your own fixtures? [Create a ParlayAPI account](https://parlay-api.com/signup?utm_source=github&utm_medium=field_guide&utm_campaign=fixture-selection).

When two players share an abbreviated name, [try the player identity example]({{ "/player-props-checklist/" | relative_url }}#resolve-the-player-before-selecting-a-price).

[All six field guides](https://jacobiusmakes.github.io/parlayapi-notebooks/)
