---
layout: default
field_note_updated: "2026-12-11T20:42:21Z"
title: Picking the right game
permalink: /fixture-selection/
description: "Download the 66 corrected Premier League fixture dates and check a historical export for results that appear before opening day."
---

# Picking the right game

For editors deciding which prices belong in a pregame report. The Harbour League examples use fictional teams and prices. The Premier League date audit uses historical results.

[Compare two schedules in your browser]({{ "/match-games/" | relative_url }}). Try a college basketball alias and a one-minute tipoff change. See which game IDs still need a manual check before joining prices.

## Which event and market should I request first?

Choose one scheduled game, bookmaker, market and period. Write down the time at which you will make your decision. In the fictional Harbour League report, the brief calls for North Dock–East Bank on October 3 at 19:00 UTC, priced by Pier Desk for the full game including overtime.

- **Identify the game.** October 3 has fixture ID `HL-103`. The same teams play again on October 10 under `HL-110`. [Compare the two fixture records](https://github.com/JacobiusMakes/parlayapiR/blob/7462d8079d4c4e2131a6c2352fc559e96819a4fb/tutorials/fixture-report/fixtures.csv).
- **Check what the desk could see.** At the 18:55:00 UTC cutoff, the home price is 1.91. The matching away price, 2.02, first reaches the desk at 18:55:06. Leave the away cell empty in the earlier report. The apparent 2.25 belongs to the rematch. [Inspect the timestamped observations](https://github.com/JacobiusMakes/parlayapiR/blob/7462d8079d4c4e2131a6c2352fc559e96819a4fb/tutorials/fixture-report/observations.csv).

For your own event, [get an API key to check its coverage](https://parlay-api.com/signup?utm_source=github&utm_medium=field_guide&utm_campaign=fixture-selection&utm_content=worked_answer).

## How did 66 results appear before opening day?

The 2019/20 Premier League opened on August 9, 2019. In one archived export, a backtest selecting games dated before opening day would admit **66 results from the following July**. One was Arsenal’s 4–0 win over Norwich on July 1, 2020. The score was right. The exported year was 2019. [Original data report](https://github.com/openfootball/football.json/issues/54) · [Premier League match report](https://www.premierleague.com/en/news/1697162)

Try the [archived season JSON](https://raw.githubusercontent.com/openfootball/football.json/3b8066e9c5825a84536185b8f11482cee3c7cb97/2019-20/en.1.json) and the [corrected JSON from OpenFootball](https://raw.githubusercontent.com/openfootball/football.json/254520874b77d916d77ce64888e7889963b4efc6/2019-20/en.1.json). Save the downloads as `before.json` and `corrected.json` in the same folder. Download the [season date checker]({{ "/downloads/check-season-dates.py" | relative_url }}) into that folder and run it with Python 3.8 or newer.

```sh
python3 check-season-dates.py before.json 2019-08-09 2020-07-26
python3 check-season-dates.py corrected.json 2019-08-09 2020-07-26
```

| File | Matches | Before opening day | After the final day |
| --- | ---: | ---: | ---: |
| Archived | 380 | 66 | 0 |
| Corrected | 380 | 0 | 0 |

OpenFootball merged the [season text correction](https://github.com/openfootball/england/pull/76) on December 11, 2026. The [earlier JSON export](https://github.com/openfootball/football.json/blob/3b8066e9c5825a84536185b8f11482cee3c7cb97/2019-20/en.1.json) still put those July games in 2019. On December 15, OpenFootball merged [our JSON correction](https://github.com/openfootball/football.json/pull/59). Only the year on 66 match dates changed. The corrected download matches [the file we submitted](https://raw.githubusercontent.com/JacobiusMakes/football.json/25fbebcbb5163bee2c16e45d60b434ab5c4d92cc/2019-20/en.1.json) byte for byte.

**Already imported that season?** [Download the 66 corrected fixture dates (CSV)]({{ "/downloads/premier-league-2019-20-date-corrections.csv" | relative_url }}). Match the season, both teams and the old date to your export. Check the two full-time scores before replacing the date in a working copy. The six affected Matchday 32 fixtures and all sixty from Matchdays 33–38 retain their scores.

For your own season, supply the actual first and last playing dates, including any postponements. A date inside that span can still be wrong. To establish what a model could have known before kickoff, also check when its input was available.

Did the wrong year change a sports headline? [Use the 380-match home advantage exercise]({{ "/home-advantage/" | relative_url }}) to compare what the two exports say about the restart.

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

[Download the classroom workshop (ZIP)](https://github.com/JacobiusMakes/parlayapi-notebooks/releases/download/football-fixture-workshop-v2/football-fixture-workshop.zip). Unzip it and open `closing-odds.ipynb` in Jupyter. Set `SOURCE = "local"` and run all cells to read the included `season.csv`. The division selects 3.25 for T0. Change the division in `LOCAL_MATCH` to T1 and rerun to reproduce 3.55.

For a second round, return to T0 and set the date in `LOCAL_MATCH` to `30/08/2024`. This time even the division, date and ordered teams match two rows with conflicting prices. The notebook reports the ambiguity. The ZIP includes a printable worksheet and instructor key.

### Did the away price fall from 3.10 to 3?

Try replacing the last `3.10` on the first data row of a **copy** of `season.csv` with `3,10` in a text editor. In a comma-separated file, that extra comma creates a new column. The earlier notebook accepted `3` and dropped the `10`. No price moved. The export changed.

Replace older downloads with the ZIP above. Version 2 stops on the extra column. To fix the file, export with decimal points and keep a blank field for each missing price. Recheck that first row. Its three closing prices should read 2.30, 3.25 and 3.10.

Need API access for your own fixtures? [Create a ParlayAPI account](https://parlay-api.com/signup?utm_source=github&utm_medium=field_guide&utm_campaign=fixture-selection).

When two players share an abbreviated name, [try the player identity example]({{ "/player-props-checklist/" | relative_url }}#resolve-the-player-before-selecting-a-price).

[All six field guides](https://jacobiusmakes.github.io/parlayapi-notebooks/)
