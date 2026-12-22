"""Rebuild the benchmark offline and verify payouts against the original rows."""

import csv
import sys
import subprocess
from pathlib import Path
from decimal import Decimal as D
from tempfile import TemporaryDirectory
from shutil import copyfile


def read(path):
    with path.open(newline="") as file:
        return list(csv.DictReader(file))


def check(tmp):
    lab = Path(__file__).resolve().parent
    source = lab / "research-nfl-v1.csv"
    if not source.exists():
        source = lab.parents[1] / "docs/nfl-favorites/games.csv"
    copyfile(source, tmp / source_name)
    subprocess.run([sys.executable, str(lab / "reproduce.py")], cwd=tmp, check=True)
    games = {g["game_id"]: g for g in read(source)}
    assert len(games) == 1359
    folder = tmp / "generated"
    train, test, forecasts, picks, scores = [
        read(folder / (k + ".csv"))
        for k in ("train", "test", "forecasts", "disagreements", "scores")
    ]
    assert list(map(len, (train, test, forecasts, picks, scores))) == [
        1084,
        271,
        1084,
        200,
        16,
    ]
    decided = {key for key, g in games.items() if g["home_score"] != g["away_score"]}
    for data, first, last in [
        (train, 2021, 2024),
        (test, 2025, 2025),
        (forecasts, 2022, 2025),
    ]:
        ids = {row["game_id"] for row in data}
        assert len(ids) == len(data)
        assert ids == {k for k in decided if first <= int(games[k]["season"]) <= last}
        for row in data:
            g = games[row["game_id"]]
            assert g["week"] == row["week"] and g["season"] == row["season"]
            assert int(row["home_win"]) == int(
                int(g["home_score"]) > int(g["away_score"])
            )

    def probability(price):
        return D(100) / (100 + price) if price > 0 else -price / (100 - price)

    expected = set()
    for row in forecasts:
        g = games[row["game_id"]]
        h, a = [probability(D(g[k + "_moneyline"])) for k in ("home", "away")]
        p, q = D(row["market_home"]), D(row["model_home"])
        assert abs(p - h / (h + a)) < D("1e-12") and 0 < q < 1
        if min(p, q) < D("0.5") < max(p, q):
            expected.add(row["game_id"])
    assert expected == {r["game_id"] for r in picks}
    for field, wins, all_net, without_net in [
        ("market", 118, "-47.31", "-62.03"),
        ("model", 82, "-72.60", "-23.50"),
    ]:
        amounts = []
        for row in picks:
            game = games[row["game_id"]]
            home = float(row[field + "_home"]) > 0.5
            price = D(game["home_moneyline" if home else "away_moneyline"])
            net = (
                D(10) * (1 / probability(price) - 1)
                if home == bool(int(row["home_win"]))
                else D(-10)
            )
            assert abs(net - D(row[field + "_net_usd"])) < D("1e-12")
            amounts.append((net, int(game["week"])))
        assert sum(n > 0 for n, _ in amounts) == wins
        assert sum(w == 18 for _, w in amounts) == 15
        assert round(sum(n for n, _ in amounts), 2) == D(all_net)
        assert round(sum(n for n, w in amounts if w != 18), 2) == D(without_net)
    print(
        "Verified game IDs, splits, outcomes, market probabilities and simulated net results."
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run Python without optimization to verify all assertions.")
    source_name = "research-nfl-v1.csv"
    with TemporaryDirectory() as path:
        check(Path(path))
