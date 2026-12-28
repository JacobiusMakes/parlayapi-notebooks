---
layout: default
title: Which World Cup scorelines became more common?
description: "Query 360 men's World Cup matches in DuckDB, compare scorelines across five tournaments and download the match-level Parquet data."
permalink: /world-cup-scorelines-duckdb/
field_note_updated: "2026-12-28T13:02:02Z"
croissant: /downloads/world-cup-matches.croissant.json
---

# Which World Cup scorelines became more common?

Seven group games finished 0–0 in 2026. Six did in 2022. Scoreless draws were **less common** in 2026 because the group stage grew from 48 to 72 games. Their share fell from 12.5% to 9.7%.

Try 1–0 to count narrow wins. Choose the knockout stage to see which matches were level at 90 minutes, even when a team went on to win in extra time or on penalties. Either team can have the higher score. After running a comparison, open its permanent link or download the matches behind the counts. Each CSV row includes the tournament, source row, teams and regulation score.

<form id="scoreline-form">
  <fieldset>
    <legend>Compare a regulation score</legend>
    <p><label>First score <input name="goals1" type="number" min="0" max="15" step="1" value="0" required style="width:4.5rem"></label>
    <label>Second score <input name="goals2" type="number" min="0" max="15" step="1" value="0" required style="width:4.5rem"></label></p>
    <p><label>Stage <select name="stage"><option value="group">Group</option><option value="knockout">Knockout, including third-place games</option></select></label></p>
    <button type="submit" disabled>Compare scorelines</button>
  </fieldset>
</form>
<p id="scoreline-status" role="status"></p>
<noscript>The table below shows the default 0–0 group comparison. Download the Parquet and SQL files below to run a different comparison in DuckDB.</noscript>
<table id="scoreline-results">
<caption>Group matches at 0–0 after regulation</caption>
<thead><tr><th scope="col">World Cup</th><th scope="col">At this score</th><th scope="col">Matches played</th><th scope="col">Share</th></tr></thead>
<tbody>
<tr><td>2010</td><td>6</td><td>48</td><td>12.5%</td></tr>
<tr><td>2014</td><td>5</td><td>48</td><td>10.4%</td></tr>
<tr><td>2018</td><td>1</td><td>48</td><td>2.1%</td></tr>
<tr><td>2022</td><td>6</td><td>48</td><td>12.5%</td></tr>
<tr><td>2026</td><td>7</td><td>72</td><td>9.7%</td></tr>
</tbody></table>
<p id="scoreline-actions" hidden>
  <a id="scoreline-permalink">Link to this comparison</a> ·
  <a id="scoreline-download">Download match rows (CSV)</a>
</p>
<script type="module" src="{{ '/scoreline-assets/explorer.js' | relative_url }}"></script>

## Run the comparison in DuckDB

Download the [match-level Parquet file]({{ '/downloads/world-cup-matches.parquet' | relative_url }}) and the [SQL query]({{ '/downloads/scoreless-groups.sql' | relative_url }}) to the same directory. Open a DuckDB shell there and enter `.read scoreless-groups.sql`. To trace a result, try this query for the 2018 group's only scoreless draw.

```sql
SELECT match_date, team1, team2
FROM 'world-cup-matches.parquet'
WHERE tournament = 2018 AND stage = 'Group'
  AND regulation1 = 0 AND regulation2 = 0;
```

## Would your model miss a third of the draws?

Argentina won the 2022 final. For a model predicting the result after regulation, the correct label is **Draw**. Argentina and France were level at 2–2 after 90 minutes plus stoppage time.

In this file, counting a draw only when `winner` is empty finds **62 of 93** regulation draws. The other 31 games produced a winner later, 12 in extra time and 19 in shoot-outs. Across 360 matches that shortcut drops the share of draws from **25.8% to 17.2%**.

[Download the 31 test cases]({{ '/downloads/missed-draws.csv' | relative_url }}) or [run the audit in DuckDB]({{ '/downloads/missed-draws.sql' | relative_url }}). Save the SQL beside [the Parquet file]({{ '/downloads/world-cup-matches.parquet' | relative_url }}) and enter `.read missed-draws.sql` in DuckDB. Join on `tournament` and `source_row` to test your own classifier. Every row should have the regulation label `X` for draw.

