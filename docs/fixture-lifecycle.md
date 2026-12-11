---
layout: default
field_note_updated: "2026-12-05T11:37:51Z"
title: Baseball schedule changes for software tests
permalink: /fixture-lifecycle/
description: Download 50 fictional baseball fixtures and replay 20 schedule changes, including doubleheaders, postponements and games resumed the next day.
---

# One matchup, two games

Kiln Gate plays Quarry Bend twice on July 25. In the example schedule, the first game begins at 15:00 UTC and the second at 20:00 UTC. Join on the date and the two team names and your application merges the doubleheader into one game.

[Download all 50 fixtures as JSON]({{ "/downloads/baseball-fixtures.json" | relative_url }}) · [Download the Python generator]({{ "/downloads/make_baseball_fixtures.py" | relative_url }})

Open the JSON and search for `DH-019`. The two records share a doubleheader ID. `FIC-019` and `FIC-020` identify separate games, each with its own sequence of updates. A replay keyed by fixture ID should end with **two completed games** in this group.

## What could your app have known at 15:20?

Find `FIC-007`, originally scheduled for June 19 at 15:00 UTC. Its 14:20 update postpones first pitch and clears the scheduled start. At 15:20 the latest available state is still **postponed**, with a null start. The new schedule arrives at 15:30 and assigns June 20 at 15:00 UTC to the same fixture. Grouping events by their most recently advertised date would lose that history.

Save the JSON as `baseball-fixtures.json` and run this standard-library Python example beside it. Move the cutoff ten minutes later to see the revised schedule.

```python
import json
from pathlib import Path

fixtures = json.loads(Path("baseball-fixtures.json").read_text())["fixtures"]
game = next(f for f in fixtures if f["fixture_id"] == "FIC-007")
cutoff = "2040-06-19T15:20Z"
seen = [row for row in game["history"] if row["observed_at"] <= cutoff]
if seen:
    last = seen[-1]
    print(game["fixture_id"], last["state"], last["scheduled_start"])
```

## How to read the log

Each history starts with a listing. `sequence` orders observations within one fixture. `observed_at` is when the fictional desk received the change. `scheduled_start` holds the advertised start known then, or null when the start is unknown or cancelled. All times use the same fixed-width UTC format. The `first_pitch` observation marks the actual start in this model.

| History | What your test can check |
| --- | --- |
| Scheduled → postponed → scheduled | A new date keeps the fixture ID. A postponement clears the previous estimate. |
| Scheduled → delayed → playing | Play can begin after a delay with no revised estimate. Look for the first-pitch observation. |
| Playing → suspended → playing | A resumed game keeps its original first pitch, even after midnight. |
| Scheduled → cancelled | A cancelled fixture has no first pitch. |
| Playing or suspended → abandoned | The history ends without a completed game. |
| Playing → completed | A completed game has one first pitch and one final observation. |
| Move to a neutral field | The venue and neutral flag can change while both team roles stay fixed. |

## Generate a second dataset

With Python 3.9 or later, run the generator locally. Seed 41 reproduces the download. Changing the seed changes the fictional pairings and preserves all 20 scenario types.

```sh
python3 make_baseball_fixtures.py --seed 72 > baseball-fixtures-72.json
```

For a fixed test dependency, [download the version 1 ZIP](https://github.com/JacobiusMakes/parlayapi-notebooks/releases/download/baseball-fixtures-v1/baseball-fixtures-v1.zip). It includes the 203 observations, generator, tests and checksums. ParlayAPI publishes these fictional fixtures under the [MIT license](https://github.com/JacobiusMakes/parlayapi-notebooks/blob/2860f5f51f88e31e6dbd1f0fc4e99a1604a2883c/LICENSE).

All teams, venues, dates and histories are invented for this baseball scheduling model. The dataset contains no scores, odds or provider records. [Read the fixture checks on GitHub](https://github.com/JacobiusMakes/parlayapi-notebooks/blob/main/labs/fixture-lifecycle/test_lifecycle.py).

For your own data evaluation, [inspect a public MLB odds sample](https://parlay-api.com/v1/try/baseball_mlb/odds) to see which event identifiers and scheduled starts are present in that response. If you need account access for a particular fixture or market, [get a ParlayAPI key](https://parlay-api.com/signup?utm_source=github&utm_medium=field_guide&utm_campaign=baseball_fixture_lifecycle&utm_content=after_replay). Confirm the coverage and access terms for that request.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Dataset",
  "@id": "https://jacobiusmakes.github.io/parlayapi-notebooks/fixture-lifecycle/#dataset",
  "name": "Fictional baseball fixture histories for schedule-change tests",
  "description": "50 fictional baseball fixtures with 203 timestamped observations across 20 scheduling cases. Includes doubleheaders, unknown starts, postponements, neutral venues and overnight resumptions. All teams, venues and observations are invented.",
  "url": "https://jacobiusmakes.github.io/parlayapi-notebooks/fixture-lifecycle/",
  "version": "1",
  "identifier": "https://github.com/JacobiusMakes/parlayapi-notebooks/releases/tag/baseball-fixtures-v1",
  "creator": {
    "@type": "Organization",
    "name": "ParlayAPI",
    "url": "https://parlay-api.com"
  },
  "license": "https://github.com/JacobiusMakes/parlayapi-notebooks/blob/2860f5f51f88e31e6dbd1f0fc4e99a1604a2883c/LICENSE",
  "isAccessibleForFree": true,
  "distribution": [
    {
      "@type": "DataDownload",
      "name": "Fictional baseball fixtures",
      "encodingFormat": "application/json",
      "contentUrl": "https://jacobiusmakes.github.io/parlayapi-notebooks/downloads/baseball-fixtures.json"
    },
    {
      "@type": "DataDownload",
      "name": "Version 1 fixtures, generator and tests",
      "encodingFormat": "application/zip",
      "contentUrl": "https://github.com/JacobiusMakes/parlayapi-notebooks/releases/download/baseball-fixtures-v1/baseball-fixtures-v1.zip"
    }
  ]
}
</script>

For an example that crosses a UTC date boundary, [move a basketball tipoff in a private calendar]({{ '/fixture-calendar/' | relative_url }}). Compare the original, revised and cancelled game files by calendar UID.
