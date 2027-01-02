---
layout: default
title: Can your application use this player prop?
permalink: /player-props-checklist/
description: Two sportsbooks agree on 25 points but disagree on 35. Replay alternate player lines in SQLite, check what arrived before the close and budget for three NBA games in Colab.
field_note_updated: "2027-01-02T11:41:35Z"
---

# Can your application use this player prop?

[Download the six-page buyer checklist (PDF)]({{ "/downloads/player-props-buyer-checklist.pdf" | relative_url }}). Use it with the analyst, engineer and editor who will sign off on the same report.

[Play the last two free throws]({{ "/last-two-shots/" | relative_url }}). A guard finishes with 26 points. See why two Overs win while the highest price loses.

[Compare three NBA games in Python](#nba-game-budget). See how an extra night changes the monthly budget. Français · Español · Português.

<section id="alternate-lines" style="overflow-wrap:anywhere">
<h2>Both books say 50% for 25 points. What about 35?</h2>
<p>Imagine a guard with a points line of 24.5 at two sportsbooks. Both offer −110 on each side. If you only save the main line, these markets look identical. At 34.5, one book offers +450 on the Over and the other offers +650.</p>
<figure style="margin:1em 0;padding:1em;background:#0b2236;color:#fff;border-radius:12px;font-variant-numeric:tabular-nums">
<figcaption style="color:#fff"><strong style="color:#fff">Fictional NBA example · 18:05 UTC</strong><br/>Full game including overtime. Each bar spans 100%.</figcaption>
<div style="margin-top:1em">Book A · Over +450 / Under −650</div>
<div aria-hidden="true" style="height:20px;background:linear-gradient(to right,#86a4bf 50%,#50dfc3 50% 82.66%,#ffd36c 82.66%)"></div>
<div>Under 25 · 50%<br/><span style="color:#50dfc3">25–34 · 32.66%</span><br/><strong style="color:#ffd36c">35+ · 17.34%</strong></div>
<div style="margin-top:1em">Book B · Over +650 / Under −1000</div>
<div aria-hidden="true" style="height:20px;background:linear-gradient(to right,#86a4bf 50%,#50dfc3 50% 87.21%,#ffd36c 87.21%)"></div>
<div>Under 25 · 50%<br/><span style="color:#50dfc3">25–34 · 37.21%</span><br/><strong style="color:#ffd36c">35+ · 12.79%</strong></div>
</figure>
<p>That’s a <strong>4.55 percentage point gap</strong> on 35+. For each book and line, divide the Over’s implied probability by the sum of both sides’ implied probabilities to estimate the chance after removing the margin. These are estimates from prices. Subtract the 35+ estimate from 25+ to get the 25–34 band. Want exactly 25? You need 26+ too.</p>
<p><a href="{{ '/downloads/alternate-points.sql' | relative_url }}" download="alternate-points.sql">Download the two snapshots and closing prices (SQLite script)</a>. Run it offline in the download folder. The example uses fictional data and requires no account.</p>
<pre style="white-space:pre-wrap;overflow-wrap:anywhere"><code>sqlite3 -header -column :memory: &lt; alternate-points.sql</code></pre>
<p><strong>Why the blanks?</strong> At 18:00, Book B’s 34.5 line was four seconds old but reached us two seconds after the decision. The replay leaves it out. At the close, B only has 35.5 for the higher line. A player scoring 35 would win one Over and lose the other, so we leave B’s 34.5 closing comparison blank too.</p>
<p>Book A closes at +350 / −500 on 34.5. Its margin-adjusted estimate is 21.05%. The original +450 needed 18.18% to break even. Here we measure closing line value as that difference, <strong>+2.87 percentage points</strong>. The change between the two margin-adjusted estimates was 3.71 points. Neither figure measures realized profit.</p>
<details>
<summary>How would I collect this for my own games?</summary>
<p>Start recording ahead of time. Use the <a href="https://parlay-api.com/player-props-api">NBA props guide</a> and keep your key private. Save both sides at each available threshold with the event, player, book, period, market, rules, source observation time and your UTC receipt time. Look for separately named alternate markets too. Check for missing pages, stale data and unresolved identities before using a row.</p>
<p>Compare with a <a href="https://github.com/JacobiusMakes/parlay-api-python/tree/main/examples/historical-export#did-all-the-player-prop-rows-arrive">closing export</a> only when you can confirm the same selection and a pregame observation. A closing record alone cannot reconstruct the earlier ladder. Some books may never quote both sides. The example assumes resolved local identifiers and one observation per book and threshold in each pull.</p>
</details>
<p><strong>Budget for ten games a month.</strong> Track one game at a time for four hours each. Assuming one three-credit props page per check, every ten minutes takes 720 credits (<a href="https://parlay-api.com/signup?utm_source=field_guide&amp;utm_medium=checklist&amp;utm_campaign=nba_ladder_10m">Free, 1,000 monthly</a>). Every five minutes takes 1,440 (<a href="https://parlay-api.com/signup?tier=starter&amp;utm_source=field_guide&amp;utm_medium=checklist&amp;utm_campaign=nba_ladder_5m">Starter, $5 monthly for 20,000</a>). This covers forward collection only. Allow extra for pagination, retries and archive requests. Check <a href="https://parlay-api.com/pricing">plan access</a> and actual availability for your game first.</p>
</section>

<section id="nba-game-budget" style="overflow-wrap:anywhere">
<h2>When do three games cost as much as four pages?</h2>
<p><a href="https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/06-player-line-gaps.ipynb">Run the player comparison in Google Colab</a>. Choose <strong>Run all</strong> for fictional NBA lines without a key. The example groups identical player names. Verify the player and game before acting on any gap.</p>
<p>For your own data, the notebook lists upcoming events for free and checks up to three distinct games. Each game requests points and rebounds in two US regions. At full cost, that’s 3 games × 2 markets × 2 regions = <strong>12 credits</strong>. The separate sport-wide <code>/props</code> request costs 3 credits per page. Four pages also cost 12, but the two requests can return different selections.</p>
<p>Try four runs a night. With both markets and three fully billed games every time, 20 nights use <a href="https://parlay-api.com/signup?utm_source=field_guide&amp;utm_medium=checklist&amp;utm_campaign=nba_event_guide&amp;utm_content=twenty_free">960 of 1,000 Free credits</a>. Night 21 takes the total to 1,008. <a href="https://parlay-api.com/signup?tier=starter&amp;billing_interval=month&amp;utm_source=field_guide&amp;utm_medium=checklist&amp;utm_campaign=nba_event_guide&amp;utm_content=twenty_one_starter">Choose Starter for both markets</a> (US$5 per month, 20,000 credits). These examples assume a full monthly allowance, no retries and no other usage. Check the debit shown for each game.</p>
<details lang="fr-CA">
<summary>Canada · Un seul match de la NBA par soir</summary>
<p>Dans <a href="https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/06-player-line-gaps.ipynb">le carnet Python</a>, réglez <code>MAX_GAMES = 1</code> en mode compte. Vous suivrez le prochain match au moment de la requête. Vérifiez son identifiant, car la sélection peut changer. Pour les points et les rebonds dans les deux régions américaines, prévoyez 4 crédits par relevé. Quatre relevés par soir pendant 21 soirs donnent 336 crédits. Avec trois matchs par relevé, prévoyez 1 008 crédits. <a href="https://parlay-api.com/signup?tier=starter&amp;billing_interval=month&amp;utm_source=field_guide&amp;utm_medium=checklist&amp;utm_campaign=nba_event_ca_fr&amp;utm_content=three_games">Choisir Starter pour trois matchs</a> (5 $ US par mois).</p>
</details>
<details lang="es">
<summary>España · Comparar puntos y rebotes de la NBA</summary>
<p>En el <a href="https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/06-player-line-gaps.ipynb">cuaderno de Python</a>, usa <code>MARKETS = "player_points"</code> en modo cuenta para consultar solo los puntos. Con tres partidos, dos regiones de EE. UU. y cuatro consultas por partido cada noche, calcula 504 créditos para 21 noches. Si añades los rebotes, la cifra sube a 1.008 créditos. <a href="https://parlay-api.com/signup?tier=starter&amp;billing_interval=month&amp;utm_source=field_guide&amp;utm_medium=checklist&amp;utm_campaign=nba_event_es&amp;utm_content=two_markets">Elegir Starter para ambos mercados</a> (5 USD al mes).</p>
</details>
<details lang="pt-BR">
<summary>Brasil · Acompanhar a NBA por 20 ou 21 noites</summary>
<p>No <a href="https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/06-player-line-gaps.ipynb">notebook em Python</a>, cada rodada completa consulta pontos e rebotes em três jogos e duas regiões dos EUA. Reserve 12 créditos por rodada. Com quatro rodadas por noite, você usa 960 créditos em 20 noites e 1.008 em 21 noites. Confira o consumo informado por jogo. <a href="https://parlay-api.com/signup?tier=starter&amp;billing_interval=month&amp;utm_source=field_guide&amp;utm_medium=checklist&amp;utm_campaign=nba_event_br&amp;utm_content=extra_night">Escolher o Starter para 21 noites</a> (US$ 5 por mês).</p>
</details>
</section>

## Which price belongs to Friday?

Jules Reed plays on Friday and again on Sunday. In these fictional games the same sportsbook offers Over 19.5 points both nights. You have a two-sided reference for Friday. Which price can you compare with it?

| Game | Book | Price for Jules Reed, full game |
|---|---|---|
| Friday | Reference | Over 19.5 at −110 and Under 19.5 at −110 |
| Friday | Second book | Over 19.5 at +120 |
| Sunday | Second book | Over 19.5 at +150 |

<details>
<summary>Reveal the comparison</summary>
<p>Use Friday’s +120. Equal reference prices give the Over a 50% estimated probability after removing the margin. The +120 quote implies 100 ÷ 220, or 45.45%. The difference is <strong>4.55 percentage points</strong>.</p>
<p>Sunday’s +150 implies 40%. Pairing it with Friday’s reference would produce a 10-point difference across two games. Sunday needs its own reference. Neither calculation establishes a realized return.</p>
</details>

[Open the runnable Python example](https://github.com/JacobiusMakes/parlay-api-python/blob/main/examples/ev_scanner.py). From a checkout of the Python SDK with the package installed, run the fictional case locally.

```sh
python examples/ev_scanner.py --example
```

The output names the event, period, side and reference book. The exercise assumes Jules Reed’s identity is known. When two feeds abbreviate a name, [check the roster match below](#resolve-the-player-before-selecting-a-price) before comparing prices.

## Review a score correction

Harbor guard Mara Vale scored 22 points in regulation and four in overtime. The next morning the scorer changed a third-quarter three to a two. An Over 25.5 report including overtime goes from a win to a loss under the rules of this fictional example. A regulation-only report stays below 25.5 on both records.

[Run the basketball scoring lab in your browser](https://molab.marimo.io/github/JacobiusMakes/parlayapi-notebooks/blob/main/labs/basketball-score-review/score_review.py/wasm). Switch the scoring record, line, side and period scope. The notebook also shows which three of eight sample lines change grade under each scope. [Read the Python source and run it locally](https://github.com/JacobiusMakes/parlayapi-notebooks/tree/main/labs/basketball-score-review).

The exercise uses invented box scores. If your project also needs real bookmaker lines, [inspect the sample below](#inspect-one-row) and [set up an account for your own evaluation](https://parlay-api.com/signup?utm_source=field_guide&utm_medium=python_notebook&utm_campaign=basketball_score_revision).

Try a real football example in the [2025 NFL extra-point table]({{ '/nfl-kicker-extra-points/' | relative_url }}). Compare a documented 0-for-1 game with a game in which nobody attempted an extra point.

## Inspect one row

[Open the keyless NBA player-points sample](https://parlay-api.com/v1/sandbox/sports/basketball_nba/props?markets=player_points). In the December 1, 2026 check, the synthetic response contained a row for Sandbox Tatum, bookmaker key `fanduel`, market `player_points`, and a line of 37.5. The sandbox demonstrates how to parse the response. To evaluate a real report, verify a matching row on your own account.

## How many rows contain prices on both sides?

A passing book-coverage check describes a group of observations for a sport and source. A threshold can appear in that group even when neither side has a price. To answer a narrower question, count the over and under fields for one book and market in a saved response.

[Inspect a saved player props page in your browser]({{ "/downloads/prop-page-reader.html" | relative_url }}). The fictional basketball example has one two-sided row, one Over-only row and one row with no price at the selected book. Switch bookmakers to see the difference. For your own saved page, choose its request price format. The reader also works as a single offline HTML file.

Download the [local Python checker]({{ "/downloads/prop-page-audit.py" | relative_url }}) and the [fictional three-entry page]({{ "/downloads/prop-page-example.json" | relative_url }}) to the same folder. Run this with Python 3:

```sh
python3 prop-page-audit.py prop-page-example.json --book demo_book --market player_points --odds-format american
```

Of four book rows in the example, three match the filter. One has both side prices, one has only an over, and one has neither. The over-only row has a zero line. The checker counts its supplied price and leaves the under missing.

For your project, substitute a saved HTTP 200 body from the keyed `/v1/sports/{sport_key}/props` route and the exact request format, bookmaker and market. Both flat arrays and grouped `books` arrays work. The script reads one local file and prints counts. Keep the file on your machine. The sandbox's wrapped teaching response has a different shape.

The keyed response identifies the player in `player`. The checker reports recognized DFS or entry-payout records, withdrawals and invalid numeric fields separately. Each count describes rows on that page. Duplicate observations count separately. Check the original response headers for `x-result-has-more` and `x-result-truncated`. Confirm the event, player, period, threshold, timestamp and settlement terms before using a price. A missing under gives no basis for inferring it. To report a mismatch, send a short redacted excerpt through [Support](https://parlay-api.com/support).

## Resolve the player before selecting a price

Suppose a fictional roster has Jordan Lee (roster ID 17) and Jamie Lee (roster ID 34). The editor asks for Jordan's full-game points. Both display names abbreviate to J. Lee.

| Field | Record A | Record B | Required for the report |
|---|---|---|---|
| Fixture | Training game 7 | Training game 7 | Training game 7 |
| Display name | J. Lee | J. Lee | Jordan Lee |
| Verified local roster ID | 34 | Unknown | 17 |
| Market and period | Points, full game | Points, full game | Points, full game |
| Can this row be used? | Different player | Identity unresolved | Match all required fields |

The smallest missing piece for B is the link between that source row and roster ID 17. A search that returns either abbreviated name has not supplied that link. These local roster IDs belong only to this fictional exercise. They make no claim about which identifiers a provider supplies.

[Try the player identity and price exercises]({{ "/report-scope-practice/" | relative_url }}) to test your team on a matched row, a conflicting row and a missing field.

## Join player props across two sources

<video controls playsinline preload="none" width="288" height="512" style="max-width:100%;height:auto" aria-label="How to join player props when two players share a name" poster="{{ "/downloads/player-prop-join-poster.jpg" | relative_url }}">
  <source src="{{ "/downloads/player-prop-join.mp4" | relative_url }}" type="video/mp4">
  <track kind="captions" srclang="en" label="English" src="{{ "/downloads/player-prop-join.vtt" | relative_url }}" default>
  <track kind="captions" srclang="es" label="Español" src="{{ "/downloads/player-prop-join.es.vtt" | relative_url }}">
</video>

[Work through the same identity problem visually in Orange]({{ '/orange-joins/' | relative_url }}). Two players share a name across two fictional scrimmages.

[Download the 41-second SQL walkthrough]({{ '/downloads/player-prop-join.mp4' | relative_url }}) or [download the English captions]({{ "/downloads/player-prop-join.vtt" | relative_url }}).

[Download the SQLite exercise]({{ "/downloads/player-prop-join.sql" | relative_url }}). The file includes two fictional feeds, their local roster mappings and one snapshot of training game 7. With the SQLite command-line tool installed, run it from the download directory.

```sh
sqlite3 -header -column :memory: < player-prop-join.sql
```

Jordan's code is `007` at source A and `7` at source B. At B, `007` belongs to Jamie. Keep each code as text and join it with its source before matching the sport, event, market, period, settlement rule, line and side. For Jordan's full-game points including overtime at 22.5, the first result keeps all four expected cells.

| Source | Side | Matching rows | Status | American price |
|---|---|---:|---|---:|
| A | over | 1 | priced | -110 |
| A | under | 1 | priced | -105 |
| B | over | 1 | priced | +105 |
| B | under | 0 | missing_side | — |

The second result contains one comparable pair, the over at -110 and +105. Source B has several under prices labeled J. Lee. Each belongs to a different player or contract, or has an unresolved identity. To try the duplicate case, copy B’s matching over row in the insert statement. That cell becomes `ambiguous` and the comparison returns zero pairs. Set the price on its single original row to `NULL` to see `missing_price`.

<section id="price-import">
<h3>What if the import replaces a blank with zero?</h3>
<p>Change B’s <code>+105</code> to <code>0</code> and run the file in a fresh database. You still have the right player and all four cells, but no comparable pair. Look for <code>invalid_price</code>. This exercise accepts American prices stored by SQLite as integers at or below −100 or at or above +100. A missing price stays <code>missing_price</code>.</p>
<p>Check the saved file before paying to fetch it again. The database runs offline. When you switch to NBA props by sport, <a href="https://parlay-api.com/player-props-api?utm_source=field_guide&amp;utm_medium=sql&amp;utm_campaign=prop_import_en&amp;utm_content=budget#props-budget">try 10 checks a day for 30 days</a> at 3 credits per page. One page each time uses 900 credits and fits <a href="https://parlay-api.com/signup?utm_source=field_guide&amp;utm_medium=sql&amp;utm_campaign=prop_import_en&amp;utm_content=free">Free for personal evaluation</a>. Four pages each time use 3,600 credits and fit <a href="https://parlay-api.com/signup?utm_source=field_guide&amp;utm_medium=sql&amp;utm_campaign=prop_import_en&amp;utm_content=starter&amp;tier=starter&amp;billing_interval=month">Starter at US$5 a month</a>. Count empty pages, other calls and billable retries too.</p>
</section>

The [NBA props sandbox](https://parlay-api.com/v1/sandbox/sports/basketball_nba/props?markets=player_points) demonstrates fields such as `player`, `bookmaker`, `market_key`, `line`, `over_price` and `under_price`. Each row also carries an `event_id` and a `period`, but no verified roster ID. A real join needs a verified fixture and roster mapping, compatible settlement terms, and observations aligned to the reporting time. [Inspect the filtered NBA props request](https://parlay-api.com/player-props-api?utm_source=github_pages&utm_medium=field_guide&utm_campaign=player_props_evaluation&utm_content=checklist_request#quickstart). For a points-only check, keep just `player_points` in `markets`. Review the request cost before using your key.

## Check the request and its cost

Use a server-side environment variable for your account key. An empty HTTP 200 returned no matching observation. For a 401, check the credential. For a 429, respect the supplied wait and your deadline. If the example says to wait 12 seconds but the report expires in five, end that run.

The sport-wide `/props` request costs 3 credits per page. The default limit is 5,000 rows and the maximum page limit is 10,000. Four pages per refresh cost 12 credits in this example. Two such refreshes cost 24 before retries. Use the [workload calculator](https://parlay-api.com/tools/api-workload?utm_source=field_guide&utm_medium=checklist&utm_campaign=props_buyer_checklist) with your own schedule, and check the [API reference](https://parlay-api.com/docs?utm_source=field_guide&utm_medium=checklist&utm_campaign=props_buyer_checklist) for the current rules.

## Check time and permission

A quote stamped 14:00:03 and received at 14:00:06 was unavailable at the analyst's 14:00:04 decision. [Run the six-message replay](https://jacobiusmakes.github.io/parlayapi-notebooks/point-in-time-replay/) to see where the answer changes. For actual prop rows, use `last_observed` when a provider observation time is available. The row age can fall back to time since the last write. Keep the receipt time recorded by your own collector.

Write down the intended audience, display or redistribution use, and the permission your project relies on. Check the [applicable terms](https://parlay-api.com/terms?utm_source=field_guide&utm_medium=checklist&utm_campaign=props_buyer_checklist) and plan for that use. Retain the report that the intended recipient actually accepted, including missing prices and unresolved fields.

When you have a specific player, event, book and market to check, [set up your own account](https://parlay-api.com/signup?utm_source=field_guide&utm_medium=checklist&utm_campaign=props_buyer_checklist).
