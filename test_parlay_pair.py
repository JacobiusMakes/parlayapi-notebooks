"""Exercise notebook 05 with fictional boards only, including the optional POST."""
import contextlib
import getpass
import io
import unittest
from unittest.mock import patch

import requests

from test_notebook_privacy import CANARY, ROOT, Response, cells, run_cell


def game(key, *prices):
    return dict(id=key, canonical_event_id="event-" + key, sport_key="basketball_nba",
                away_team="Road " + key, home_team=key, bookmakers=[
        dict(key=book, markets=[dict(key="h2h", outcomes=[dict(name=key, price=price)])])
        for book, price in prices])


A = game("A", ("fanduel", 150), ("draftkings", 120))
B = game("B", ("draftkings", 120), ("fanduel", 100))


def replay(board, *, mode="demo", extra=True, status=200):
    data = board if mode == "account" else dict(demo=True, events=board)
    first = Response(data)
    first.status_code = status
    second = Response({"independent_baseline": {"decimal_price": 5.50}})
    ns = {}
    stream = io.StringIO()
    with patch.object(requests, "request", side_effect=[first, second]) as calls, \
         patch.object(getpass, "getpass", return_value=CANARY), contextlib.redirect_stdout(stream):
        for cell in cells(ROOT / "05-parlay-pricing.ipynb"):
            if cell["cell_type"] == "code":
                run_cell(cell, ns)
                if cell.get("id") == "3c0c4762":
                    ns.update(MODE=mode, RUN_EXTRA_API_CHECKS=extra)
    return ns, calls.call_args_list, stream.getvalue()


class PairChecks(unittest.TestCase):
    def test_no_fallback_request_on_empty_or_missing_game(self):
        for board in ([], [A], [A, game("B")], [A, game("B", ("fanduel", None))]):
            with self.subTest(size=len(board)):
                ns, calls, _ = replay(board)
                self.assertEqual(len(calls), 1)
                self.assertFalse(ns["legs"])

    def test_refusal_stops_all_requests(self):
        for status in (403, 429):
            ns, calls, output = replay([], mode="account", status=status)
            self.assertEqual(len(calls), 1)
            self.assertIn(str(status), output)
            self.assertNotIn(CANARY, output)
            self.assertFalse(ns["legs"])

    def test_distinct_events(self):
        for other in (A, dict(B, id=A["id"]), dict(B, canonical_event_id=A["canonical_event_id"]),
                      dict(B, home_team="A", away_team="Road A"), dict(B, id=None, canonical_event_id=None)):
            self.assertFalse(replay([A, other], extra=False)[0]["legs"])

    def test_shared_product_and_anonymous_cross_check(self):
        for mode in ("demo", "account"):
            ns, calls, output = replay([A, B], mode=mode)
            self.assertEqual(len(calls), 2)
            self.assertEqual(calls[1].args, ("POST", "https://parlay-api.com/v1/try/sgp/price"))
            self.assertNotIn("X-API-Key", calls[1].kwargs["headers"])
            self.assertEqual(calls[1].kwargs["json"], {"legs": [{"price": 150}, {"price": 120}]})
            self.assertNotIn(CANARY, output)
            self.assertIn("agrees", output)
            self.assertEqual(ns["comparison"]["shared_book"], "fanduel")
            self.assertAlmostEqual(ns["comparison"]["gap"], 25)

    def test_no_shared_source_or_invalid_quotes(self):
        solo = game("A", ("fanduel", 150))
        for price in [None, 50, True, "110", 1e300]:
            two = game("B", ("fanduel", price), ("draftkings", 120))
            ns, calls, _ = replay([solo, two], extra=False)
            self.assertIsNone(ns["comparison"]["shared_book"])
            self.assertIsNone(ns["comparison"]["gap"])
            self.assertEqual(len(calls), 1)

    def test_ambiguous_or_unavailable_home_quote_is_excluded(self):
        for key in ["suspended", "is_suspended", "is_dfs_flat_payout"]:
            row = game("A", ("fanduel", 120))
            row["bookmakers"][0]["markets"][0]["outcomes"][0][key] = True
            self.assertFalse(replay([row, B], extra=False)[0]["legs"])
        for prices in [[("fanduel", 150), ("fanduel", 170)], [("novig", 150)]]:
            self.assertFalse(replay([game("A", *prices), B], extra=False)[0]["legs"])

    def test_fictional_example_and_even_prices(self):
        ns, calls, output = replay([], mode="offline")
        self.assertFalse(calls)
        self.assertIn("$25.00", output)
        self.assertIn("1,200 credits", output)
        same = ns["compare_pair"]([game("A", ("fanduel", 100)), game("B", ("fanduel", -100))])
        self.assertEqual(same["gap"], 0)
