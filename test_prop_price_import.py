"""Exercise the two actual SQLite result sets from the public analyst download."""
from contextlib import closing
from pathlib import Path
import sqlite3
import unittest

SOURCE = (Path(__file__).parent / "docs/downloads/player-prop-join.sql").read_text()
SCHEMA, REPORTS = SOURCE.split("SELECT source, side, matching_rows, status, american_price\nFROM source_prices")
STATUS = "SELECT source, side, matching_rows, status, american_price\nFROM source_prices" + REPORTS.split(";", 1)[0]
COMPARE = REPORTS.split(";", 1)[1]


class ImportPrice(unittest.TestCase):
    def check_quote(self, value, status, price=None, duplicate=False, book="B"):
        with closing(sqlite3.connect(":memory:")) as db:
            db.executescript(SCHEMA)
            target = "WHERE source=? AND side='over' AND event_id='game-7'"
            self.assertEqual(db.execute("UPDATE quotes SET american_price=? " + target,
                                        (value, book)).rowcount, 1)
            if duplicate:
                db.execute("INSERT INTO quotes SELECT * FROM quotes " + target, (book,))
            cells = db.execute(STATUS).fetchall()
            self.assertEqual(len(cells), 4)
            self.assertIn((book, "over", 2 if duplicate else 1, status, price), cells)
            self.assertIn(("B", "under", 0, "missing_side", None), cells)
            expected = []
            if status == "priced":
                expected = [("over", price, 105) if book == "A" else ("over", -110, price)]
            self.assertEqual(db.execute(COMPARE).fetchall(), expected)

    def test_bad_price_cannot_win_on_either_side_of_the_join(self):
        for book in ("A", "B"):
            for value in (0, 1, 99, -99, "N/A", "", 105.25, -105.25, b"105", "2.10"):
                with self.subTest(book=book, price=value):
                    self.check_quote(value, "invalid_price", book=book)

    def test_valid_prices_after_integer_affinity(self):
        for value in (100, -100, 105, -110, "+105", 100.0):
            with self.subTest(price=value):
                self.check_quote(value, "priced", int(value))

    def test_missing_and_duplicate_take_precedence(self):
        self.check_quote(None, "missing_price")
        for value in (None, 0, 105):
            self.check_quote(value, "ambiguous", duplicate=True)


if __name__ == "__main__":
    unittest.main()
