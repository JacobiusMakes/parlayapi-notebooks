"""Compare both translations and the download with an independent SQLite query."""
import csv
from contextlib import closing, redirect_stdout
import io
import json
from pathlib import Path
import sqlite3
import unittest
from unittest.mock import patch

LAB = Path(__file__).resolve().parent
SOURCE = "https://github.com/JacobiusMakes/parlayapi-notebooks/releases/download/world-cup-scorelines-v1/matches.csv"


class TotalsTests(unittest.TestCase):
    def test_labels_and_export(self):
        buf = io.StringIO(newline="")
        writer = csv.writer(buf, lineterminator="\n")
        with closing(sqlite3.connect((LAB / "worldcup.db").as_uri() + "?mode=ro", uri=True)) as db:
            rows = db.execute("SELECT * FROM matches ORDER BY tournament, source_row")
            writer.writerow([field[0] for field in rows.description])
            writer.writerows(rows)
            expected = db.execute("""
                WITH totals AS (
                    SELECT tournament, source_row, team1, team2,
                           regulation1 + regulation2 AS regulation,
                           coalesce(extra_time1 + extra_time2, regulation1 + regulation2) AS final,
                           coalesce(shootout1 + shootout2, 0) AS kicks
                    FROM matches WHERE stage != 'Group'
                )
                SELECT tournament, source_row, team1, team2, regulation, final, final + kicks,
                       CASE WHEN final >= 3 THEN 'extra_time' ELSE 'shootout' END
                FROM totals WHERE regulation <= 2 AND final + kicks >= 3
                ORDER BY tournament, source_row
            """).fetchall()
        self.assertEqual(len(expected), 24)
        with (LAB.parents[1] / "docs/downloads/world-cup-totals-25.csv").open(encoding="utf-8") as f:
            table = csv.reader(f)
            self.assertEqual(next(table), [
                "tournament", "source_row", "team1", "team2", "goals_90",
                "goals_through_extra_time", "incorrect_total_with_shootout", "first_error",
            ])
            self.assertEqual(list(table), [list(map(str, row)) for row in expected])

        for filename in ("gols.pt-BR.ipynb", "goles.es.ipynb"):
            with self.subTest(filename=filename), redirect_stdout(io.StringIO()):
                book = json.loads((LAB / filename).read_text(encoding="utf-8"))
                code = ["".join(c["source"]) for c in book["cells"] if c["cell_type"] == "code"]
                ns = {}
                with patch("urllib.request.urlopen", return_value=io.BytesIO(buf.getvalue().encode())) as fetch:
                    for cell in code:
                        exec(cell, ns)
                fetch.assert_called_once_with(SOURCE, timeout=20)
                self.assertEqual(ns["counts"], [44, 52, 68])
                self.assertEqual(ns["changed"], [
                    (str(y), str(i), a, b, (r, e, p)) for y, i, a, b, r, e, p, _ in expected
                ])
                for line, counts in [(1.5, [72, 75, 80]), (3.5, [20, 23, 38])]:
                    exec(code[-1].replace("line = 2.5", f"line = {line}"), ns)
                    self.assertEqual(ns["counts"], counts)
                with patch("urllib.request.urlopen", return_value=io.BytesIO(b"bad input")):
                    with self.assertRaisesRegex(ValueError, "CSV SHA-256"):
                        exec(code[0], {})
