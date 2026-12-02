"""A local rehearsal for two engineering interviews. Python 3.9+, stdlib only."""
import argparse
import asyncio
from contextlib import asynccontextmanager
from datetime import datetime, timezone
from math import isfinite


def utc(value):
    if not isinstance(value, str):
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    return parsed.astimezone(timezone.utc) if parsed.utcoffset() is not None else None


def read_sensor(batch, sensor, metric):
    """Interpret one successful fixture response for one exact series."""
    rows = batch.get("rows") if isinstance(batch, dict) else None
    if not isinstance(rows, list):
        return "missing or invalid rows; reading unknown"
    if any(not isinstance(row, dict) or not row.get("sensor") or not row.get("metric") for row in rows):
        return "unidentified series in response; reading unknown"
    if not rows:
        return "empty response; reading unknown"
    selected = [row for row in rows if (row["sensor"], row["metric"]) == (sensor, metric)]
    if len(selected) != 1:
        return f"{len(selected)} matching rows; reading unknown"
    row = selected[0]
    observed, received = utc(row.get("observed_at")), utc(batch.get("received_at"))
    if observed is None or received is None:
        return "missing or ambiguous clock; age unknown"
    if observed > received:
        return "observation clock follows receipt; age unknown"
    value = row.get("value")
    if type(value) not in (int, float) or not isfinite(value):
        return "missing or invalid measurement; reading unknown"
    age = (received - observed).total_seconds()
    return f"{sensor} {metric} = {value:g}; observed {age:g} s before receipt"


def data_scene():
    received = "2026-01-15T12:00:10Z"
    original = {"sensor": "north", "metric": "temperature_c", "value": 0,
                "observed_at": "2026-01-15T12:00:02Z"}
    examples = [
        ("No rows", []),
        ("Wrong series", [dict(original, sensor="south")]),
        ("Missing clock", [dict(original, observed_at=None)]),
        ("Ambiguous selection", [original, dict(original, value=4)]),
        ("Observed zero", [original]),
    ]
    for label, rows in examples:
        result = read_sensor({"received_at": received, "rows": rows}, "north", "temperature_c")
        print(f"{label} | {result}")


class FixtureFeed:
    """A fake resource with observable open, blocked-read and cleanup points."""
    def __init__(self, fail_read):
        self.fail_read = fail_read
        self.reading = asyncio.Event()
        self.backing_off = asyncio.Event()
        self.opens = 0
        self.closes = 0
        self.waits = 0

    @asynccontextmanager
    async def connect(self):
        self.opens += 1
        try:
            yield self
        finally:
            self.closes += 1

    async def receive(self):
        self.reading.set()
        if self.fail_read:
            raise ConnectionError("scripted disconnect")
        await asyncio.Event().wait()

    async def delay(self):
        self.waits += 1
        self.backing_off.set()
        await asyncio.Event().wait()


async def collect(feed, attempt_limit, delay):
    if attempt_limit < 1:
        raise ValueError("attempt_limit must be positive")
    for attempt in range(1, attempt_limit + 1):
        try:
            async with feed.connect() as connection:
                await connection.receive()
                return "received"
        except ConnectionError:
            if attempt == attempt_limit:
                return "attempt limit reached"
            await delay()
    raise AssertionError("unreachable")


async def rehearsed_stop(point):
    feed = FixtureFeed(fail_read=point == "backoff")
    task = asyncio.create_task(collect(feed, 3, feed.delay))
    gate = feed.reading if point == "read" else feed.backing_off
    try:
        await asyncio.wait_for(gate.wait(), timeout=2)
    finally:
        task.cancel()
        try:
            await task
        except asyncio.CancelledError:
            pass
    assert task.cancelled() and feed.opens == feed.closes == 1
    assert feed.waits == (1 if point == "backoff" else 0)
    return f"cancelled during {point} | opens={feed.opens} closes={feed.closes} backoffs={feed.waits}"


async def budget_scene():
    feed = FixtureFeed(fail_read=True)
    async def next_turn():
        feed.waits += 1
        await asyncio.sleep(0)
    result = await collect(feed, 3, next_turn)
    assert result == "attempt limit reached" and (feed.opens, feed.closes, feed.waits) == (3, 3, 2)
    return f"{result} | opens={feed.opens} closes={feed.closes} backoffs={feed.waits}"


async def lifecycle_scene():
    for point in ("read", "backoff"):
        print(await rehearsed_stop(point))
    print(await budget_scene())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scene", choices=["data", "lifecycle", "all"], default="all", nargs="?")
    scene = parser.parse_args().scene
    if scene in ("all", "data"):
        data_scene()
    if scene in ("all", "lifecycle"):
        asyncio.run(lifecycle_scene())
