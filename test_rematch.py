"""Exercise the actual Colab comparison with fictional boards and no network."""
import contextlib
import copy
import io
import json
from pathlib import Path
import unittest

CELLS = {c["id"]: "".join(c["source"]) for c in
         json.loads(Path(__file__).with_name("02-no-vig-and-ev.ipynb").read_text())["cells"]}
SPORT = "basketball_nba"


def run(events, sport=SPORT, fail=False):
    calls = []

    def fetch_odds(**options):
        calls.append(options)
        if fail:
            raise RuntimeError("HTTP 429")
        return events

    ns = dict(SPORT=sport, MODE="demo", fetch_odds=fetch_odds, display=lambda _: None)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        for key in ("561e0607", "d82975c3", "6bd042d4", "46f7da17"):
            exec(CELLS[key], ns)
    assert calls == [{"markets": "h2h"}]
    return ns, buf.getvalue()


class MoneylineTest(unittest.TestCase):
    def setUp(self):
        ns, _ = run([])
        with contextlib.redirect_stdout(io.StringIO()):
            exec(CELLS["run-rematch"], ns)
        self.game = ns["rematch"]
        self.first = self.game("fri", -150, 150)
        self.second = self.game("sun", 150, -150)
        self.compare = ns["compare_moneylines"]

    def test_rematch_and_reordered_sides(self):
        self.second["bookmakers"][0]["markets"][0]["outcomes"].reverse()
        table = self.compare([self.first, self.second], SPORT)
        owls = table[table.outcome == "Owls"]
        self.assertEqual(len(table), 8)
        self.assertAlmostEqual(owls.fair_prob_this_book.mean() * 2.5 - 1, 0.25)
        self.assertTrue(table.ev_pct.abs().max() < 1e-10)
        self.assertEqual(owls.groupby("event_id").consensus_fair_prob.first().round(3).to_dict(),
                         {"fri": 0.6, "sun": 0.4})

    def test_book_count_is_local(self):
        extra = copy.deepcopy(self.second["bookmakers"][0])
        extra["key"] = "West"
        self.second["bookmakers"].append(extra)
        ns, output = run([self.first, self.second])
        self.assertIn("2 to 3", output)
        self.assertEqual(ns["odds"].groupby("event_id").book_count.first().to_dict(),
                         {"fri": 2, "sun": 3})

    def test_conflicting_identifiers_do_not_create_extra_votes(self):
        for level in ("bookmakers", "markets", "events"):
            event = copy.deepcopy(self.first)
            records = [event]
            seq = {"events": records, "bookmakers": event["bookmakers"],
                   "markets": event["bookmakers"][0]["markets"]}[level]
            seq.append(copy.deepcopy(seq[0]))
            self.assertTrue(self.compare(records, SPORT).empty)

    def test_missing_fields_and_invalid_prices(self):
        for bad in (None, True, 0, -95, float("nan"), float("inf"), {}, "110"):
            event = copy.deepcopy(self.first)
            event["bookmakers"][0]["markets"][0]["outcomes"][1]["price"] = bad
            self.assertTrue(self.compare([event], SPORT).empty)
        for field in ("id", "away_team", "home_team", "sport_key", "bookmakers"):
            event = {**self.first, field: None}
            self.assertTrue(self.compare([event], SPORT).empty)
        self.first["bookmakers"][0]["markets"][0]["outcomes"][0]["name"] = "Comets"
        self.assertTrue(self.compare([self.first], SPORT).empty)

    def test_soccer_requires_draw_on_both_sides_of_comparison(self):
        event = dict(self.first, sport_key="soccer_epl")
        for book in event["bookmakers"]:
            self.assertTrue(self.compare([event], "soccer_epl").empty)
            book["markets"][0]["outcomes"].append({"name": "Draw", "price": 270})
        self.assertEqual(len(self.compare([event], "soccer_epl")), 6)

    def test_distinguish_failed_empty_and_insufficient(self):
        ns, error = run([], fail=True)
        self.assertTrue(ns["odds"].empty)
        self.assertIn("HTTP 429", error)
        self.assertNotIn("zero events", error)
        self.assertIn("zero events", run([])[1])
        self.first["bookmakers"].pop()
        self.assertIn("None passed", run([self.first])[1])
