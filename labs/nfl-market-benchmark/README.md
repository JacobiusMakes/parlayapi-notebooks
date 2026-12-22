# NFL forecast disagreement benchmark

[Read the results](https://jacobiusmakes.github.io/parlayapi-notebooks/nfl-market-benchmark/) · [Run the notebook](https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/labs/nfl-market-benchmark/market-vs-model.ipynb) · [Download the 200 disagreements](https://jacobiusmakes.github.io/parlayapi-notebooks/nfl-market-benchmark/disagreements.csv)

ParlayAPI built this small, chronological benchmark so you can test a probability model on a laptop. Predict whether the listed home team won using the rating difference available before its week began. The 2025 test has 271 decisions. A logistic model got 175 right, two fewer than the benchmark built from the recorded prices.

[See the four-season comparison](STUDY.md) or [inspect the five-season source rows](https://jacobiusmakes.github.io/parlayapi-notebooks/nfl-favorites/). No ParlayAPI account is needed to reproduce the results.

## Using the files

The fixed training split ends in 2024. The four-season experiment refits each year using all available earlier years beginning in 2021. Only use the earlier seasons when reproducing an earlier evaluation. The notebook runs independently from its own copy of the source CSV.

| Output | Contents |
| --- | --- |
| train.csv, test.csv | 1,084 training games and 271 test games with the columns below |
| forecasts.csv | 1,084 decided games, 2022 through 2025. The two estimates of a home win are model_home and market_home. |
| disagreements.csv | 200 strict opposite picks. market_net_usd and model_net_usd show hypothetical net dollars risking $10 on each side separately. |
| scores.csv | One row per season and method with decision count, correct picks, average squared probability error and natural log loss |

The two 1,084-row populations overlap but cover different years. Do not use the paired forecast file as the 2021 to 2024 training set.

## Start with one feature

Run the reproduction step below before using this snippet.

Use `prior_elo_gap` as the feature and `home_win` as the label. Fit on 2021 through 2024 and evaluate on 2025 only after freezing the model. Preserve game IDs when scoring your own predictions.

```python
import csv
from statistics import mean

def read(split):
    with open(f"generated/{split}.csv", newline="") as f:
        return list(csv.DictReader(f))

train, test = read("train"), read("test")
assert len(train) == 1084 and len(test) == 271
home_rate = mean(int(row["home_win"]) for row in train)
print(round(mean((home_rate - int(r["home_win"]))**2 for r in test), 4))
# 0.2485
```

| Column | Meaning |
| --- | --- |
| game_id | nflverse game identifier. Use only to join results. |
| season | Regular season year. A January fixture can belong to the previous year. |
| week | Official regular season week from 1 to 18. |
| prior_elo_gap | Home rating minus away rating, in Elo points, before the week. No price inputs. |
| home_win | 1 for a home win and 0 for an away win. Four ties are excluded from scoring. |

Ratings begin at zero before 2021 and carry over at 67% each season. Within a week every forecast uses the same starting ratings. Updates use K = 20, a 45-point adjustment for the designated home team and half a win for a tie. Later test weeks use earlier test results to update team ratings. This models weekly predictions, so it cannot stand in for a full-season forecast made in August.

## Reproduce and verify

Download the [ten-field game CSV](https://jacobiusmakes.github.io/parlayapi-notebooks/nfl-favorites/games.csv) as `research-nfl-v1.csv` next to [reproduce.py](reproduce.py). Run `python3 reproduce.py` with Python 3.9 or newer. The program validates the input digest and rebuilds both splits, the paired and disagreement files and [the scores](https://jacobiusmakes.github.io/parlayapi-notebooks/nfl-market-benchmark/scores.csv) in a separate generated folder. No packages or network calls are needed after you have the two files. The script replaces its five outputs under generated/ when rerun. From the release ZIP use the included research-nfl-v1.csv. Run python3 check.py for the local consistency tests.

For a forward test, [inspect the public NFL example](https://parlay-api.com/v1/try/americanfootball_nfl/odds) or [size a ParlayAPI project](https://parlay-api.com/pricing?utm_source=github&utm_medium=readme&utm_campaign=nfl_disagreement_v1&utm_content=spec). Save the team, book, two prices, market clock when supplied and your own observation time before kickoff. The public preview can be empty.

## Provenance and limits

[Lee Sharpe’s schedule distributed by nflverse](https://github.com/nflverse/nflverse-data/releases/tag/schedules) was retrieved December 22, 2026. See the [dictionary](https://nflreadr.nflverse.com/articles/dictionary_schedules.html) and [nflverse-data license](https://github.com/nflverse/nflverse-data/blob/main/LICENSE.md). ParlayAPI selected regular seasons 2021 through 2025, omitted undecided games from labels and computed new features, splits and benchmark scores. Data and derivatives are shared under [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/). Credit Lee Sharpe, nflverse and ParlayAPI and describe any changes.

The sample is small, includes designated home teams at neutral sites, ignores margin of victory and starts teams at equal strength. The archive does not establish the provider or observation time of an executable quote. Public labels allow retrospective tuning. This is educational research from a data vendor, with no wagering or profit recommendation. The authors of the cited work and data have no implied involvement in this benchmark.

[MIT license for code](https://github.com/JacobiusMakes/parlayapi-notebooks/blob/main/LICENSE) · [Citation metadata](CITATION.cff). Cite the benchmark and the original schedule separately.
