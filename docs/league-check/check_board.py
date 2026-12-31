"""Check one market at a time. Default mode uses fictional examples offline.

Python 3.9+. Run python3 check_board.py --help. No third-party packages.
"""
import argparse
import http.client
import json
import math
import os
import sys
from datetime import date

LEAGUES = {
    "epl": ("soccer_epl", "h2h"),
    "seriea": ("soccer_italy_serie_a", "h2h"),
    "ligue1": ("soccer_france_ligue_one", "h2h"),
    "ncaab": ("basketball_ncaab", "spreads"),
}
REGIONS = ("us", "fr", "uk")
HOST = "parlay-api.com"
MAX_BYTES = 8_000_000


def request_path(league, archive, region=None):
    if region is not None and (archive or region not in REGIONS):
        raise ValueError("Select a single supported odds region. Archive summaries have no region.")
    sport, market = LEAGUES[league]
    if archive:
        return "/v1/historical/coverage?sport_key=" + sport
    return (f"/v1/sports/{sport}/odds?regions={region or 'us'}&markets={market}"
            "&oddsFormat=american&dateFormat=iso&include_live=false")


def fetch(league, archive, region=None):
    path = request_path(league, archive, region)
    headers = {"Accept": "application/json", "User-Agent": "ParlayAPI-league-check/1"}
    if not archive:
        key = os.environ.get("PARLAY_API_KEY", "")
        if not key or not key.isascii() or not key.isprintable() or " " in key:
            raise ValueError("Set a nonblank PARLAY_API_KEY privately in your terminal.")
        headers["X-API-Key"] = key
    conn = http.client.HTTPSConnection(HOST, timeout=15)
    try:
        conn.request("GET", path, headers=headers)
        res = conn.getresponse()
        if res.status != 200:
            raise ValueError(f"HTTP {res.status}. Result unknown. No retry.")
        length = res.getheader("Content-Length")
        raw = res.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES or (length is not None and length.strip() != str(len(raw))):
            raise ValueError("Incomplete or large response. Result unknown.")
    finally:
        conn.close()
    try:
        return json.loads(raw)
    except (ValueError, RecursionError):
        raise ValueError("Unreadable JSON. Result unknown.") from None


def coverage(data, league):
    sport = LEAGUES[league][0]
    mismatch = ValueError("Could not confirm the archive scope or dates.")
    if not isinstance(data, dict) or data.get("error"):
        raise mismatch
    filters = data.get("filters_applied")
    summary = data.get("summary")
    if not isinstance(filters, dict) or filters.get("sport_key") != sport or filters.get("source", False) is not None:
        raise mismatch
    if not isinstance(summary, dict) or type(summary.get("sports_covered")) is not int:
        raise mismatch
    n = summary.get("total_rows")
    if type(n) is not int or n < 0:
        raise mismatch
    if n == 0:
        if (data.get("by_sport") != [] or summary.get("sports_covered") != 0
                or any(summary.get(k) is not None for k in ("earliest_date", "latest_date"))):
            raise mismatch
        return f"{sport} | No rows reported for this filter."
    rows = data.get("by_sport")
    if not isinstance(rows, list) or len(rows) != 1 or not isinstance(rows[0], dict):
        raise mismatch
    row = rows[0]
    if (row.get("sport_key") != sport or type(row.get("rows")) is not int
            or row.get("rows") != n or summary.get("sports_covered") != 1):
        raise mismatch
    first, last = summary.get("earliest_date"), summary.get("latest_date")
    try:
        if any(not isinstance(d, str) or date.fromisoformat(d).isoformat() != d
               for d in (first, last)) or first > last:
            raise mismatch
    except (ValueError, TypeError):
        raise mismatch from None
    if first != row.get("first_d") or last != row.get("last_d"):
        raise mismatch
    return (f"{sport} | {n:,} archive rows | {first} to {last}. "
            "Gaps and result-only rows are possible. Prices unconfirmed.")


