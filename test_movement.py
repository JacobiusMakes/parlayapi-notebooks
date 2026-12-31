"""Regression fixtures for notebook 03. Never contact a sportsbook or an API."""
import contextlib
import io
import json
from pathlib import Path
import unittest
from unittest.mock import patch

import matplotlib.pyplot as plt
import pandas as pd

LESSON = json.loads(Path(__file__).with_name("03-line-movement.ipynb").read_text())["cells"]


def run(index, ns):
    exec("".join(LESSON[index]["source"]), ns)


class ObservedMovement(unittest.TestCase):
    def test_start_changes_and_identity(self):
        stamp = "2026-12-28T22:00:00Z"
        market = dict(key="h2h", last_update=stamp, outcomes=[dict(name="B", price=-112)])
        def board(start, team="A", quoted=True):
            books = [dict(key="demo", markets=[market])] if quoted else []
            return [dict(id="g1", away_team=team, home_team="B",
                         commence_time=start, bookmakers=books)]
        boards = iter([board("2026-12-29T00:05:00Z"), board("2026-12-28T19:05:00-05:00"),
                       board(None), board("2026-12-28T23:55:00Z", quoted=False),
                       board(stamp, team="C")])
        ns = dict(RUN_POLLING=True, MODE="demo", SPORT="icehockey_nhl",
                  fetch_odds=lambda **kw: next(boards))
        with contextlib.redirect_stdout(io.StringIO()) as log, patch("time.sleep"):
            run(4, ns)
        self.assertEqual(ns["schedule_history"].changed.tolist(), [False, False, False, True])
        self.assertEqual(ns["history"].event_id.tolist(), ["g1"] * 3)
        self.assertEqual(ns["history"].market_last_update.tolist(), [stamp] * 3)
        self.assertTrue(ns["history"].book_last_update.isna().all())
        self.assertTrue(pd.isna(ns["history"].scheduled_start_utc.iloc[2]))
        self.assertIn("2026-12-28 23:55", log.getvalue())
        self.assertIn("teams changed", log.getvalue())

    def tearDown(self):
        plt.close("all")

    def report(self, prices):
        rows = [{"poll": i, "bookmaker": "A", "outcome": "Foxes", "price": p}
                for i, p in enumerate(prices, 1)]
        ns = dict(pd=pd, display=lambda table: None, MODE="account", POLLS=len(prices),
                  event_label="sample", history=pd.DataFrame(rows))
        out = io.StringIO()
        with contextlib.redirect_stdout(out), patch.object(plt, "show"):
            run(6, ns)
            run(8, ns)
        self.assertNotIn("No movement during", out.getvalue())
        return ns

    def test_round_trip_and_hole(self):
        ns = self.report([-105, 105, None, 100, -105])
        row = ns["summary"].iloc[0]
        self.assertEqual(row["net_pp"], 0)
        self.assertEqual(row["changed_pairs"], 2)
        self.assertEqual(row["adjacent_pairs"], 2)
        plotted = ns["axes"][0, 0].lines[0].get_ydata()
        self.assertAlmostEqual(plotted[0] - plotted[1], 2.43902439)
        self.assertTrue(pd.isna(plotted[2]))

    def test_even_money_does_not_move(self):
        row = self.report([-100, 100])["summary"].iloc[0]
        self.assertEqual(row["changed_pairs"], 0)
        self.assertEqual(row["net_pp"], 0)

    def test_never_interpolate_a_missing_quote(self):
        row = self.report([-105, 0, 105])["summary"].iloc[0]
        self.assertEqual(row["adjacent_pairs"], 0)
        self.assertAlmostEqual(row["net_pp"], -2.43902439)

    def test_no_valid_quotes(self):
        ns = self.report([None, "100", 92, True, float("inf")])
        self.assertTrue(ns["observed"].empty)
        self.assertNotIn("axes", ns)

    def test_fiction_is_separate_from_network_results(self):
        ns = dict(pd=pd, display=lambda table: None, MODE="offline", POLLS=5, history=pd.DataFrame())
        with contextlib.redirect_stdout(io.StringIO()):
            run(6, ns)
            self.assertEqual(len(ns["observed"]), 4)
            self.assertTrue(ns["history"].empty)
            ns["MODE"] = "demo"
            run(6, ns)
            self.assertTrue(ns["observed"].empty)
            self.assertTrue(ns["summary"].empty)

    def test_single_price_cannot_establish_net_change(self):
        row = self.report([None, -110])["summary"].iloc[0]
        self.assertTrue(pd.isna(row["net_pp"]))

    def test_skip_conflicting_quotes(self):
        rows = [{"poll": i, "bookmaker": "North", "outcome": "Foxes", "price": p}
                for i, p in [(1, 100), (2, 102), (2, 105), (3, 110), (3, 110)]]
        ns = dict(pd=pd, display=lambda table: None, MODE="demo", history=pd.DataFrame(rows))
        with contextlib.redirect_stdout(io.StringIO()):
            run(6, ns)
        self.assertEqual(ns["observed"].poll.tolist(), [1, 3])
        self.assertEqual(ns["summary"].iloc[0]["adjacent_pairs"], 0)
