"""ParlayAPI research. Code under MIT. Derived rows under CC BY 4.0.
Schedule by Lee Sharpe via https://github.com/nflverse/nflverse-data/releases/tag/schedules
Rebuild from the credited nflverse subset. Python 3.9+, no API key.
Run in a fresh folder containing research-nfl-v1.csv. Writes generated/.
"""

import csv
from collections import defaultdict
from hashlib import sha256
from itertools import groupby
from math import exp, log
from pathlib import Path
from statistics import mean

raw = Path("research-nfl-v1.csv")
if (
    sha256(raw.read_bytes()).hexdigest()
    != "d60e29538ea6c8cb70cf3b25095148bddf456d93575aac2742bcbb1609cd2e44"
):
    raise ValueError(
        "Expected the version 1 game CSV. Check the source and line endings."
    )
with raw.open() as f:
    games = list(csv.DictReader(f))
out = Path("generated")
out.mkdir(exist_ok=True)


def save(name, records):
    with (out / (name + ".csv")).open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(records[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)


def fit(rows):
    b = w = 0.0
    for _ in range(500):
        errors = [(1 / (1 + exp(-b - w * x)) - y, x) for x, y in rows]
        b -= 0.2 * sum(e for e, _ in errors) / len(errors)
        w -= 0.2 * (sum(e * x for e, x in errors) / len(errors) + 0.01 * w)
    return b, w


def prob(n):
    odds = int(n)
    return 100 / (100 + odds) if odds > 0 else odds / (odds - 100)


ratings = defaultdict(float)
records = []
history = []
scores = []
paired = []
for season in range(2021, 2026):
    ratings = defaultdict(float, {team: r * 0.67 for team, r in ratings.items()})
    if history:
        b, w = fit(history)
        home = mean(y for _, y in history)
    sample = []
    subset = [r for r in games if int(r["season"]) == season]
    for week, group in groupby(
        sorted(subset, key=lambda r: int(r["week"])), key=lambda r: int(r["week"])
    ):
        updates = defaultdict(float)
        for game in group:
            h, a = game["home_team"], game["away_team"]
            gap = ratings[h] - ratings[a]
            elo = 1 / (1 + 10 ** (-(gap + 45) / 400))
            if season > 2021:
                logistic = 1 / (1 + exp(-b - w * (gap / 100)))
                ph, pa = prob(game["home_moneyline"]), prob(game["away_moneyline"])
                probs = [home, elo, logistic, ph / (ph + pa)]
            delta = int(game["home_score"]) - int(game["away_score"])
            y = 0.5 if delta == 0 else int(delta > 0)
            updates[h] += 20 * (y - elo)
            updates[a] -= 20 * (y - elo)
            if y == 0.5:
                continue
            records.append(
                dict(
                    game_id=game["game_id"],
                    season=season,
                    week=week,
                    prior_elo_gap=gap,
                    home_win=y,
                )
            )
            history.append((gap / 100, y))
            if season > 2021:
                sample.append((probs, y))
                paired.append(
                    dict(
                        game_id=game["game_id"],
                        season=season,
                        week=week,
                        model_home=logistic,
                        market_home=probs[3],
                        home_win=y,
                    )
                )
        for team, change in updates.items():
            ratings[team] += change
    if not sample:
        continue
    for col, name in enumerate(("Home rate", "Elo", "Logistic", "Market")):
        obs = [(ps[col], y) for ps, y in sample]
        scores.append(
            dict(
                season=season,
                model=name,
                n=len(obs),
                correct=sum((p >= 0.5) == y for p, y in obs),
                brier=round(mean((p - y) ** 2 for p, y in obs), 6),
                log_loss=round(mean(-log(p if y else 1 - p) for p, y in obs), 6),
            )
        )
save("train", [r for r in records if r["season"] < 2025])
save("test", [r for r in records if r["season"] == 2025])
save("scores", scores)
save("forecasts", paired)


def compare(rows):
    # No directional pick when the price or model implies a 50/50 split.
    by_id = {game["game_id"]: game for game in games}
    picks = []
    for r in rows:
        m, f = r["market_home"], r["model_home"]
        if (m - 0.5) * (f - 0.5) >= 0:
            continue
        game = by_id[r["game_id"]]

        def net(home):
            line = int(game["home_moneyline" if home else "away_moneyline"])
            if home != r["home_win"]:
                return -10.0
            return line / 10 if line > 0 else 1000 / -line

        picks.append(dict(**r, market_net_usd=net(m > 0.5), model_net_usd=net(f > 0.5)))
    return picks


different = compare(paired)
save("disagreements", different)
for year in [2022, 2023, 2024, 2025, None]:
    subset = [p for p in different if year is None or p["season"] == year]
    n = sum(r["market_net_usd"] > 0 for r in subset)
    print(
        year or "All",
        len(subset),
        n,
        len(subset) - n,
        *(
            round(sum(r[name + "_net_usd"] for r in subset), 2)
            for name in ("market", "model")
        ),
    )
