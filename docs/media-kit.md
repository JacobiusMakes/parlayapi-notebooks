---
layout: default
permalink: /media-kit/
title: ParlayAPI media kit
description: A short founder bio, product facts, downloadable screenshots, captions and interview contact for editors covering sports data and developer tools.
---

# ParlayAPI media kit

**Updated December 31, 2026.** For an interview, a product question or an image in a different format, email [outreach@parlay-api.com](mailto:outreach@parlay-api.com).

[Download the media kit (ZIP)](parlayapi-media-kit.zip). It contains two screenshots, the channel’s square logo, suggested image captions, a plain-text fact sheet and a sample licensing inquiry.

## Download captioned sports graphics

[Download the newsroom PNGs and their credit sheet]({{ '/media-kit/graphics/sports-graphics.zip' | relative_url }}) or [subscribe to Field Notes]({{ '/field-notes.atom.xml' | relative_url }}) for chart attachments. Each PNG carries its caption, creator, source credit and story URL in its XMP metadata. The ZIP also includes those fields as a CSV for editors working in a spreadsheet.

{% for graphic in site.data.press_graphics %}
- [{{ graphic.title }} ({{ graphic.lang }}, PNG)]({{ graphic.name | prepend: '/media-kit/graphics/' | relative_url }}). {{ graphic.caption }} {{ graphic.credit }}{% if graphic.license_url %} [{{ graphic.license }}]({{ graphic.license_url }}).{% endif %}
{% endfor %}

## Super Bowl graphics desk

[Download the season-by-season graphic]({{ '/downloads/super-bowl-spreads.png' | relative_url }}) or [check the four games behind the headline]({{ '/super-bowl-spreads/' | relative_url }}). Across 27 championships, 14 favorites won outright and nine covered the listed spread. Each colored tile includes a text label. Credit nflverse for the schedule data and ParlayAPI for the graphic under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Brazil 2027 group draw

