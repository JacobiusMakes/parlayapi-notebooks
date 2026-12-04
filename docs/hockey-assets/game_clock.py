"""Print time spent tied or leading from a completed NHL regulation game's play-by-play JSON."""
import json
import re
import sys
from pathlib import Path


def clock_seconds(clock):
    if not isinstance(clock, str) or not re.fullmatch(r"(?:[01][0-9]:[0-5][0-9]|20:00)", clock):
        raise ValueError("Expected a regulation-period clock between 00:00 and 20:00.")
    minutes, seconds = map(int, clock.split(":"))
    return 60 * minutes + seconds


def summarize(game):
    final = game["periodDescriptor"]
    if game["gameState"] not in {"OFF", "FINAL"} or final["number"] != 3 or final["periodType"] != "REG":
        raise ValueError("Select a completed, three-period regulation game.")
    away, home = game["awayTeam"], game["homeTeam"]
    teams = [away, home]
    names = [team["abbrev"] for team in teams]
    ids = [team["id"] for team in teams]
    if names[0] == names[1] or ids[0] == ids[1]:
        raise ValueError("The home and away teams must differ.")
    goals = []
    ended = False
    for play in game["plays"]:
        period = play["periodDescriptor"]["number"]
        if play["typeDescKey"] == "game-end" and period == 3 and play.get("timeInPeriod") == "20:00":
            ended = True
        if play["typeDescKey"] != "goal":
            continue
        if period not in (1, 2, 3) or play["periodDescriptor"]["periodType"] != "REG":
            raise ValueError("Unexpected scoring period.")
        elapsed = clock_seconds(play["timeInPeriod"])
        if elapsed + clock_seconds(play["timeRemaining"]) != 1200:
            raise ValueError("Elapsed and remaining clocks disagree.")
        goals.append((1200 * (period - 1) + elapsed, play["sortOrder"], play["details"]))
    if not ended:
        raise ValueError("The final regulation horn is missing.")

    score = [0, 0]
    prior = 0
    intervals = []
    totals = {"tied": 0, names[0]: 0, names[1]: 0}
    def record(end):
        leader = "tied"
        if score[0] > score[1]:
            leader = names[0]
        elif score[1] > score[0]:
            leader = names[1]
        intervals.append({"from_s": prior, "to_s": end, "away_goals": score[0],
                          "home_goals": score[1], "leader": leader, "seconds": end - prior})
        totals[leader] += end - prior

    for end, _, detail in sorted(goals, key=lambda item: item[:2]):
        record(end)
        score[ids.index(detail["eventOwnerTeamId"])] += 1
        if score != [detail["awayScore"], detail["homeScore"]]:
            raise ValueError("A scoring play disagrees with the running score.")
        prior = end
    if score != [away["score"], home["score"]] or score[0] == score[1]:
        raise ValueError("The regulation score does not match the final result.")
    record(3600)
    return {"game_id": game["id"], "away": names[0], "home": names[1],
            "final_goals": score, "intervals": intervals, "seconds_by_leader": totals}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 game_clock.py play-by-play.json")
    try:
        result = summarize(json.loads(Path(sys.argv[1]).read_text()))
    except (OSError, TypeError, ValueError, KeyError) as error:
        raise SystemExit(f"Could not reconstruct the regulation game: {error}") from None
    print(json.dumps(result, indent=2))
