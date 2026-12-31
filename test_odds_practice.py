"""Exercise the Python readers copied from the four downloadable worksheets."""

import html
import io
import json
import re
import unittest
import zipfile
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parent / "docs" / "downloads" / "odds-practice"
PAGES = {
    "nhl-odds-canada.html": ("icehockey_nhl", "Complete markets"),
    "cotes-lnh.html": ("icehockey_nhl", "Marchés complets"),
    "cuotas-futbol-1x2.html": ("soccer_epl", "Mercados completos"),
    "odds-futebol-1x2.html": ("soccer_epl", "Mercados completos"),
}


def event(sport, home="North", away="South"):
    # Invert source order to ensure each quote follows its label.
    quotes = [{"name": away, "price": 200}, {"name": home, "price": -250}]
    if sport == "soccer_epl":
        quotes.append({"name": "Draw", "price": 300})
    market = {"key": "h2h", "last_update": "fixture", "outcomes": quotes}
    return {"id": "match", "home_team": home, "away_team": away,
            "bookmakers": [{"key": "book", "markets": [market]}]}


class OddsPractice(unittest.TestCase):
    def test_archive_matches_downloads(self):
        with zipfile.ZipFile(ROOT / "odds-practice.zip") as archive:
            self.assertCountEqual(archive.namelist(), list(PAGES))
            for page in PAGES:
                with self.subTest(page=page):
                    self.assertEqual(archive.read(page), (ROOT / page).read_bytes())

    def read_board(self, page, games):
        sport, _ = PAGES[page]
        source = (ROOT / page).read_text(encoding="utf-8")
        blocks = re.findall(r"<pre\b[^>]*>\s*<code>(.*?)</code>\s*</pre>", source, re.S)
        self.assertEqual(len(blocks), 1)
        snippet = compile(html.unescape(blocks[0]), page, "exec")
        reply = io.BytesIO(json.dumps({"sport_key": sport, "events": games}).encode())
        output = io.StringIO()
        with patch("urllib.request.urlopen", return_value=reply) as request, redirect_stdout(output):
            exec(snippet, {"__name__": "__main__"})
        request.assert_called_once()
        self.assertEqual(request.call_args[0][0], f"https://parlay-api.com/v1/try/{sport}/odds")
        return output.getvalue().splitlines()

    def test_ambiguous_and_missing_teams(self):
        for page, (sport, label) in PAGES.items():
            invalid = ["", "  ", "North", "north", " North ", " nOrTh ", None]
            if sport == "soccer_epl":
                invalid.extend(["Draw", "DRAW", " draw "])
            for away in invalid:
                with self.subTest(page=page, away=away):
                    self.assertEqual(self.read_board(page, [event(sport, away=away)]), [label + " 0"])
            for key in ("home_team", "away_team"):
                with self.subTest(page=page, missing=key):
                    bad = event(sport)
                    del bad[key]
                    self.assertEqual(self.read_board(page, [bad]), [label + " 0"])

    def test_reordered_prices(self):
        for page, (sport, label) in PAGES.items():
            with self.subTest(page=page):
                lines = self.read_board(page, [event(sport)])
                expected = [("North", "-250"), ("South", "+200")]
                if sport == "soccer_epl":
                    expected.insert(1, ("Draw", "+300"))
                self.assertEqual(lines[0], "match book fixture")
                self.assertEqual(lines[-1], label + " 1")
                rows = [line.split() for line in lines[1:-1]]
                self.assertEqual([tuple(row[:2]) for row in rows], expected)
                self.assertAlmostEqual(sum(float(row[-1].rstrip("%")) for row in rows),
                                       100, delta=0.02)

    def test_bad_market_then_good_market(self):
        for page, (sport, label) in PAGES.items():
            good = event(sport)
            expected = self.read_board(page, [good])
            for case in ("null outcome", "duplicate", "incomplete", "null price",
                         "short price", "string price", "boolean price"):
                with self.subTest(page=page, case=case):
                    game = event(sport)
                    markets = game["bookmakers"][0]["markets"]
                    quotes = markets[0]["outcomes"]
                    if case == "null outcome":
                        quotes[0] = None
                    elif case == "duplicate":
                        quotes[0]["name"] = quotes[1]["name"]
                    elif case == "incomplete":
                        quotes.pop()
                    else:
                        quotes[0]["price"] = {"null price": None, "short price": 99,
                                              "string price": "200", "boolean price": True}[case]
                    self.assertEqual(self.read_board(page, [game]), [label + " 0"])
                    markets.extend(good["bookmakers"][0]["markets"])
                    self.assertEqual(self.read_board(page, [game]), expected)


if __name__ == "__main__":
    unittest.main()
