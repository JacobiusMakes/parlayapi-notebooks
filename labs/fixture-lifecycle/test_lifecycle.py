"""Check the distributed JSON and replay it as a consumer of the fixture log."""
import json
import subprocess
import sys
import unittest
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / "docs" / "downloads"
TERMINAL = {"completed", "abandoned", "cancelled"}


def clock(row, key):
    return datetime.fromisoformat(row[key].replace("Z", "+00:00"))


def run(seed):
    return subprocess.check_output([sys.executable, ASSETS / "make_baseball_fixtures.py",
                                    "--seed", str(seed)])


class FixtureLifecycle(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = (ASSETS / "baseball-fixtures.json").read_bytes()
        cls.doc = json.loads(cls.raw)
        cls.games = cls.doc["fixtures"]
        cls.cases = {game["case"]: game for game in reversed(cls.games)}

    def test_reproducible_and_fictional(self):
        self.assertEqual(self.raw, run(41))
        self.assertTrue(self.doc["fictional"])
        self.assertEqual(self.doc["time_basis"], "UTC")
        self.assertEqual(self.doc["fixture_count"], 50)
        self.assertEqual(self.doc["case_count"], 20)
        self.assertEqual(len(self.games), 50)
        self.assertEqual(len(self.cases), 20)
        self.assertEqual(len({g["fixture_id"] for g in self.games}), 50)
        other = json.loads(run(-97))["fixtures"]
        self.assertEqual(len(other), 50)
        self.assertEqual([g["history"][0]["scheduled_start"] for g in self.games],
                         [g["history"][0]["scheduled_start"] for g in other])
        self.assertNotEqual([g["home"] for g in self.games], [g["home"] for g in other])

    def test_histories_and_terminal_states(self):
        possible = {"scheduled": {"scheduled", "delayed", "postponed", "cancelled", "playing"},
                    "delayed": {"delayed", "playing"}, "postponed": {"scheduled", "cancelled"},
                    "playing": {"completed", "abandoned", "suspended"},
                    "suspended": {"playing", "abandoned"}}
        for game in self.games:
            with self.subTest(game=game["fixture_id"]):
                events = game["history"]
                self.assertNotEqual(game["home"], game["away"])
                self.assertEqual(events[0]["change"], "listed")
                self.assertEqual(events[0]["state"], "scheduled")
                self.assertEqual([r["sequence"] for r in events], list(range(1, len(events) + 1)))
                for i, row in enumerate(events):
                    self.assertTrue(row["observed_at"].endswith("Z"))
                    if row["scheduled_start"]:
                        self.assertTrue(row["scheduled_start"].endswith("Z"))
                        clock(row, "scheduled_start")
                    if row["state"] == "postponed":
                        self.assertIsNone(row["scheduled_start"])
                    if i:
                        self.assertGreater(clock(row, "observed_at"), clock(events[i-1], "observed_at"))
                        self.assertIn(row["state"], possible.get(events[i-1]["state"], set()))
                    if row["state"] in TERMINAL:
                        self.assertEqual(i, len(events) - 1)
                self.assertLessEqual(sum(r["change"] == "first_pitch" for r in events), 1)

    def test_clock_examples(self):
        games = self.cases
        played = games["played-as-listed"]["history"]
        self.assertEqual(played[1]["observed_at"], played[0]["scheduled_start"])
        for case, earlier in [("start-moved-earlier", True), ("start-moved-later", False)]:
            initial, change = games[case]["history"][:2]
            self.assertEqual(clock(change, "scheduled_start") < clock(initial, "scheduled_start"), earlier)
        first, change = games["start-moved-past-midnight-utc"]["history"][:2]
        self.assertGreater(clock(change,"scheduled_start").date(), clock(first,"scheduled_start").date())
        due = games["delayed-without-estimate"]["history"]
        self.assertIsNone(due[1]["scheduled_start"])
        self.assertGreater(due[2]["observed_at"], due[0]["scheduled_start"])
        delays = games["revised-delay-estimate"]["history"]
        self.assertNotEqual(delays[2]["scheduled_start"], delays[3]["scheduled_start"])
        self.assertEqual([r["state"] for r in delays[1:4]], ["delayed"] * 3)
        trace = games["postponed-next-day"]["history"]
        self.assertEqual(games["postponed-next-day"]["fixture_id"], "FIC-007")
        self.assertEqual([r for r in trace if r["observed_at"] <= "2040-06-19T15:20Z"][-1]["state"], "postponed")
        self.assertEqual(trace[2]["scheduled_start"], "2040-06-20T15:00Z")
        self.assertEqual(games["postponed-date-unknown"]["history"][-1]["state"], "postponed")
        self.assertEqual(Counter(r["change"] for r in games["postponed-twice"]["history"])["postpone"], 2)

    def test_interruptions_and_cancellations(self):
        patterns = {
            "cancelled-before-start": ["listed", "cancel"],
            "cancelled-after-postponement": ["listed", "postpone", "cancel"],
            "suspended-and-resumed": ["listed", "first_pitch", "suspend", "resume", "final"],
            "two-interruptions": ["listed", "first_pitch", "suspend", "resume", "suspend", "resume", "final"],
            "abandoned-during-play": ["listed", "first_pitch", "abandon"],
            "abandoned-after-suspension": ["listed", "first_pitch", "suspend", "abandon"],
        }
        for case, changes in patterns.items():
            self.assertEqual([r["change"] for r in self.cases[case]["history"]], changes)
        next_day = self.cases["resumed-next-day"]["history"]
        self.assertGreater(clock(next_day[3],"observed_at").date(), clock(next_day[2],"observed_at").date())

    def test_venue_and_doubleheader_identity(self):
        moved = self.cases["moved-to-neutral-ground"]["history"]
        self.assertFalse(moved[0]["neutral"])
        self.assertTrue(moved[1]["neutral"])
        self.assertNotEqual(moved[0]["venue"], moved[1]["venue"])
        self.assertTrue(all(r["neutral"] for r in self.cases["neutral-from-scheduling"]["history"]))
        pairs = defaultdict(list)
        for game in self.games:
            if game["doubleheader_id"]:
                pairs[game["doubleheader_id"]].append(game)
            else:
                self.assertIsNone(game["game_number"])
        self.assertEqual(len(pairs), 2)
        for first, second in pairs.values():
            self.assertEqual([first["game_number"], second["game_number"]], [1, 2])
            self.assertNotEqual(first["fixture_id"], second["fixture_id"])
            self.assertEqual((first["home"], first["away"]), (second["home"], second["away"]))
            self.assertEqual(first["history"][0]["venue"], second["history"][0]["venue"])
            self.assertEqual(first["history"][0]["scheduled_start"][:10], second["history"][0]["scheduled_start"][:10])
            self.assertLess(first["history"][-1]["observed_at"], second["history"][1]["observed_at"])


if __name__ == "__main__":
    unittest.main()
