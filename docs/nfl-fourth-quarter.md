---
layout: default
title: Which NFL games got close in the fourth quarter?
description: Look up the third-quarter and final scores for all 272 games in the 2025 regular season. See which teams erased a deficit and which only closed the gap.
permalink: /nfl-fourth-quarter/
image:
  path: /nfl-score-assets/baltimore-buffalo-scorecard.png
  width: 1200
  height: 630
  alt: "Baltimore led Buffalo 34–19 after three quarters. Buffalo won 41–40."
field_note_updated: "2026-12-05T10:32:51Z"
---

# Which NFL games got close in the fourth quarter?

Buffalo opened the fourth quarter down **34–19** to Baltimore. The Bills won **41–40** on a field goal as time expired. Carolina also closed a big gap in Week 2. The Panthers trailed Arizona **27–9** after three and lost **27–22**. Both games ended within one score. Only Buffalo completed the comeback. [Bills game recap](https://www.buffalobills.com/news/bills-41-ravens-40-final-score-game-recap-stats-to-know)

Across the 2025 NFL regular season, **145 of 272 games** finished tied or within eight points. In **37** of those games, the teams had been more than eight points apart at the end of the third quarter. The trailing team won **12** of the 37 and lost **25**.

| After three quarters | Final within 8 | Final 9+ apart | Games |
| --- | ---: | ---: | ---: |
| Tied or within 8 | 108 | 28 | 136 |
| 9+ apart | 37 | 99 | 136 |

[Download the Baltimore–Buffalo score graphic (PNG)]({{ '/nfl-score-assets/baltimore-buffalo-scorecard.png' | relative_url }}).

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
