---
layout: default
title: Did Premier League home advantage survive the restart?
permalink: /home-advantage/
description: "One archive put 66 matches in the wrong year. See how that reverses the home-win comparison, then test it with 380 corrected fixtures."
field_note_updated: "2026-12-11T22:09:00Z"
---

# Did Premier League home advantage survive the restart?

A sports desk runs the 2019/20 numbers and gets a headline: **home teams won less often after the June restart**. A second analyst uses the same teams and final scores and gets the opposite result. Which headline survives a fixture check?

[Download the 380-match classroom CSV](premier-league-restart.csv). It opens in Excel, Google Sheets, R or Python. Every row is a completed match. You can finish the exercise offline.

## Test the headline

1. Look up Arsenal at home to Norwich. Find the date and final score. Then find their return fixture using the same `pair_id`.
2. Add a column called `home_win`. In a spreadsheet, put `=IF(F2>G2,1,0)` in H2 and fill down. A draw counts as zero. Make a pivot table with `phase` as the rows. Show both the **count** and the **average** of `home_win`. Format the average as a percentage.
3. Keep only club pairs that played in both phases. To do this in the spreadsheet, name I1 `restart_games_in_pair`. Enter `=COUNTIFS($C$2:$C$381,C2,$B$2:$B$381,"restart")` in I2 and fill down. Make a second pivot using A1:I381. Filter `restart_games_in_pair` to 1 in that pivot and repeat the count and average. Now compare the same opponents at opposite venues.
4. Give an editor one sentence about what you observed and one detail you would need before attributing it to spectators.

<details markdown="1">
<summary>Open the editor’s answer key</summary>

Arsenal beat Norwich 4–0 on July 1, 2020. Their game at Norwich on December 1, 2019 ended 2–2.

| Fixtures included | Before the suspension | From June 17, 2020 |
| --- | ---: | ---: |
| All corrected fixtures | 129 home wins / 288 games (44.8%) | 43 / 92 (46.7%) |
| Only club pairs appearing in both periods | 42 / 92 (45.7%) | 43 / 92 (46.7%) |
| Earlier export, split by the June date alone | 162 / 354 (45.8%) | 10 / 26 (38.5%) |

The earlier export dated 66 July 2020 matches to July 2019, **before the season opened**. A date split sent all 66 to the earlier group. Correcting the year reverses the direction of the comparison. Within the 92 pairs that played in both periods, the home side won just one more game in the restart fixtures.

Pairing keeps the opponents the same. It also swaps which club was at home. The schedule, team form and the long interruption all matter. The file has no attendance measurements. These match results alone cannot isolate a crowd effect.

</details>

## Read the file

| Column | Meaning |
| --- | --- |
| `played_on` | Actual match date, written YYYY-MM-DD. |
| `phase` | `before` covers August 9, 2019 through March 9, 2020. `restart` covers June 17 through July 26, 2020. |
| `pair_id` | Identifier for two clubs within this season. Both fixtures share it. |
| `home`, `away` | Club names in venue order. |
| `home_goals`, `away_goals` | Full-time goals for each club, including zero. |

The source is OpenFootball’s public-domain English league archive. The CSV contains all 380 fixtures, with both venues represented for each of 190 club pairs. All seven columns are populated. [Corrected season source](https://github.com/openfootball/england/blob/6e4993ec11ef5f5951ad0d6406f2c98eafa57c34/2019-20/1-premierleague.txt) · [Earlier JSON export](https://github.com/openfootball/football.json/blob/3b8066e9c5825a84536185b8f11482cee3c7cb97/2019-20/en.1.json) · [Data dedication](https://github.com/openfootball/england/blob/6e4993ec11ef5f5951ad0d6406f2c98eafa57c34/README.md#license).

[Download the Python 3 builder](build_dataset.py) and run `python3 build_dataset.py > season.csv`. It downloads [OpenFootball’s corrected JSON](https://raw.githubusercontent.com/openfootball/football.json/254520874b77d916d77ce64888e7889963b4efc6/2019-20/en.1.json), checks its SHA-256 digest and writes the classroom CSV.

Already saved the corrected file as `corrected.json`? Run `python3 build_dataset.py --source corrected.json > season.csv` to rebuild the same 380 rows offline. If you imported the earlier dates, [get the fixture correction sheet]({{ "/fixture-selection/" | relative_url }}#how-did-66-results-appear-before-opening-day).

[Test the same dates in a prediction model]({{ "/premier-league-backtest/" | relative_url }}). The extra 66 results changed one decision in 26 matches.

For a project using current games, [open the Premier League preview](https://parlay-api.com/try?sport=soccer_epl&utm_source=owned&utm_medium=classroom&utm_campaign=fixture-selection&utm_content=home_advantage).