Brazil face New Zealand in the opener. The December 11 final draw assigned 29 teams and three play-off places. Download the completed result sheet, group graphic and 32-slot CSV in [English]({{ '/womens-world-cup-group-e/' | relative_url }}#draw-results) or [português]({{ '/womens-world-cup-group-e/pt-br/' | relative_url }}#draw-results).

### Embed the drawn groups

The results view includes all eight groups and both download formats for the data and printable sheet. [Preview the English results]({{ '/womens-world-cup-group-e/' | relative_url }}?embed=groups) or [abra a versão em português]({{ '/womens-world-cup-group-e/pt-br/' | relative_url }}?embed=groups). For Portuguese, use the second preview’s URL as the frame source and localize the title.

```html
<iframe src="https://jacobiusmakes.github.io/parlayapi-notebooks/womens-world-cup-group-e/?embed=groups"
  title="Brazil 2027 Women’s World Cup groups" width="640" height="780"
  style="width:100%;border:0" loading="lazy" sandbox="allow-scripts allow-downloads"></iframe>
<a href="https://jacobiusmakes.github.io/parlayapi-notebooks/womens-world-cup-group-e/#draw-results">Read or download all eight groups</a>
```

For a classroom replay, the original worksheets remain available in [English (US Letter)]({{ '/womens-world-cup-group-e/brazil-2027-group-draw-sheet.pdf' | relative_url }}) and [português (A4)]({{ '/womens-world-cup-group-e/pt-br/brasil-2027-ficha-do-sorteio.pdf' | relative_url }}).

### Embed a reader’s draw sheet

Paste this HTML into a match preview. Each reader fills a separate sheet and can download their entries while the page is open. Use the preview links to choose a language. [English preview]({{ '/womens-world-cup-group-e/' | relative_url }}?embed=draw) · [Prévia em português]({{ '/womens-world-cup-group-e/pt-br/' | relative_url }}?embed=draw)

```html
<iframe src="https://jacobiusmakes.github.io/parlayapi-notebooks/womens-world-cup-group-e/?embed=draw"
  title="2027 Women's World Cup draw sheet" width="640" height="720"
  style="width:100%;border:0" loading="lazy" sandbox="allow-scripts allow-downloads"></iframe>
<a href="https://jacobiusmakes.github.io/parlayapi-notebooks/womens-world-cup-group-e/#draw-recorder">Open the full draw sheet on ParlayAPI Field Notes</a>
```

For a Brazilian Portuguese publication, use the localized frame and link.

```html
<iframe src="https://jacobiusmakes.github.io/parlayapi-notebooks/womens-world-cup-group-e/pt-br/?embed=draw"
  title="Ficha do sorteio do Mundial Feminino 2027" width="640" height="720"
  style="width:100%;border:0" loading="lazy" sandbox="allow-scripts allow-downloads"></iframe>
<a href="https://jacobiusmakes.github.io/parlayapi-notebooks/womens-world-cup-group-e/pt-br/#draw-recorder">Abrir a ficha completa no ParlayAPI Field Notes</a>
```

## Embed the racing results desk

A quote for saddlecloth 7 arrives while two races at the same course list a No. 7. Readers can try four fictional records and see which runner the evidence identifies. The exercise works without JavaScript, a login or an API key.

```html
<iframe src="https://jacobiusmakes.github.io/parlayapi-notebooks/racing-results-desk/"
  title="Match a racing quote to its runner" width="720" height="900"
  style="width:100%;height:clamp(44rem,calc(79rem - 80vw),64rem);border:0" loading="lazy" sandbox=""></iframe>
<a href="https://jacobiusmakes.github.io/parlayapi-notebooks/racing-results-desk/">Open the racing results desk</a>
```

[Try the four racecard records]({{ '/racing-results-desk/' | relative_url }}) · [Download the companion SQL replay](https://jacobiusmakes.github.io/awesome-sports-betting-data/horse-racing-data/).

## Product and founder

ParlayAPI is a sports data API for developers building tools that work with bookmaker odds, player props and historical records. Developers can inspect a public NBA moneyline sample, then evaluate a specific sport, bookmaker and market with their own account. Coverage varies by fixture and source. [Public demo](https://parlay-api.com/try) · [API documentation](https://parlay-api.com/docs)

Jacob Galperin built ParlayAPI. He maintains open-source tools for working with the service, including the Python SDK and examples for comparing provider responses. His public developer profile also documents his work on the Linagora collaboration stack. [Founder profile](https://github.com/JacobiusMakes) · [Python SDK](https://github.com/JacobiusMakes/parlay-api-python)

## Embed a moneyline table

[Preview the branded NBA table on a publisher page]({{ '/publisher-widget/' | relative_url }}). Copy the two HTML elements into an article and check the team, bookmaker, price and attribution in the published layout.

Building a custom scoreboard for readers or alerts for paying subscribers? [See a sample display request and ask for a quote]({{ '/publisher-widget/' | relative_url }}#custom-display). The example separates monthly requests from display rights.

## Product screenshots

### Build one NBA moneyline request

![ParlayAPI request builder with NBA, moneyline, US region and American odds selected. The generated curl command refers to a local key variable.](request-builder.png)

**Suggested caption.** The ParlayAPI request builder generates a curl command for one selected sport, market, region and odds format. This screenshot shows an NBA moneyline request before execution. Captured December 1, 2026. [Full-size PNG](request-builder.png) · [Open the request builder](https://parlay-api.com/migrate-from-the-odds-api#request-builder)

### Estimate a polling schedule

![Planning brief showing 24 refreshes and 24 total requests, zero retries and no unit credit cost entered.](request-budget.png)

**Suggested caption.** One request every five minutes for two hours produces 24 planned requests under the entered schedule. The calculator leaves credit usage unknown until the user supplies a unit cost. Captured December 1, 2026. [Full-size PNG](request-budget.png) · [Open the calculator](https://parlay-api.com/tools/api-workload)

For a square brand image, [download the ParlayAPI mark (PNG)](parlayapi-mark.png). Suggested image credit for these assets is **ParlayAPI**.

## NFL fourth-quarter scores

Buffalo trailed Baltimore 34–19 after three quarters in Week 1 of 2025 and won 41–40. Across the regular season, 37 games went from more than eight points apart after three quarters to within eight at the final whistle. Twelve of the trailing teams won.

[Download the 1200 × 630 score graphic (PNG)]({{ '/nfl-score-assets/baltimore-buffalo-scorecard.png' | relative_url }}) · [Find a game and download all 272 scores]({{ '/nfl-fourth-quarter/' | relative_url }})

Suggested credit is **ParlayAPI, using nflverse play-by-play and schedules**. The CSV includes overtime in the final score.

## Demonstrations and editorial resources

[Download the Python collector rehearsal](collector-rehearsal.zip) or [read the host’s run sheet](https://github.com/JacobiusMakes/parlayapi-notebooks/tree/main/press/collector-rehearsal). The first scene shows when an empty response and a measured zero require different reporting. The second cancels a simulated connection while reading and while waiting to reconnect. Both run offline.

- [Compare two saved moneylines in Python (captioned MP4)]({{ "/downloads/compare-two-saved-moneylines.mp4" | relative_url }}). This two-minute walkthrough uses fictional teams to show how matching fixtures can have different event IDs.
- [Make a first request in Python](https://jacobiusmakes.github.io/parlayapi-notebooks/first-request/). A five-minute lesson, runnable notebook and transcript show how to turn a limited NBA sample into a DataFrame.
- [Read the World Cup results media brief](https://github.com/JacobiusMakes/parlayapi-notebooks/blob/main/press/world-cup-knockout-results.md). It includes the chart and underlying historical match records. A [Spanish edition](https://github.com/JacobiusMakes/parlayapi-notebooks/blob/main/press/eliminatorias-del-mundial.md) is also available.
- [Try the Odds Reality Check](https://github.com/JacobiusMakes/parlayapi-notebooks/blob/main/press/odds-reality-check.md). Twelve fictional cases test whether a conclusion follows from a sports-data record.

For account or integration help, use [ParlayAPI support](https://parlay-api.com/support). Review [the service terms](https://parlay-api.com/legal/terms) for questions about displaying or redistributing API data.
