---
layout: default
title: "The hockey line was −105 both times. What did the tracker miss?"
description: "Replay five hockey moneyline checks in Python, then see how a 21st night changes the monthly plan. English and French examples for NHL trackers."
permalink: /nhl-line-movement/
field_note_updated: "2027-01-02T04:20:57Z"
---

# The hockey line was −105 both times. What did the tracker miss?

[Français](#fr) · [Run the five checks in Google Colab](https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/03-line-movement.ipynb)

Your phone checked the Foxes twice, 48 seconds apart. Both times North showed −105. A faster tracker made three more checks in between. Here’s the entire fictional moneyline record for that team and book.

![Five checks of the same hockey moneyline. The break-even rate falls from 51.22% to 48.78%. There is no third quote. It rises from 50% to 51.22% on the last two checks.](../hockey-assets/foxes-checks.svg)

On a winning $100 bet, the profit at −105 is $95.24. At +105 it’s $105. Subtract the two American prices directly and your alert reports a jump of 210. Compare the payouts and the difference is **$9.76**.

For an alert that works across even money, convert each price to the win rate needed to break even. That’s 105/205 at −105 and 100/205 at +105. The first move is **−2.44 percentage points**. Both figures include the sportsbook’s margin.

The third check came back without a quote. Did the book suspend the market? We don’t know. Both pairs of consecutive observed prices changed, even though the net move over all five checks was zero.

## Try it with an NHL game

In Colab, choose **Run all** to reproduce the example offline. For a public sample, change `SPORT` to `"icehockey_nhl"`, set `MODE = "demo"` and `RUN_POLLING = True`, then rerun. The notebook waits 12 seconds after each response. If you only see one price, you need another observation of that selection to measure a move.

[Compare both sides of a hockey market](https://parlay-api.com/tools/nhl-odds-canada?utm_source=field_notes&utm_medium=hockey&utm_campaign=nhl_gap_en&utm_content=paired_prices)

## What would a month of checks cost?

For four hours on each of 20 nights, you have 288,000 seconds to cover. A scheduled US moneyline request for the NHL board uses one credit. Divide by your interval in seconds. These monthly signup choices assume no other usage or retries.

- [Every 5 minutes · 960 credits · Free](https://parlay-api.com/signup?utm_source=field_notes&utm_medium=hockey&utm_campaign=nhl_gap_en&utm_content=free_300s)
- [Every minute · 4,800 credits · Starter](https://parlay-api.com/signup?tier=starter&utm_source=field_notes&utm_medium=hockey&utm_campaign=nhl_gap_en&utm_content=starter_60s)
- [Every 12 seconds · 24,000 credits · Pro](https://parlay-api.com/signup?tier=pro&utm_source=field_notes&utm_medium=hockey&utm_campaign=nhl_gap_en&utm_content=pro_12s)

### One more night of hockey

Open the [five-minute schedule](https://parlay-api.com/cost?sports=1&markets=1&regions=1&live=0&every=300&hours=4&days=20&utm_source=field_notes&utm_medium=lesson&utm_campaign=nhl_nights_en&utm_content=baseline) and change **Days a month** from 20 to 21. Four extra hours add 48 requests. You go from 960 to **1,008 credits**, eight over the Free allowance. If you need that whole night, Starter covers it. If you only follow the first three hours on night 21, that adds 36 checks and brings the total to 996.

[Compare the one-minute schedule](https://parlay-api.com/cost?sports=1&markets=1&regions=1&live=0&every=60&hours=4&days=20&utm_source=field_notes&utm_medium=lesson&utm_campaign=nhl_nights_en&utm_content=every_minute) or [review your existing plan](https://parlay-api.com/upgrade). For a fixed 12-second schedule, divide 288,000 seconds by 12 to get 24,000 checks. The calculator skips that interval. Check the timestamps a book actually supplies. Faster polling can return the same quote.

<h2 id="fr" lang="fr-CA">La cote est revenue à −105. Qu’est-ce qui a changé entre les deux relevés?</h2>

Dans cet exemple fictif, la cote des Foxes chez North passe de −105 à +105. Au troisième relevé, la cote manque. Elle réapparaît à +100 et finit à −105. Si vous regardez seulement le début et la fin, vous manquez les deux variations observables.

Pour une mise gagnante de 100 $, le profit passe de 95,24 $ à 105 $. La probabilité nécessaire pour rentrer dans vos frais tombe de 51,22 % à 48,78 %, soit **2,44 points de pourcentage** de moins. Impossible de savoir ce qui s’est passé pendant le trou dans les données.

[Relancez l’exemple dans Colab](https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/03-line-movement.ipynb) ou [comparez les deux cotes d’un match de la LNH](https://parlay-api.com/tools/cotes-lnh?utm_source=field_notes&utm_medium=hockey&utm_campaign=lnh_gap_fr&utm_content=paired_prices). Pour essayer l’aperçu public, réglez `SPORT = "icehockey_nhl"`, `MODE = "demo"` et `RUN_POLLING = True`.

Pour suivre le marché gagnant de la LNH dans une seule région américaine pendant 4 heures par soir, 20 soirs par mois, comptez un crédit par requête. Sans autres appels ni nouvelles tentatives, voici les forfaits mensuels qui conviennent.

- [Toutes les 5 minutes · 960 crédits · Free](https://parlay-api.com/signup?utm_source=field_notes&utm_medium=hockey&utm_campaign=lnh_gap_fr&utm_content=free_300s)
- [Chaque minute · 4 800 crédits · Starter](https://parlay-api.com/signup?tier=starter&utm_source=field_notes&utm_medium=hockey&utm_campaign=lnh_gap_fr&utm_content=starter_60s)
- [Toutes les 12 secondes · 24 000 crédits · Pro](https://parlay-api.com/signup?tier=pro&utm_source=field_notes&utm_medium=hockey&utm_campaign=lnh_gap_fr&utm_content=pro_12s)

### Une soirée de hockey de plus

Ouvrez le [calcul pour un relevé toutes les cinq minutes](https://parlay-api.com/cost?sports=1&markets=1&regions=1&live=0&every=300&hours=4&days=20&utm_source=field_notes&utm_medium=lesson&utm_campaign=lnh_soirs_fr&utm_content=baseline). Dans **Days a month** (jours par mois), remplacez 20 par 21. Quatre heures de plus ajoutent 48 requêtes. Vous passez de 960 à **1 008 crédits**, soit huit de plus que le forfait gratuit. Le forfait Starter couvre la soirée au complet. Si vous suivez seulement les trois premières heures de cette dernière soirée, vous ajoutez 36 requêtes, pour un total de 996.

[Comparez avec un relevé par minute](https://parlay-api.com/cost?sports=1&markets=1&regions=1&live=0&every=60&hours=4&days=20&utm_source=field_notes&utm_medium=lesson&utm_campaign=lnh_soirs_fr&utm_content=every_minute). Pour un intervalle fixe de 12 secondes, divisez 288 000 secondes par 12 pour obtenir 24 000 relevés. Le calculateur ne propose pas cet intervalle. Une requête de plus peut renvoyer la même cote.

[Vous avez déjà un compte? Vérifiez votre forfait.](https://parlay-api.com/upgrade)
