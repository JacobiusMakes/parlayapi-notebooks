"""Regression checks for the fictional, offline player-points exercise."""
from pathlib import Path
import sqlite3
import unittest

SQL = (Path(__file__).parent / "docs/downloads/alternate-points.sql").read_text()
SETUP, REPORTS = SQL.split("-- Only subtract")
BANDS, CLOSES = REPORTS.split("\n", 1)[1].strip().rstrip(";").split(";")


class LadderTest(unittest.TestCase):
    def replay(self, change=""):
        db = sqlite3.connect(":memory:")
        try:
            db.executescript(SETUP + change)
            return db.execute(BANDS).fetchall(), db.execute(CLOSES).fetchall()
        finally:
            db.close()

    def test_two_decisions_and_the_unmatched_close(self):
        bands, closes = self.replay()
        self.assertEqual(bands, [
            ("early", "A", "paired", 48.92, 15.89, 33.03),
            ("early", "B", "late", 50, None, None),
            ("entry", "A", "paired", 50, 17.34, 32.66),
            ("entry", "B", "paired", 50, 12.79, 37.21),
        ])
        self.assertEqual(closes[1], ("A", 34.5, "paired", "paired", 18.18, 21.05, 2.87))
        self.assertEqual(closes[3], ("B", 34.5, "paired", "missing", 13.33, None, None))

    def test_wrong_identity_or_rules_never_grade(self):
        for key in ("game", "athlete", "market", "book", "period", "rules", "line"):
            with self.subTest(key=key):
                _, closes = self.replay(f"UPDATE ladder SET {key}='other' WHERE stage='close'")
                self.assertTrue(all(row[3] == "missing" and row[-1] is None for row in closes))

    def test_unusable_price_or_clock(self):
        for edit, status in [
            ("over_us=NULL", "one or both sides missing"),
            ("under_us=0", "invalid"), ("over_us='450'", "invalid"),
            ("over_us=-90", "invalid"), ("observed='bad'", "clock"),
            ("observed='2026-12-01T19:00:00Z'", "clock"),
            ("received='2026-12-01T18:04:54Z'", "clock"),
            ("received='2026-12-01T18:05:01Z'", "late"),
        ]:
            with self.subTest(edit=edit):
                bands, closes = self.replay(
                    f"UPDATE ladder SET {edit} WHERE stage='entry' AND line=34.5")
                self.assertEqual(bands[2][2:], (status, 50, None, None))
                self.assertIsNone(closes[1][-1])

    def test_no_difference_between_different_snapshots_or_inverted_tails(self):
        for edit in ("observed='2026-12-01T18:04:54Z'", "over_us=-650,under_us=450"):
            bands, _ = self.replay(
                f"UPDATE ladder SET {edit} WHERE stage='entry' AND line=34.5")
            self.assertIsNone(bands[2][-1])

    def test_close_must_be_unique_and_pregame(self):
        for query, status in [
            ("INSERT INTO ladder SELECT * FROM ladder WHERE stage='close'", "ambiguous"),
            ("UPDATE ladder SET observed='2026-12-01T19:00:00Z' WHERE stage='close'", "clock"),
        ]:
            _, closes = self.replay(query)
            self.assertEqual(closes[1][3:], (status, 18.18, None, None))


if __name__ == "__main__":
    unittest.main()
