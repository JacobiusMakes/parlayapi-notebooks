---
layout: default
field_note_updated: "2026-12-02T18:40:42Z"
title: Working with World Cup results
permalink: /world-cup-results/
description: "Compare knockout results using the right denominator, trace a final to its source row, and practice handling missing match data."
image:
  path: /images/knockout-shares.png
  alt: "The share of knockout matches going beyond 90 minutes fell from 8 of 16 in 2014 to 9 of 32 in 2026."
---

# Working with World Cup results

For editors using historical tournament results. The first four activities use the published OpenFootball-based dataset. The report-desk activity uses a separately labelled fictional exercise.

## How often did 90 minutes leave a knockout match level?

Across the five men’s World Cups from 2010 through 2026, 31 of 96 knockout matches were level after regulation. Open the table to see how many ended in extra time and how many went to penalties.

[Explore the knockout results](https://parlay-api.com/tools/world-cup-scorelines?utm_source=github&utm_medium=field_guide&utm_campaign=world-cup-results)

## More matches went past 90 minutes. Was the share bigger?

In 2014, eight of 16 knockout matches went beyond 90 minutes. In 2026, nine of 32 did. Put the tournament bars side by side before writing a headline about the larger count.

![The share of knockout matches going beyond 90 minutes fell from 8 of 16 in 2014 to 9 of 32 in 2026.]({{ "/images/knockout-shares.png" | relative_url }})

[Switch between match counts and percentages in Vega Editor](https://vega.github.io/editor/#/gist/4bf48d0b0a2da5652c956cf2249ad7e1/world-cup-knockouts.vl.json/view). Select **Matches** to see each tournament’s denominator. Select **Share** to compare the fraction that went past 90 minutes. **Edit Visualization** opens the five data rows and chart settings.

[Download the knockout chart](https://raw.githubusercontent.com/JacobiusMakes/parlayapi-notebooks/main/press/world-cup-knockout-results.png) · [Download the editable SVG](https://jacobiusmakes.github.io/parlayapi-notebooks/downloads/world-cup-knockout-results.svg) · [Download the five chart rows (CSV)](https://jacobiusmakes.github.io/parlayapi-notebooks/downloads/world-cup-knockout-results.csv)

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
