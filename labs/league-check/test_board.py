"""Offline tests. All connections below are simulated."""
import io
import json
import os
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "docs/league-check"))
import check_board as check


class Tests(unittest.TestCase):
    def run_cli(self, league, *args, key="", status=200, body=b"", short=False, fault=None):
        out, err = io.StringIO(), io.StringIO()
        with patch.dict(os.environ, {"PARLAY_API_KEY": key}, clear=True), \
                patch.object(check.http.client, "HTTPSConnection") as conn, \
                redirect_stderr(err), redirect_stdout(out):
            client = conn.return_value
            response = client.getresponse.return_value
            response.status = status
            response.read.return_value = body
            response.read.side_effect = fault
            response.getheader.return_value = str(len(body) + int(short))
            rc = check.main([league, *args])
            if conn.called:
                conn.assert_called_once_with("parlay-api.com", timeout=15)
                client.request.assert_called_once()
                client.close.assert_called_once()
                self.assertEqual(client.request.call_args.args[0], "GET")
            self.assertNotIn("example-key", err.getvalue() + out.getvalue())
            self.assertEqual(bool(rc), bool(err.getvalue()))
            self.assertEqual(bool(out.getvalue()), not rc)
            return client.request, rc, out.getvalue() + err.getvalue()

    def test_default_is_offline(self):
        for league in check.LEAGUES:
            request, rc, result = self.run_cli(league)
            request.assert_not_called()
            self.assertEqual(rc, 0)
            self.assertIn("1 of 2", result)

    def test_price_sets(self):
        for league in check.LEAGUES:
            for bad in (None, -99, 0, True, float("inf"), "150"):
                game = check.practice(league)[0]
                for book in game["bookmakers"]:
                    book["markets"][0]["outcomes"][0]["price"] = bad
                self.assertIn("0 of 2", check.count_board([game], league))
            game = check.practice(league)[0]
            market = game["bookmakers"][0]["markets"][0]
            market["outcomes"][0] = market["outcomes"][-1]
            self.assertIn("0 of 2", check.count_board([game], league))

    def test_no_cross_book_pairing(self):
        for league in check.LEAGUES:
            game = check.practice(league)[0]
            game["bookmakers"][0]["markets"][0]["outcomes"].pop()
            self.assertIn("0 of 2", check.count_board([game], league))

    def test_bad_events_are_unknown(self):
        for league in check.LEAGUES:
            g = check.practice(league)[0]
            for board in ([g, g], [None], [dict(g, sport_key="other")],
                          [dict(g, home_team=None)], [dict(g, bookmakers=None)], {}):
                with self.assertRaises(ValueError):
                    check.count_board(board, league)
            self.assertIn("No events", check.count_board([], league))
            self.assertIn("blocks", check.count_board([dict(g, bookmakers=[])], league))

    def test_invalid_key_stops_before_request(self):
        for key in ("", " ", "a b", "a\nb"):
            request, rc, msg = self.run_cli("ncaab", "--odds", key=key)
            request.assert_not_called()
            self.assertEqual(rc, 1)
            self.assertIn("PARLAY_API_KEY", msg)

    def test_odds_uses_header_only(self):
        for league, (sport, market) in check.LEAGUES.items():
            raw = json.dumps(check.practice(league)).encode()
            req, rc, result = self.run_cli(league, "--odds", key="example-key", body=raw)
            self.assertEqual(rc, 0)
            self.assertIn("1 of 2", result)
            self.assertEqual(req.call_args.args[1], f"/v1/sports/{sport}/odds?regions=us&markets={market}"
                             "&oddsFormat=american&dateFormat=iso&include_live=false")
            self.assertEqual(req.call_args.kwargs["headers"]["X-API-Key"], "example-key")

    def test_regional_dry_run_matches_the_metered_request(self):
        for league, sport in (("ligue1", "soccer_france_ligue_one"), ("epl", "soccer_epl")):
            for region in ("fr", "uk"):
                path = (f"/v1/sports/{sport}/odds?regions={region}&markets=h2h"
                        "&oddsFormat=american&dateFormat=iso&include_live=false")
                req, rc, msg = self.run_cli(league, "--region", region, key="example-key")
                req.assert_not_called()
                self.assertEqual(rc, 0)
                self.assertIn("1 of 2", msg)
                self.assertIn("GET " + path, msg)
                req, rc, msg = self.run_cli(league, "--region", region, "--odds",
                                            key="example-key", body=json.dumps(check.practice(league)).encode())
                self.assertEqual(rc, 0)
                self.assertEqual(req.call_args.args[1], path)
                self.assertEqual(req.call_args.kwargs["headers"]["X-API-Key"], "example-key")
                self.assertIn("Requested region " + region, msg)

    def test_archive_cannot_claim_a_region(self):
        req, rc, msg = self.run_cli("ligue1", "--archive", "--region", "fr")
        req.assert_not_called()
        self.assertEqual(rc, 1)
        self.assertIn("no region", msg)

    def test_region_must_be_a_single_known_value(self):
        for region in ("fr,uk", "fr&regions=us", "", "ca"):
            with self.assertRaises(ValueError):
                check.request_path("ligue1", False, region)

    def test_errors_do_not_appear_empty(self):
        for options in (dict(short=True), dict(fault=TimeoutError()), dict(status=301),
                        dict(status=403), dict(status=429), dict(status=500)):
            req, rc, msg = self.run_cli("ligue1", "--odds", key="example-key", body=b"[]", **options)
            req.assert_called_once()
            self.assertEqual(rc, 1)
            self.assertNotIn("No events", msg)
        self.assertEqual(self.run_cli("ncaab", "--archive", body=b"{")[1], 1)

    def test_coverage_has_no_key(self):
        for league, (sport, _) in check.LEAGUES.items():
            summary = dict(total_rows=0, sports_covered=0, earliest_date=None, latest_date=None)
            doc = dict(filters_applied=dict(sport_key=sport, source=None), summary=summary, by_sport=[])
            req, rc, msg = self.run_cli(league, "--archive", key="example-key", body=json.dumps(doc).encode())
            self.assertEqual(rc, 0)
            self.assertIn("No rows", msg)
            self.assertNotIn("X-API-Key", req.call_args.kwargs["headers"])
            self.assertEqual(req.call_args.args[1], "/v1/historical/coverage?sport_key=" + sport)
            summary["earliest_date"] = "2026-01-01"
            with self.assertRaises(ValueError):
                check.coverage(doc, league)

    def test_archive_validation(self):
        sport = check.LEAGUES["ligue1"][0]
        day = "2026-05-01"
        row = dict(sport_key=sport, rows=1, first_d=day, last_d=day)
        summary = dict(total_rows=1, sports_covered=1, earliest_date=day, latest_date=day)
        doc = dict(filters_applied=dict(sport_key=sport, source=None), summary=summary, by_sport=[row])
        self.assertIn(day, check.coverage(doc, "ligue1"))
        for invalid in (dict(summary=dict(summary, total_rows=True)), dict(by_sport=[dict(row, rows=True)]),
                        dict(by_sport=[row, row]), dict(filters_applied=dict(sport_key=sport)),
                        dict(filters_applied=dict(sport_key=sport, source="other"))):
            with self.assertRaises(ValueError):
                check.coverage(dict(doc, **invalid), "ligue1")
        for bad in ("2026-02-30", "20260101", "2026-06-01", 20260101, None):
            row["first_d"] = summary["earliest_date"] = bad
            with self.assertRaises(ValueError):
                check.coverage(doc, "ligue1")


if __name__ == "__main__":
    unittest.main()
