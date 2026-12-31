"""Run the published lesson with local responses only."""
import contextlib
import getpass
import io
import unittest
from unittest.mock import patch

import requests

from test_notebook_privacy import CANARY, ROOT, Response, cells, run_cell

LESSON = cells(ROOT / "04-closing-line-value.ipynb")
FIXTURE = dict(sport_key="soccer_epl", game_date="2026-11-09", bookmaker="draftkings",
               market_key="h2h", home_team="Riva FC", away_team="Sporting Olmo",
               home_odds=120, draw_odds=300, away_odds=120)


class ClosingGradeTests(unittest.TestCase):
    def replay(self, response, mode="account", enabled=True, sport="soccer_epl", date=None):
        seen, output = [], io.StringIO()
        ns = {"display": seen.append}
        with patch.object(requests, "request", return_value=response) as net, \
             patch.object(getpass, "getpass", return_value=CANARY) as prompt, \
             contextlib.redirect_stdout(output):
            self.net, self.prompt = net, prompt
            for cell in LESSON:
                if cell["cell_type"] != "code":
                    continue
                code = "".join(cell["source"])
                code = code.replace('MODE = "offline"', f'MODE = "{mode}"')
                code = code.replace('SPORT = "basketball_nba"', f'SPORT = "{sport}"')
                code = code.replace("RUN_EXTRA_API_CHECKS = False", f"RUN_EXTRA_API_CHECKS = {enabled}")
                code = code.replace("GAME_DATE = None", f"GAME_DATE = {date!r}")
                run_cell(dict(cell, source=[code]), ns)
        self.assertNotIn(CANARY, output.getvalue())
        self.assertIsNone(ns["_runtime_key"])
        return ns, seen, output.getvalue()

    def test_three_way_close_and_private_request(self):
        ns, views, log = self.replay(Response([FIXTURE]), date=FIXTURE["game_date"])
        self.net.assert_called_once()
        self.prompt.assert_called_once()
        args, kw = self.net.call_args
        self.assertEqual(args, ("GET", "https://parlay-api.com/v1/historical/sports/soccer_epl/closing-odds"))
        self.assertEqual(kw["params"], dict(markets="h2h", bookmakers="draftkings", limit=200,
                                             oddsFormat="american", date=FIXTURE["game_date"]))
        self.assertEqual(kw["headers"]["X-API-Key"], CANARY)
        self.assertFalse(kw["allow_redirects"])
        self.assertIn("+20.00%", log)
        self.assertAlmostEqual(views[-1].iloc[0]["estimated_return_pct"], -5.88)
        self.assertAlmostEqual(ns["graded"][0]["price_clv_pct"], 100/11)
        self.assertGreater(ns["grade_home"](dict(FIXTURE, draw_odds=500), "soccer_epl", 140)["estimated_return_pct"], 0)

    def test_bad_rows_do_not_turn_into_grades(self):
        rows = [None, {}, {"home_odds": 100}, *[dict(FIXTURE, **change) for change in [
            dict(draw_odds=None), dict(home_odds=False), dict(away_odds=99),
            dict(away_odds="110"), dict(home_odds=float("inf")), dict(market_key="spreads"),
            dict(sport_key="basketball_nba"), dict(bookmaker=""), dict(home_team="Sporting Olmo")]]]
        ns, views, _ = self.replay(Response(rows))
        self.assertEqual(ns["graded"], [])
        self.assertFalse(views)

    def test_two_way_only_and_no_date_filter(self):
        row = dict(FIXTURE, sport_key="basketball_nba")
        ns, _, _ = self.replay(Response([row, dict(row, draw_odds=None)]), sport="basketball_nba")
        self.assertNotIn("date", self.net.call_args.kwargs["params"])
        self.assertEqual(len(ns["graded"]), 1)
        self.assertAlmostEqual(ns["graded"][0]["estimated_return_pct"], 20)

    def test_no_request_without_both_switches(self):
        for mode, enabled in [("account", False), ("demo", True), ("offline", True)]:
            self.replay(Response([]), mode, enabled)
            self.net.assert_not_called()
            self.prompt.assert_not_called()
        with self.assertRaisesRegex(ValueError, "UTC game date"):
            self.replay(Response([]), date="2026-02-30")
        self.net.assert_not_called()
        self.prompt.assert_not_called()

    def test_failed_transfer_is_not_an_empty_market(self):
        for code in [403, 429, 500]:
            response = Response([])
            response.status_code = code
            with self.assertRaisesRegex(RuntimeError, f"HTTP {code}"):
                self.replay(response)
            self.net.assert_called_once()
        with self.assertRaisesRegex(ValueError, "Expected an archive list"):
            self.replay(Response({"events": []}))
        _, views, log = self.replay(Response([]))
        self.assertIn("No matching rows on this page", log)
        self.assertNotIn("paid tier", log)
        self.assertFalse(views)

    def test_one_page_receipt(self):
        for rows, cost, note in [([FIXTURE], "10", ""), ([], "0", "empty"),
                                  ([FIXTURE], "0", "repeat"), ([], "10", "")]:
            with self.subTest(cost=cost, note=note):
                r = Response(rows)
                r.headers = requests.structures.CaseInsensitiveDict({
                    "X-Requests-Last": cost, "x-requests-remaining": "0",
                    "X-Charge-Note": note, "x-archive-truncated": "false", "private": CANARY})
                _, _, log = self.replay(r)
                self.net.assert_called_once()
                self.assertIn(f"Credits charged: {cost} | Remaining: 0", log)
                if note:
                    self.assertIn("Charge note: " + note, log)
                self.assertNotIn("Page cap reached", log)

    def test_no_charge_inference_or_raw_headers(self):
        for headers in [{}, {"x-requests-last": "-1", "x-requests-remaining": "2, 3",
                             "X-Charge-Note": CANARY, "x-archive-truncated": CANARY}]:
            r = Response([])
            r.headers = headers
            _, _, log = self.replay(r)
            self.net.assert_called_once()
            self.assertIn("Credits charged: unavailable | Remaining: unavailable", log)
            self.assertIn("Page status unavailable", log)

    def test_empty_page_at_cap(self):
        r = Response([])
        r.headers = {"x-archive-truncated": "game_lines", "x-archive-next-offset": "200",
                     "x-requests-last": "0", "x-requests-remaining": "970"}
        _, _, log = self.replay(r)
        self.net.assert_called_once()
        self.assertIn("Credits charged: 0 | Remaining: 970", log)
        self.assertIn("Page cap reached", log)
        self.assertIn("Next offset: 200", log)
        self.assertIn("No matching rows on this page", log)

    def test_nhl_requested_book_and_day_only(self):
        row = dict(FIXTURE, sport_key="icehockey_nhl", game_date="2026-12-29", draw_odds=None)
        r = Response([row, dict(row, bookmaker="other"), dict(row, game_date="2026-12-28")])
        ns, _, log = self.replay(r, sport="icehockey_nhl", date="2026-12-29")
        self.net.assert_called_once()
        self.assertEqual(len(ns["graded"]), 1)
        self.assertIn("Graded 1 of 3", log)

    def test_historical_keys_remain_separate(self):
        books = ["draftkings", "draftkings_an", "draftkings_espn"]
        rows = [dict(FIXTURE, bookmaker=b) for b in books + ["draftkings_extra"]]
        ns, _, _ = self.replay(Response(rows))
        self.assertEqual([r["bookmaker"] for r in ns["graded"]], books)

    def test_skip_known_non_closes(self):
        blocked = [dict(FIXTURE, **flag) for flag in [
            dict(closing_confirmed=False), dict(after_start=True),
            dict(start_known=False), dict(is_opening=True), dict(closing_confirmed="false")]]
        ns, _, log = self.replay(Response(blocked + [FIXTURE, dict(FIXTURE, closing_confirmed=True)]))
        self.assertEqual([r["close_status"] for r in ns["graded"]], ["unverified", "confirmed"])
        self.assertIn("Graded 2 of 7", log)
