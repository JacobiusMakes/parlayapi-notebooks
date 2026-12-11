import importlib.util
import json
from pathlib import Path
import unittest


KIT = Path(__file__).resolve().parents[2] / "docs" / "calendar-kit"
spec = importlib.util.spec_from_file_location("fixture_export", KIT / "export_fixture.py")
exporter = importlib.util.module_from_spec(spec)
spec.loader.exec_module(exporter)


class FixtureExportTests(unittest.TestCase):
    def setUp(self):
        self.history = json.loads((KIT / "demo-history.json").read_text())

    def test_three_public_files_reproduce(self):
        for seq, name in enumerate(("scheduled", "revised", "cancelled")):
            self.assertEqual(exporter.calendar_bytes(self.history, seq), (KIT / (name + ".ics")).read_bytes())

    def test_equivalent_offset_reproduces_the_revision(self):
        self.history["revisions"][1]["event"]["commence_time"] = "2027-02-27T19:15:00-05:00"
        self.assertEqual(exporter.calendar_bytes(self.history, 1), (KIT / "revised.ics").read_bytes())

    def test_absent_or_unreported_start_and_bad_dates(self):
        event = self.history["revisions"][0]["event"]
        for value in (None, "2027-02-27", "2027-02-27T18:30:00", "2027-02-27T18:30:00-05:75"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                event["commence_time"] = value
                exporter.calendar_bytes(self.history, 0)
        event["commence_time"] = "2027-02-27T23:30:00Z"
        event["commence_time_reported"] = False
        with self.assertRaises(ValueError):
            exporter.calendar_bytes(self.history, 0)

    def test_escape_and_fold_by_utf8_byte_length(self):
        name = "Les Étoiles, " + "球" * 32 + "; Club"
        self.history["revisions"][0]["event"]["away_team"] = name
        data = exporter.calendar_bytes(self.history, 0)
        for line in data.split(b"\r\n"):
            self.assertLessEqual(len(line), 75)
            line.decode("utf-8")
        self.assertIn(name.replace(",", "\\,").replace(";", "\\;").encode(), data.replace(b"\r\n ", b""))
        self.history["revisions"][0]["event"]["away_team"] = "Pilots\nLake City"
        with self.assertRaises(ValueError):
            exporter.calendar_bytes(self.history, 0)

    def test_reject_duplicate_revision_and_cancellation_without_history(self):
        self.history["revisions"][1]["sequence"] = 0
        with self.assertRaises(ValueError):
            exporter.calendar_bytes(self.history, 1)
        self.history["revisions"] = self.history["revisions"][2:]
        with self.assertRaises(ValueError):
            exporter.calendar_bytes(self.history, 2)


if __name__ == "__main__":
    unittest.main()
