---
layout: default
title: "Why the Ducks moved when only Colorado’s odds changed"
description: "Four downloadable Python worksheets in English, French, Spanish and Portuguese. Change one hockey or football price and see which probabilities move."
permalink: /odds-practice/
field_note_updated: "2026-12-28T15:12:15Z"
---

# Can a team’s probability move when its price stays the same?

Anaheim sits at **−250**. You refresh the board. Still −250. Your model says the Ducks just gained nearly three quarters of a percentage point. Before you file a bug, check what happened to Colorado.

Open an interactive worksheet on ParlayAPI or [download all four for offline use](../downloads/odds-practice/odds-practice.zip). Each includes a Python example.

These exercises use two saved FanDuel markets from December 28, 2026 at 03:13 UTC. Change one price in a worksheet and see how every outcome moves. Reveal the answer when you’re ready.

## Hockey · Canada

[English · Change Colorado from +190 to +200](https://parlay-api.com/tools/nhl-odds-canada?utm_source=field_notes&utm_medium=lesson&utm_campaign=field_class_nhl_en_ca)

[Français · Modifiez la cote du Colorado, puis vérifiez celle des Ducks](https://parlay-api.com/tools/cotes-lnh?utm_source=field_notes&utm_medium=lesson&utm_campaign=field_class_lnh_fr_ca)

A −250 quote implies 71.43% before adjusting for the bookmaker’s margin. At +190, Colorado contributes 34.48%. The two figures sum to 105.91%. Divide each figure by the sum to get its share. Now change just Colorado’s price. That denominator is the part a model can miss if it saves only one team.

## Football · Premier League

[Español · ¿Cambia la probabilidad del Everton si solo cambia la cuota del empate?](https://parlay-api.com/tools/cuotas-futbol-1x2?utm_source=field_notes&utm_medium=lesson&utm_campaign=field_class_futbol_es)

[Português do Brasil · Mude a odd do empate e confira o efeito no Everton](https://parlay-api.com/tools/odds-futebol-1x2?utm_source=field_notes&utm_medium=lesson&utm_campaign=field_class_futebol_br)

The draw belongs in the same calculation as both teams. Try changing the draw, then compare that result with the 23.95% you would get by dropping it altogether at the starting prices. These are proportional estimates. They can differ from the actual chance of winning.

## Use it in class or in a code review

For the offline version, extract the ZIP and open any of the four HTML files in a browser. The price exercises run offline. The Python examples make one public ParlayAPI request when you run them online. No key is needed. Today’s games and books may differ.

For a second exercise, try the script on a board missing one side. A good importer skips an incomplete market. Check that you can explain why before scheduling repeated requests.

[See what fits in a monthly ParlayAPI plan](https://parlay-api.com/pricing?utm_source=field_notes&utm_medium=workshop&utm_campaign=lab_odds_class&utm_content=plans).
