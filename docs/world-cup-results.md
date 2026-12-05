---
layout: default
field_note_updated: "2026-12-05T10:32:51Z"
title: Working with World Cup results
permalink: /world-cup-results/
description: "Look up every match for a team in Excel or your browser. Compare regulation, extra-time and shoot-out scores across five men’s World Cups."
image:
  path: /images/knockout-shares.png
  alt: "The share of knockout matches going beyond 90 minutes fell from 8 of 16 in 2014 to 9 of 32 in 2026."
---

# Working with World Cup results

Explore results from five men’s World Cups using the published OpenFootball records. [Load the matches in Python]({{ '/world-cup-scorelines-duckdb/#load-the-matches-in-python' | relative_url }}) to check the three scores in the 2022 final, or look up a team below. The report-desk exercise uses fictional records.

[Replay the final minutes of the 2023 Women’s World Cup group stage]({{ '/womens-world-cup-group-e/' | relative_url }}). Change Portugal–United States from 0–0 to 1–0 and compare both tables.

## Follow your team from the group stage to its last match

[Download the Excel match finder]({{ '/downloads/world-cup-team-finder.xlsx' | relative_url }}) and choose a team and tournament in cell B4. Start with **2022 / Argentina**. Against Saudi Arabia, the 90-minute score reads 1–2. Against France, read across the final row to see 2–2 after regulation, 3–3 after extra time and 4–2 on penalties. Switch to **2022 / France** to see the same shoot-out from the other side.

[Look up a team in your browser][team-lookup]. The query opens with Argentina selected. Change the edition and team to follow another run.

## How often did 90 minutes leave a knockout match level?

Across the five men’s World Cups from 2010 through 2026, 31 of 96 knockout matches were level after regulation. Open the table to see how many ended in extra time and how many went to penalties.

[Explore the knockout results](https://parlay-api.com/tools/world-cup-scorelines?utm_source=github&utm_medium=field_guide&utm_campaign=world-cup-results)

## More matches went past 90 minutes. Was the share bigger?

In 2014, eight of 16 knockout matches went beyond 90 minutes. In 2026, nine of 32 did. Put the tournament bars side by side before writing a headline about the larger count.

![The share of knockout matches going beyond 90 minutes fell from 8 of 16 in 2014 to 9 of 32 in 2026.]({{ "/images/knockout-shares.png" | relative_url }})

[Switch between match counts and percentages in Vega Editor](https://vega.github.io/editor/#/gist/4bf48d0b0a2da5652c956cf2249ad7e1/world-cup-knockouts.vl.json/view). Select **Matches** to see each tournament’s denominator. Select **Share** to compare the fraction that went past 90 minutes. **Edit Visualization** opens the five data rows and chart settings.

[Download the knockout chart](https://raw.githubusercontent.com/JacobiusMakes/parlayapi-notebooks/main/press/world-cup-knockout-results.png) · [Download the editable SVG](https://jacobiusmakes.github.io/parlayapi-notebooks/downloads/world-cup-knockout-results.svg) · [Download the five chart rows (CSV)](https://jacobiusmakes.github.io/parlayapi-notebooks/downloads/world-cup-knockout-results.csv)

[Download the captioned newsroom PNG in English]({{ '/media-kit/graphics/world-cup-knockout-results.png' | relative_url }}). [Descargar el PNG con el pie de gráfico y los créditos en español]({{ '/media-kit/graphics/eliminatorias-del-mundial.png' | relative_url }}).

## ¿Cuántas eliminatorias llegaron a los penaltis?

En los cinco Mundiales masculinos de 2010 a 2026, 19 partidos de eliminación directa llegaron a la tanda de penaltis. El gráfico en español desglosa los resultados por torneo e incluye los partidos por el tercer puesto.

[Descargar el gráfico en español](https://raw.githubusercontent.com/JacobiusMakes/parlayapi-notebooks/main/press/eliminatorias-del-mundial.png) · [Descargar el gráfico editable (SVG)](https://jacobiusmakes.github.io/parlayapi-notebooks/downloads/eliminatorias-del-mundial.svg) · [Descargar los datos del gráfico (CSV)](https://jacobiusmakes.github.io/parlayapi-notebooks/downloads/eliminatorias-del-mundial.csv)

## Can you trace a final back to its source row?

Open the five finals, pick one and find its tournament and row number. The source manifest takes you back to the tournament file that supplied the result.

[Trace a World Cup final](https://github.com/JacobiusMakes/parlayapi-notebooks/tree/main/labs/world-cup-scorelines)

## The final score is in. Can you fill the halftime field?

At the exercise’s first deadline, you have a regulation score and a halftime score from another game. Fill the report, advance to the next deadline and see which source finally answers the editor’s question.

[Work the three deadlines](https://github.com/JacobiusMakes/parlayapi-notebooks/tree/main/labs/world-cup-scorelines#try-the-report-desk)

Adding odds to a private research project? [Create a ParlayAPI account](https://parlay-api.com/signup?utm_source=github&utm_medium=field_guide&utm_campaign=world-cup-results).

[All six field guides](https://jacobiusmakes.github.io/parlayapi-notebooks/)

[Compare regulation scorelines in DuckDB or download all 360 matches as Parquet]({{ '/world-cup-scorelines-duckdb/' | relative_url }}).

[team-lookup]: https://lite.datasette.io/?url=https://raw.githubusercontent.com/JacobiusMakes/parlayapi-notebooks/fe652a5fa1f8f2f58fada6678f8dc55e55c3fcca/labs/world-cup-scorelines/worldcup.db#/worldcup?sql=WITH+picked+AS+%28%0A++SELECT+%2A%2C+team1+%3D+trim%28%3Ateam%29+AS+first_side%0A++FROM+matches%0A++WHERE+CAST%28tournament+AS+TEXT%29+%3D+trim%28%3Aedition%29%0A++++AND+trim%28%3Ateam%29+IN+%28team1%2C+team2%29%0A%29%0ASELECT+match_date%2C%0A+++++++coalesce%28group_name%2C+stage%29+AS+round%2C%0A+++++++CASE+WHEN+first_side+THEN+team2+ELSE+team1+END+AS+opponent%2C%0A+++++++CASE+WHEN+first_side+THEN+regulation1+%7C%7C+%27-%27+%7C%7C+regulation2%0A++++++++++++ELSE+regulation2+%7C%7C+%27-%27+%7C%7C+regulation1+END+AS+regulation%2C%0A+++++++CASE+WHEN+first_side+THEN+extra_time1+%7C%7C+%27-%27+%7C%7C+extra_time2%0A++++++++++++ELSE+extra_time2+%7C%7C+%27-%27+%7C%7C+extra_time1+END+AS+after_extra_time%2C%0A+++++++CASE+WHEN+first_side+THEN+shootout1+%7C%7C+%27-%27+%7C%7C+shootout2%0A++++++++++++ELSE+shootout2+%7C%7C+%27-%27+%7C%7C+shootout1+END+AS+penalties%2C%0A+++++++CASE+WHEN+winner+IS+NULL+THEN+%27Draw%27%0A++++++++++++WHEN+winner+%3D+trim%28%3Ateam%29+THEN+%27Won%27+ELSE+%27Lost%27+END+AS+result%2C%0A+++++++source_row%0AFROM+picked%0AORDER+BY+match_date%2C+source_row&edition=2022&team=Argentina
