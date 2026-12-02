import asyncio
import unittest

from rehearse import FixtureFeed, budget_scene, collect, read_sensor, rehearsed_stop


class MeasurementTests(unittest.TestCase):
    def setUp(self):
        self.row = {"sensor": "north", "metric": "temperature_c", "value": 0,
                    "observed_at": "2026-01-15T11:59:59Z"}
        self.received = "2026-01-15T13:00:00+01:00"

    def interpret(self, rows, receipt=None):
        return read_sensor({"received_at": self.received if receipt is None else receipt, "rows": rows},
                           "north", "temperature_c")

    def test_value_and_clock(self):
        self.assertEqual(self.interpret([self.row]), "north temperature_c = 0; observed 1 s before receipt")
        for value in (None, False, "0", float("nan"), float("inf")):
            with self.subTest(value=value):
                self.assertIn("invalid measurement", self.interpret([dict(self.row, value=value)]))

    def test_exact_series_and_uniqueness(self):
        self.assertIn("empty response", self.interpret([]))
        for changed in (dict(sensor="south"), dict(metric="humidity")):
            self.assertIn("0 matching rows", self.interpret([dict(self.row, **changed)]))
        self.assertIn("2 matching rows", self.interpret([self.row, self.row]))

    def test_absent_or_unidentified_rows(self):
        self.assertIn("missing or invalid rows", read_sensor({}, "north", "temperature_c"))
        self.assertIn("unidentified series", self.interpret([self.row, {}]))

    def test_unknown_clock(self):
        for stamp in ("2026-01-15T12:00:00", None, "bad"):
            self.assertIn("age unknown", self.interpret([dict(self.row, observed_at=stamp)]))
        self.assertIn("age unknown", self.interpret([self.row], receipt="bad"))
        self.assertIn("follows receipt", self.interpret([dict(self.row, observed_at="2026-01-15T12:00:01Z")]))


class CancellationTests(unittest.IsolatedAsyncioTestCase):
    async def test_stop(self):
        for point in ("read", "backoff"):
            self.assertIn("opens=1 closes=1", await rehearsed_stop(point))

    async def test_success_closes_once(self):
        class Available(FixtureFeed):
            async def receive(self):
                return {"value": 0}

        feed = Available(fail_read=False)
        self.assertEqual(await collect(feed, 3, feed.delay), "received")
        self.assertEqual((feed.opens, feed.closes, feed.waits), (1, 1, 0))

    async def test_budget(self):
        self.assertIn("opens=3 closes=3 backoffs=2", await budget_scene())

    async def test_no_wait_after_final_attempt(self):
        feed = FixtureFeed(fail_read=True)
        result = await asyncio.wait_for(collect(feed, 1, feed.delay), timeout=1)
        self.assertEqual(result, "attempt limit reached")
        self.assertEqual((feed.opens, feed.closes, feed.waits), (1, 1, 0))

    async def test_invalid_budget_never_opens_resource(self):
        feed = FixtureFeed(fail_read=True)
        with self.assertRaises(ValueError):
            await collect(feed, 0, feed.delay)
        self.assertEqual(feed.opens, 0)


if __name__ == "__main__":
    unittest.main()