def number(v):
    return type(v) in (int, float) and -1e15 < v < 1e15 and math.isfinite(v)


def label(v):
    return isinstance(v, str) and 0 < len(v) <= 160 and v.strip() == v and v.isprintable()


def full_set(market, home, away, league):
    """Check a single market block at a single book. Never fill a missing side."""
    kind = LEAGUES[league][1]
    if not isinstance(market, dict) or market.get("key") != kind:
        return False
    expected = [home, away] + (["Draw"] if kind == "h2h" else [])
    outcomes = market.get("outcomes")
    if not isinstance(outcomes, list) or len(outcomes) != len(expected):
        return False
    if not all(label(name) for name in expected) or len(set(expected)) != len(expected):
        return False
    sides = {}
    for item in outcomes:
        if not isinstance(item, dict):
            return False
        name, price = item.get("name"), item.get("price")
        if name not in expected or name in sides or not number(price) or abs(price) < 100:
            return False
        sides[name] = item.get("point")
    if kind == "h2h":
        return True
    return all(number(p) for p in sides.values()) and sides[home] == -sides[away]


def count_board(board, league, event_id=None, bookmaker=None):
    sport, kind = LEAGUES[league]
    if not isinstance(board, list):
        raise ValueError("Expected an events array. Count unknown.")
    full = checked = 0
    event_ids = set()
    details = []
    for event in board:
        if not isinstance(event, dict) or event.get("sport_key") != sport:
            raise ValueError("Unexpected sport or malformed event. Count unknown.")
        home, away, eid = (event.get(k) for k in ("home_team", "away_team", "id"))
        books = event.get("bookmakers")
        if (not all(label(v) for v in (home, away, eid)) or home == away
                or eid in event_ids or not isinstance(books, list)):
            raise ValueError("Check event identity and bookmakers. Count unknown.")
        event_ids.add(eid)
        if event_id is not None and event_id != eid:
            continue
        start_full, start_checked = full, checked
        for book in books:
            if (not isinstance(book, dict) or not label(book.get("key"))
                    or not isinstance(book.get("markets"), list)):
                raise ValueError("Malformed book. Count unknown.")
            if bookmaker is not None and book["key"] != bookmaker:
                continue
            for m in book["markets"]:
                if not isinstance(m, dict) or not label(m.get("key")):
                    raise ValueError("Malformed market. Count unknown.")
                if m["key"] == kind:
                    checked += 1
                    full += int(full_set(m, home, away, league))
        if bookmaker is not None and event_id is None and checked > start_checked:
            details.append(f"{home} v {away} | {eid} | {full-start_full} of {checked-start_checked}")
    if event_id is not None and event_id not in event_ids:
        return f"{sport} | No matching event in this response."
    if not board:
        return f"{sport} | No events in this response."
    if not checked:
        if event_id is not None or bookmaker is not None:
            return f"{sport} | No {kind} blocks for this selection."
        return f"{sport} | {len(board)} events. No {kind} blocks in this response."
    summary = f"{sport} | {full} of {checked} {kind} market blocks pass the price check."
    return "\n".join([summary] + details)


def practice(league):
    if league == "seriea":
        home, away = "Riva FC", "Sporting Olmo"
        a, b = {"name": home, "price": 120}, {"name": away, "price": 120}
        complete, incomplete = [a, {"name": "Draw", "price": 300}, b], [a, b]
    elif league in ("ligue1", "epl"):
        home, away = "Port FC", "Valley AC"
        a, b = {"name": home, "price": 135}, {"name": away, "price": 215}
        complete, incomplete = [a, {"name": "Draw", "price": 240}, b], [a, b]
    else:
        home, away = "Harbor", "Summit"
        a = {"name": home, "point": -4.5, "price": -110}
        b = {"name": away, "point": 4.5, "price": -110}
        complete, incomplete = [a, b], [a, dict(b, point=5.5)]
    sport, market = LEAGUES[league]
    books = [{"key": key, "markets": [{"key": market, "outcomes": rows}]}
             for key, rows in (("example_a", complete), ("example_b", incomplete))]
    return [{"sport_key": sport, "id": "practice", "home_team": home,
             "away_team": away, "bookmakers": books}]


