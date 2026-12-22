# Two picks apart, four seasons of different probabilities

**ParlayAPI Research · 22 December 2026 · Technical note, version 1 · No peer review**

Dallas lost 24 to 20 in Philadelphia in the opening week of 2025. Our model gave Philadelphia a 67.65% win chance. The archived moneylines implied 77.68% after adjusting for the margin. Both predicted the winner, so a pick sheet gives both full credit. The probability scores tell a more interesting story.

## Question

How often does a simple model using only past results predict the winner, and how well does it assign probabilities compared with the prices recorded for the same games?

We began with the 2025 regular season and then applied the same rules to three earlier seasons as a retrospective check. The market benchmark had lower mean squared probability error in all four seasons. Across 1,084 decisions it picked 732 winners versus 698 for the fitted model. We did not place wagers.

| Evaluation season | Decisions | Model correct | Market correct | Model Brier | Market Brier |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2022 | 269 | 168 | 176 | 0.2320 | 0.2108 |
| 2023 | 272 | 167 | 184 | 0.2358 | 0.2187 |
| 2024 | 272 | 188 | 195 | 0.2152 | 0.2002 |
| 2025 | 271 | 175 | 177 | 0.2256 | 0.2121 |
| All decisions | 1,084 | 698 | 732 | 0.2271 | 0.2105 |

The combined score weights each game equally. These evaluation decisions cover 2022 through 2025. By coincidence the fixed 2021 through 2024 training split also contains 1,084 decisions. They are different sets.

## Why scores tell a different story

For a home win, the squared error of a 67.65% forecast is about 0.105. For 77.68%, it is 0.050. An upset would have penalized the more confident forecast more heavily. A Brier score is the average of these squared errors, with outcomes coded 1 or 0. Accuracy throws away that distinction. Neither score measures the profit available at a particular book.

## Repeating the experiment

We used 1,359 regular-season games from [nflverse schedules](https://github.com/nflverse/nflverse-data/releases/tag/schedules), maintained by Lee Sharpe. The sample starts in 2021 so there is one full season before the first evaluation. For each evaluation year the logistic regression is fitted from scratch on all earlier decided games in the sample. The input is the pre-week home minus away Elo rating divided by 100. The model minimizes mean binary log loss with a slope penalty of 0.005 times the squared slope. The intercept has no penalty. We used 500 full-batch gradient steps of 0.2 from zero. Coefficients stay fixed within each season.

For ratings, the expected home score is 1 divided by (1 plus 10 raised to the power of minus the home rating gap including a 45-point adjustment, divided by 400). Add 20 times the difference between actual and expected score to the home rating and subtract it from the away rating after each week. The [dataset card](README.md) explains carryover and ties. The archive price benchmark uses the inverse decimal price for each side and divides the home value by their sum. At exactly 50% the model picks home.

## Opposite picks and payoff sensitivity

Out of 1,084 decided games, five had a neutral market price. On the other 1,079 games, the methods agreed 879 times and picked opposite teams 200 times. The directional comparison requires strictly opposite sides of 0.5. The full scorecard picks home at exactly 0.5.

We simulated a $10 risk separately on each pick. Net on a loss is −$10. A win at positive American odds A earns A divided by 10 dollars. A win at negative A earns 1,000 divided by its absolute value. The simulation excludes fees and rounds after summing net results.

| Season | Games | Market correct | Model correct | Market net | Model net |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2022 | 50 | 29 | 21 | −$20.46 | +$11.61 |
| 2023 | 52 | 35 | 17 | +$80.81 | −$117.37 |
| 2024 | 59 | 33 | 26 | −$56.33 | +$24.83 |
| 2025 | 39 | 21 | 18 | −$51.32 | +$8.33 |
| All | 200 | 118 | 82 | −$47.31 | −$72.60 |

The largest probability gap came in the final week of 2024, when [Kansas City rested key players](https://www.chiefs.com/news/chiefs-fall-to-broncos-in-regular-season-finale-) against Denver. After seeing that case we reran the summary without the 15 final-week disagreements across all seasons. Across the remaining 185 games, the market lost $62.03 and the model lost $23.50. The direction of the difference changed. No significance claim is made for this post hoc subgroup.

## What could change the result?

The archived odds could reflect lineup information released after a modeler would have had to act. We cannot match the prediction clock to the observed price clock in this archive. The seasons share teams, ratings and training history. The earlier checks were selected after seeing the 2025 result. This is a comparison on a particular sample, without a test of statistical significance or a claim about all AI models.

The next test would lock predictions and quotes at the same pregame cutoff and publish a missing-data rule before the season. Report the share of eligible games with matched prices alongside the scores, including weeks with poor coverage.

## References and disclosure

- [Gneiting and Raftery (2007), Strictly Proper Scoring Rules, Prediction, and Estimation](https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf) motivates evaluating the probabilities themselves.
- [Walsh and Joshi, Machine learning for sports betting](https://arxiv.org/abs/2303.06021) explores accuracy and calibration in basketball. Our NFL test uses a different model and evaluates probability errors. It does not replicate their wagering results.
- [Source subset and credit](https://jacobiusmakes.github.io/parlayapi-notebooks/nfl-favorites/) · [Reproduction code](reproduce.py) · [All four benchmarks](https://jacobiusmakes.github.io/parlayapi-notebooks/nfl-market-benchmark/scores.csv). Derived data under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

ParlayAPI sells sports data. This analysis uses the public schedule archive. No external reviewer or journal has endorsed the analysis.
