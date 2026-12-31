"""Run the exact published practice cells offline, then test imported rows."""
import contextlib
import io
import json
import unittest
from pathlib import Path


class TestClosingCsv(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        nb = json.loads(Path(__file__).with_name("closing-odds.ipynb").read_bytes())
        scope = {}
        with contextlib.redirect_stdout(io.StringIO()):
            for cell in nb["cells"]:
                if cell["cell_type"] == "code":
                    exec("".join(cell["source"]), scope)
        cls.report = staticmethod(scope["closing_report"])
        cls.target = scope["PRACTICE_MATCH"]
        cls.header = "Div,Date,HomeTeam,AwayTeam,B365CH,B365CD,B365CA"
        cls.prefix = ",".join(cls.target) + ",2.30,3.25,"

    def test_malformed_rows_stop_the_report(self):
        for bad in ("3,10", '"3.10', '3.10,junk', '"3.10"oops'):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                self.report(self.header + "\n" + self.prefix + bad, self.target)
        with self.assertRaises(ValueError):
            self.report(self.header + "\n" + self.prefix[:-1], self.target)

    def test_quoted_names_and_extra_fields(self):
        target = ("T0", "16/08/2024", "Harbor, FC", "Valley FC")
        row = 'T0,16/08/2024,"Harbor, FC",Valley FC,2.30,3.25,3.10,"East, round 1"'
        result = self.report(self.header + ",Memo\r\n" + row, target)
        self.assertEqual(result["status"], "complete")
        self.assertEqual(result["closing_decimal"], dict(home="2.30", draw="3.25", away="3.10"))

    def test_declared_blank_and_invalid_decimal_are_different(self):
        for raw, issue in [("", "missing"), ('"3,10"', "invalid"), ("3_10", "invalid"),
                           ("1e2", "invalid"), ("NaN", "invalid"), ("1", "invalid")]:
            with self.subTest(raw=raw):
                result = self.report(self.header + "\n" + self.prefix + raw, self.target)
                self.assertEqual(result["status"], "incomplete")
                self.assertEqual(result["issues"], {"away": issue})
                self.assertIsNone(result["closing_decimal"]["away"])