def same_lines(board):
    """Count full-game spread candidates within one response, never across games."""
    summary = count_board(board, "ncaab")
    if not board:
        return summary
    matched = different = conflicts = 0
    for event in board:
        home, away = event["home_team"], event["away_team"]
        lines = {}
        for book in event["bookmakers"]:
            for market in book["markets"]:
                if not full_set(market, home, away, "ncaab"):
                    continue
                # Only the default game-level schema. Do not mix explicit periods.
                if any(k in part for part in [market, *market["outcomes"]]
                       for k in ("period", "period_key", "period_name")):
                    continue
                by_team = {o["name"]: o for o in market["outcomes"]}
                point = by_team[home]["point"]
                # American +100 and -100 have the same payout.
                prices = tuple(100 if side["price"] == -100 else side["price"]
                               for side in (by_team[home], by_team[away]))
                books = lines.setdefault(point, {})
                books.setdefault(book["key"].casefold(), set()).add(prices)
        for books in lines.values():
            conflicts += sum(len(v) > 1 for v in books.values())
            # A repeated book counts once. A conflicting pair has no reliable order.
            prices = [next(iter(v))[0] for v in books.values() if len(v) == 1]
            if len(prices) >= 2:
                matched += 1
                different += int(len(set(prices)) > 1)
    return (f"{summary}\nLines at 2+ book keys: {matched}"
            f"\nOf those, different home payouts: {different}"
            f"\nConflicting book/line groups skipped: {conflicts}")


def compare_practice():
    board = practice("ncaab")
    books = board[0]["bookmakers"]
    for key, point, price in (("example_c", -4.5, -105), ("example_d", -5.5, 100)):
        outcomes = [{"name": "Harbor", "price": price, "point": point},
                    {"name": "Summit", "price": -115, "point": -point}]
        books.append({"key": key, "markets": [{"key": "spreads", "outcomes": outcomes}]})
    return board


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("league", choices=LEAGUES)
    parser.add_argument("--region", choices=REGIONS,
                        help="One book region for odds (default us). Without --odds, print the path offline.")
    parser.add_argument("--compare", action="store_true",
                        help="NCAAB only. Count same-line spreads across book keys, offline unless --odds.")
    parser.add_argument("--event-id", help="Only count blocks for this exact event ID in the response.")
    parser.add_argument("--bookmaker", help="Only count blocks for this exact book key. Without an event ID, show matching fixtures.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--archive", action="store_true", help="One public summary request without a key")
    mode.add_argument("--odds", action="store_true", help="One metered request using PARLAY_API_KEY")
    args = parser.parse_args(argv)
    try:
        for value in (args.event_id, args.bookmaker):
            if value is not None:
                if args.archive or args.compare:
                    raise ValueError("Event and book filters require the standard board check.")
                if not label(value):
                    raise ValueError("Use a nonblank event ID or book key without surrounding spaces.")
        if args.compare and (args.league != "ncaab" or args.archive):
            raise ValueError("Use --compare with ncaab and no --archive.")
        if args.archive:
            result = coverage(fetch(args.league, True, args.region), args.league)
        elif args.odds:
            board = fetch(args.league, False, args.region)
            result = same_lines(board) if args.compare else count_board(board, args.league, args.event_id, args.bookmaker)
            if args.region:
                result = f"Requested region {args.region} | {result}"
        else:
            example = same_lines(compare_practice()) if args.compare else count_board(practice(args.league), args.league, args.event_id, args.bookmaker)
            result = "Fictional practice. " + example
            if args.region:
                result += "\nOffline preview (no request sent)\nGET " + request_path(args.league, False, args.region)
    except (OSError, http.client.HTTPException):
        print("Request failed. Result unknown. No retry.", file=sys.stderr)
        return 1
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
