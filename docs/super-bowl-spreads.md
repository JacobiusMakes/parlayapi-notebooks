---
layout: default
permalink: /super-bowl-spreads/
title: How often did the Super Bowl favorite win and still miss the spread?
description: "Four favorites lifted the trophy with a winning margin below the listed spread. Explore 27 Super Bowls in CODAP or download the scorecard and newsroom graphic."
image:
  path: /downloads/super-bowl-spreads.png
  width: 1710
  height: 960
  alt: "Season-by-season results for the favorites in 27 Super Bowls."
field_note_updated: "2026-12-05T10:32:51Z"
---

# How often did the Super Bowl favorite win and still miss the spread?

The Rams beat Cincinnati 23–20 in February 2022. Los Angeles entered the game favored by 4½ points in the nflverse schedule. Three points won the championship. They left the Rams 1½ points short of the spread.

That happened **four times in 27 Super Bowls** from the 1999 through 2025 NFL seasons. Fourteen favorites won the game. Nine beat the listed spread, four won by less, and one won by exactly the spread. The other 13 games went to the underdog.

[![The 27 Super Bowls by season. Nine favorites covered, four won by less, one pushed and thirteen underdogs won.]({{ '/downloads/super-bowl-spreads.png' | relative_url }})]({{ '/downloads/super-bowl-spreads.png' | relative_url }})

[Download the newsroom PNG with its caption, nflverse credit and license embedded]({{ '/media-kit/graphics/super-bowl-spreads.png' | relative_url }}).

## Which four favorites won by less?

| NFL season | Championship result | Favorite | Listed margin | Winning margin |
| --- | --- | --- | ---: | ---: |
| 2003 | New England 32, Carolina 29 | New England | 7 | 3 |
| 2004 | New England 24, Philadelphia 21 | New England | 7 | 3 |
| 2008 | Pittsburgh 27, Arizona 23 | Pittsburgh | 6½ | 4 |
| 2021 | Los Angeles Rams 23, Cincinnati 20 | Los Angeles Rams | 4½ | 3 |

The 1999 Rams are the boundary case. St. Louis beat Tennessee 23–16 as a seven-point favorite. The seven-point winning margin exactly matched the spread, a *push*. Counting that game as a miss would inflate the answer from four to five.

## Explore all 27 games

[Open the scorecard in CODAP](https://codap.concord.org/app/?url=https%3A%2F%2Fjacobiusmakes.github.io%2Fparlayapi-notebooks%2Fdownloads%2Fsuper-bowl-spreads.codap) to open a graph and a linked table. Each dot represents one season. CODAP labels the four groups with their counts. [Save the CODAP document]({{ '/downloads/super-bowl-spreads.codap' | relative_url }}) to keep an editable copy. The **favorite margin** column shows the favorite’s final score minus its opponent’s. Subtract the **expected margin** to get **margin above line**. For the 2021 Rams the arithmetic is 3 − 4½ = −1½.

[Download the 27-game CSV]({{ '/downloads/super-bowl-spreads.csv' | relative_url }}) or [download the newsroom graphic]({{ '/downloads/super-bowl-spreads.png' | relative_url }}). For a caption, credit nflverse for the schedule data and ParlayAPI for the analysis and graphic. The data and graphic are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Where the line comes from

The season is the year the regular season began. The final in February 2026 belongs to the 2025 season. Each row uses the single spread in the [nflverse schedule](https://github.com/nflverse/nfldata/blob/722e551ac71fd68c9966a5aaf62960f98f2c405a/data/games.csv). A positive source line favors the designated home team. The schedule leaves the bookmaker and time of that quote unspecified. [Rebuild the scorecard in Python](https://github.com/JacobiusMakes/parlayapi-notebooks/tree/main/labs/super-bowl-spreads).

For a project that needs a particular sportsbook, [check ParlayAPI’s archive by sport and source](https://parlay-api.com/historical-coverage?utm_source=field_notes&utm_medium=football_research&utm_campaign=super_bowl_spreads). The lookup shows row counts and date bounds. Confirm the game and market in a priced sample before drawing a comparison.