**Check the input side too.** [Open a public Premier League sample in ParlayAPI](https://parlay-api.com/try?sport=soccer_epl&utm_source=github_pages&utm_medium=dataset&utm_campaign=soccer_market_check&utm_content=duckdb_draw_audit). Select the book count beside a game and look for both teams and Draw at one source. An empty sample leaves that question open. This is a separate market example. The World Cup files contain results only.

## Load the matches in Python

Download the 360 matches as [CSV](https://github.com/JacobiusMakes/parlayapi-notebooks/releases/download/world-cup-scorelines-v1/matches.csv) for a spreadsheet or [Parquet]({{ '/downloads/world-cup-matches.parquet' | relative_url }}) for DuckDB or pandas. Each row is one match. Use `tournament` and `source_row` together to identify it across both files.

**How many games had at least three goals in regulation?** Of 96 knockout games, 44 did. Including extra time gives 52. Incorrectly adding the shoot-out kicks too gives 68. [Download the 24 games that change labels](https://jacobiusmakes.github.io/parlayapi-notebooks/downloads/world-cup-totals-25.csv) or rerun the calculation in Python.

- <span lang="pt-BR">Brasil x Croácia, oito gols?</span> [Português · Python](https://github.com/JacobiusMakes/parlayapi-notebooks/blob/main/labs/world-cup-scorelines/gols.pt-BR.ipynb) · [Colab](https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/labs/world-cup-scorelines/gols.pt-BR.ipynb)
- <span lang="es">¿Marruecos ganó 3-0 a España en 90 minutos?</span> [Español · Python](https://github.com/JacobiusMakes/parlayapi-notebooks/blob/main/labs/world-cup-scorelines/goles.es.ipynb) · [Colab](https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/labs/world-cup-scorelines/goles.es.ipynb)

[Play the five-finals quiz]({{ '/world-cup-finals-quiz/' | relative_url }}). Pick the one men's World Cup final since 2010 that was settled in regulation, then open its scorecard.

Was the 2022 final a 4–2 win in regulation? The [Croissant dataset description]({{ page.croissant | relative_url }}) gives regulation, extra time and shoot-outs their own fields. The following example downloads the match table and looks up Argentina–France by its tournament and OpenFootball row number.

[Open the Python notebook in Colab](https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/labs/world-cup-scorelines/match-phases.ipynb) to count the knockout matches in each edition that went beyond 90 minutes and choose a final to inspect.

To use your own Python environment, install the reader with `python -m pip install mlcroissant==1.1.1`, then run the example below.

```python
import mlcroissant as mlc

url = "https://jacobiusmakes.github.io/parlayapi-notebooks/downloads/world-cup-matches.croissant.json"
matches = mlc.Dataset(url).records(record_set="matches")
final = next(row for row in matches
             if (row["matches/tournament"], row["matches/source_row"]) == (2022, 64))

for phase in ("regulation", "extra_time", "shootout"):
    print(phase, final[f"matches/{phase}1"], final[f"matches/{phase}2"])
```

The output reads `regulation 2 2`, `extra_time 3 3` and `shootout 4 2`. The extra-time score includes regulation. The last pair counts converted penalties. In matches that ended in regulation, the two later phases have missing values (`None`).

## What one row represents

The file contains all 360 matches in the five men's World Cups from 2010 through 2026. Tournament and source row identify each match. Team order follows the source. Regulation includes stoppage time. Extra-time columns contain the cumulative score when that phase was played. Shoot-out columns contain converted kicks. A missing phase stays null.

Match data comes from [OpenFootball’s CC0 records](https://github.com/openfootball/worldcup.json/tree/516d3825c3bd23fdc298c4014e84bde78f2d4965). ParlayAPI prepared this edition. [Inspect the column definitions and source](https://github.com/JacobiusMakes/parlayapi-notebooks/tree/main/labs/world-cup-scorelines) or [explore the five finals and their shoot-outs]({{ '/world-cup-results/' | relative_url }}).

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Dataset",
  "name": "Men's World Cup match scorelines, 2010–2026",
  "description": "360 match records from five men's World Cups with separate regulation, cumulative extra-time and shoot-out scores, team order, stage, date and result.",
  "url": "{{ page.url | absolute_url }}",
  "creator": {"@type": "Organization", "name": "OpenFootball", "url": "https://github.com/openfootball"},
  "publisher": {"@type": "Organization", "name": "ParlayAPI", "url": "https://parlay-api.com"},
  "isBasedOn": "https://github.com/openfootball/worldcup.json/tree/516d3825c3bd23fdc298c4014e84bde78f2d4965",
  "license": "https://creativecommons.org/publicdomain/zero/1.0/",
  "isAccessibleForFree": true,
  "distribution": [
    {"@type": "DataDownload", "encodingFormat": "application/vnd.apache.parquet", "contentUrl": "{{ '/downloads/world-cup-matches.parquet' | absolute_url }}"},
    {"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": "https://github.com/JacobiusMakes/parlayapi-notebooks/releases/download/world-cup-scorelines-v1/matches.csv"}
  ]
}
</script>
