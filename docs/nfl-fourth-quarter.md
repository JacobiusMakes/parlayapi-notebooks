---
layout: default
title: Which NFL games got close in the fourth quarter?
description: Compare 2025 against a decade of NFL scores and win probabilities. Download 2,895 games and see how often a late rally turned into a win.
permalink: /nfl-fourth-quarter/
image:
  path: /nfl-score-assets/baltimore-buffalo-scorecard.png
  width: 1200
  height: 630
  alt: "Baltimore led Buffalo 34–19 after three quarters. Buffalo won 41–40."
field_note_updated: "2026-12-26T02:10:16Z"
---

# Which NFL games got close in the fourth quarter?

Buffalo opened the fourth quarter down **34–19** to Baltimore. The Bills won **41–40** on a field goal as time expired. Carolina also closed a big gap in Week 2. The Panthers trailed Arizona **27–9** after three and lost **27–22**. Both games ended within one score. Only Buffalo completed the comeback. [Bills game recap](https://www.buffalobills.com/news/bills-41-ravens-40-final-score-game-recap-stats-to-know)

Across the 2025 NFL regular season, **145 of 272 games** finished tied or within eight points. In **37** of those games, the teams had been more than eight points apart at the end of the third quarter. The trailing team won **12** of the 37 and lost **25**.

| After three quarters | Final within 8 | Final 9+ apart | Games |
| --- | ---: | ---: | ---: |
| Tied or within 8 | 108 | 28 | 136 |
| 9+ apart | 37 | 99 | 136 |

[Download the Baltimore–Buffalo score graphic (PNG)]({{ '/nfl-score-assets/baltimore-buffalo-scorecard.png' | relative_url }}).

## Was 65 unusual?

For every Buffalo fan who remembers the 15-point comeback, there’s a Carolina fan who watched an 18-point deficit turn into a five-point loss. Both games helped push the count of close finishes up. Elsewhere, 28 games that started the fourth within eight ended at least nine apart. The net increase was nine, but **65 games switched groups**.

That’s **23.9%**, the second-lowest share across these eleven regular seasons. Only 2021 had a smaller share of games switch groups. The ten seasons before 2025 combined for 726 changes in 2,623 games (27.7%). Each game counts once, even if the lead changed hands five times.

| Season | Games | In | Out | Changed |
| --- | ---: | ---: | ---: | ---: |
| 2015 | 256 | 41 | 30 | 27.7% |
| 2016 | 256 | 43 | 24 | 26.2% |
| 2017 | 256 | 39 | 44 | 32.4% |
| 2018 | 256 | 46 | 30 | 29.7% |
| 2019 | 256 | 40 | 31 | 27.7% |
| 2020 | 256 | 46 | 33 | 30.9% |
| 2021 | 272 | 30 | 33 | 23.2% |
| 2022 | 271 | 40 | 34 | 27.3% |
| 2023 | 272 | 37 | 33 | 25.7% |
| 2024 | 272 | 41 | 31 | 26.5% |
| **2025** | **272** | **37** | **28** | **23.9%** |

### What would the scores alone predict?

Take Buffalo. Of the 44 earlier games with a 15-point gap after three quarters, 14 finished within eight. So Buffalo’s game contributes 14/44, or about 0.32, to the number we’d expect to move in. Now take an eight-point game. Of 111 such games, 36 moved out.

Repeat that calculation for all 272 games using only 2015–24 to estimate each rate. Match the exact absolute margin through 16 points, then pool gaps of 17 or more because large deficits get rare. We’d expect **41.9 to move in and 33.7 to move out**, about 76 changes in all. Both directions came in below that benchmark. Switching the cutoff to seven points gives 68 actual changes against about 76 expected.

### How often did the team behind actually win?

Start with all 136 teams down nine or more, including the ones that never got close. At the third-quarter marker, nflverse put Buffalo’s win probability at 6.2%. Denver, down 19–0 to the Giants in Week 7, was at 3.9%. Both won by a point.

Adding the trailing teams’ win probabilities across those 136 games gives **8.75 expected wins**. They won **12**, with no ties. Counting only the 37 games that finished close would let the final score decide who got into the forecast.

The first calculation asks where the final margin lands. The second asks who wins. The NFL had fewer games cross the eight-point boundary than the score comparison suggested, even as more big comebacks succeeded than the win probabilities suggested. One season is too little evidence to conclude the model consistently underrates comebacks.

[Download all 2,895 games (CSV)]({{ '/nfl-score-assets/2015-2025.csv' | relative_url }}) · [Reproduce both comparisons in Python](https://github.com/JacobiusMakes/parlayapi-notebooks/tree/main/labs/nfl-fourth-quarter#compare-eleven-seasons)

## Find a game

Scores below list the away team first. Choose a team or change the cutoff to seven points to see how the game list changes.

<form id="margin-controls" hidden>
  <label>Team <select id="margin-team"><option value="">All teams</option></select></label>
  <label>Point cutoff <select id="margin-cut"><option value="8">8 points</option><option value="7">7 points</option></select></label>
  <label>Game list <select id="margin-group"><option value="tightened">Outside after three, within at final</option><option value="widened">Within after three, outside at final</option><option value="both">Within at both snapshots</option><option value="neither">Outside at both snapshots</option><option value="all">All games</option></select></label>
</form>
<p id="margin-status" role="status">The game finder uses the score file linked below.</p>
<div id="margin-wrap" hidden>
  <table id="margin-table"><caption>2025 regular season · Away score first</caption><thead><tr><th scope="col">Week</th><th scope="col">Away at home</th><th scope="col">After three</th><th scope="col">Final</th></tr></thead><tbody></tbody></table>
</div>
<style>
#margin-controls:not([hidden]) { display:flex; flex-wrap:wrap; gap:12px 18px; align-items:end; }
#margin-controls label { display:grid; gap:4px; font-weight:600; max-width:100%; }
#margin-controls select { font:inherit; font-weight:400; background:white; color:#18232b; padding:5px; max-width:100%; }
#margin-wrap { max-height:29rem; overflow:auto; }
#margin-table { margin:0; font-variant-numeric:tabular-nums; }
#margin-table th { background:#eff4f7; color:#172733; }
#margin-table caption { text-align:left; padding:6px 0; }
@media(max-width:490px) { #margin-table td,#margin-table th { padding:5px 7px; } }
</style>
<script defer src="{{ '/nfl-score-assets/game-finder.js' | relative_url }}"></script>

[Download all 272 games as CSV]({{ '/nfl-score-assets/2025-quarter-and-final.csv' | relative_url }}). The file includes each game’s ID, date, week, teams, both scores at each snapshot and an overtime indicator. Final scores include overtime. A tie counts as within either cutoff. The two snapshots cannot tell you when a lead changed or how long a game was close.

For the kicking plays behind a final score, [look up extra points by player and game]({{ '/nfl-kicker-extra-points/' | relative_url }}). The CSV separates misses from blocks.

[Download the Buffalo–Baltimore score graphic with its caption and data credit embedded]({{ '/media-kit/graphics/baltimore-buffalo-scorecard.png' | relative_url }}).

## Reproduce the counts in R

```r
games <- read.csv("https://jacobiusmakes.github.io/parlayapi-notebooks/nfl-score-assets/2025-quarter-and-final.csv")
after_three <- abs(games$home_after_q3 - games$away_after_q3)
final <- abs(games$home_final - games$away_final)
table(within_8_after_three = after_three <= 8, within_8_at_final = final <= 8)
```

ParlayAPI derived these score snapshots from nflverse play-by-play and the schedule maintained by Lee Sharpe. Each game has one end-of-third-quarter marker, and its final score agrees across both sources. Data is available under CC BY 4.0. [Play-by-play](https://github.com/nflverse/nflverse-data/releases/tag/pbp) · [Schedule](https://github.com/nflverse/nfldata) · [Extraction code](https://github.com/JacobiusMakes/parlayapi-notebooks/tree/main/labs/nfl-fourth-quarter) · [Data license](https://creativecommons.org/licenses/by/4.0/)

For work on current bookmaker prices, [inspect the public NFL odds preview](https://parlay-api.com/v1/try/americanfootball_nfl/odds). Historical scores and bookmaker quotes answer different questions. A project that needs authenticated odds can [review request costs](https://parlay-api.com/v1/meta/credit-costs) and [get a ParlayAPI key](https://parlay-api.com/signup?utm_source=field_notes&utm_medium=football_research&utm_campaign=nfl_quarter_scores).
