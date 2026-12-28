---
layout: default
title: "Which hockey puck lines have prices on both sides?"
permalink: /nhl-puck-line-pairs/
description: "Match opposite goal handicaps within one book and snapshot. Try an eleven-row hockey worksheet and check your own saved CSV with Python."
field_note_updated: "2026-12-10T15:48:00Z"
---

# Which hockey puck lines have prices on both sides?

The Owls host the Foxes. Your screen shows **Owls −2.5 at +260**. A few rows down is **Foxes +2.5 at −310**. Can you put those prices on the same sportsbook card?

| Snapshot | Book | Period | Team | Goal handicap | American price |
|---|---|---|---|---:|---:|
| 1 | North | Full game | Owls | −1.5 | +145 |
| 1 | North | Full game | Foxes | +1.5 | −165 |
| 1 | North | Full game | Owls | −2.5 | +260 |
| 1 | South | Full game | Foxes | +2.5 | −310 |

<details><summary>Check the card</summary><p>The +260 came from North. The −310 came from South. North’s two-sided card is the <strong>1.5-goal line</strong>, with +145 for the Owls and −165 for the Foxes. Its 2.5-goal line has only the Owls’ price in this snapshot.</p></details>

The clubs, books and quotes are fictional. The goal handicap tells you how the score is adjusted. The price is a separate number. For Owls −1.5, the Owls need to win by at least two goals to cover.

For a two-sided moneyline example, [change Colorado’s odds](https://parlay-api.com/tools/nhl-odds-canada?utm_source=field_notes&utm_medium=lesson&utm_campaign=field_pair_nhl_en_ca) and see why Anaheim’s adjusted probability moves. [Version française](https://parlay-api.com/tools/cotes-lnh?utm_source=field_notes&utm_medium=lesson&utm_campaign=field_pair_lnh_fr_ca).

## Check a saved board

[Download the checker and sample CSV together]({{ '/hockey-assets/puck-line-check.zip' | relative_url }}). Extract the two files into one folder, open a terminal there and run this with Python 3.8 or later. It uses the standard library and reads the file locally.

```sh
python3 check_puck_lines.py alternate-lines.csv
```

The eleven rows produce seven groups. One has both prices, four lack a side, one has both sides but a blank price, and one has conflicting prices. As an experiment, change South to North on the **−310** row and rerun. North’s full-game −2.5 line in snapshot 1 now has both sides. The period-one quote and the later snapshot still belong to their original groups.

## Use your own CSV

Start with the [sample CSV]({{ '/hockey-assets/alternate-lines.csv' | relative_url }}) or [download just the Python script]({{ '/hockey-assets/check_puck_lines.py' | relative_url }}). The columns are:

```text
snapshot,event,book,period,market,side,point,american_price
```

Give each capture a distinct snapshot ID. Use a stable event ID, even when the same teams meet twice. Map selections to `home` or `away` using that fixture’s team identities. Keep the offered sign on each goal handicap. For example, home −1.5 pairs with away +1.5. Enter signed American prices or leave a missing price blank.

Use one source, region and settlement rule per scope. If your export mixes regulation and overtime-inclusive offers, separate them in `market`. Preserve separate book or market IDs for distinct feeds or offers. The checker expects one two-way handicap market per identity, whole or half goals, and a snapshot of offers. For an update stream, reconstruct the active board first and apply withdrawals. Identical duplicate rows count once. Different prices on the same side produce `conflict`; the checker has no revision order for choosing between them.

A pair describes the values in your capture. For a project that needs a particular hockey market, [check the request format](https://parlay-api.com/docs) and [create a ParlayAPI account for a keyed evaluation](https://parlay-api.com/signup?utm_source=github&utm_medium=field_guide&utm_campaign=hockey_line_pairs). Confirm the specific book, event, market, region and terms for your use case.
