---
layout: default
field_note_updated: "2026-12-11T15:52:00Z"
title: One basketball game, three calendar files
permalink: /fixture-calendar/
description: Move a fictional basketball tipoff across midnight UTC, then cancel it. Download the three calendar revisions or export your own fixture locally with Python.
---

# One basketball game, three calendar files

The Harbor Pilots are visiting the Lake City Breakers in a fictional women’s basketball league. Tipoff moves from 6:30 to 7:15 on Saturday evening in New York. A schedule grouped by UTC date now puts the game on **Sunday**. Should your calendar show a second game?

[纽约周五晚上的比赛，北京周几看？]({{ "/zh/nba-time/" | relative_url }}) Switch the same tipoff between New York, Beijing and UTC in this Chinese-language exercise.

**Keep one entry.** The desk has confirmed it is the same fixture. The three files below share one calendar UID. Each carries its own revision number and observation time.

| Desk update | New York tipoff | Scheduled start in UTC | Calendar file |
| --- | --- | --- | --- |
| 0 · Scheduled | Sat Feb 27, 6:30 pm | Feb 27, 2027 at 23:30 | [Original tipoff (.ics)]({{ '/calendar-kit/scheduled.ics' | relative_url }}) |
| 1 · Moved | Sat Feb 27, 7:15 pm | Feb 28, 2027 at 00:15 | [Revised tipoff (.ics)]({{ '/calendar-kit/revised.ics' | relative_url }}) |
| 2 · Cancelled | Last scheduled for 7:15 pm | Feb 28 at 00:15, marked cancelled | [Cancellation (.ics)]({{ '/calendar-kit/cancelled.ics' | relative_url }}) |

Open a file as text to compare its `UID`, `SEQUENCE`, `DTSTART` and `STATUS`. To try importing, use an empty test calendar. Manual file import varies by app. Check whether it updates the entry, adds a copy or ignores the cancellation. These downloads are individual snapshots, so later changes require another export.

## Export a revision on your computer

[Download the calendar kit (.zip)]({{ '/calendar-kit/fixture-calendar.zip' | relative_url }}). Unzip it, open a terminal in that folder and run this command with Python 3.9 or later. It reads the included JSON and writes a new file in the same folder.

```sh
python3 export_fixture.py demo-history.json 1 my-revised-tipoff.ics
```

Open `my-revised-tipoff.ics` as text. Find `SEQUENCE:1` and `DTSTART:20270228T001500Z`. Try sequence 2 with a new output filename. The start stays at the last scheduled tipoff and the status becomes `CANCELLED`. The exporter uses local files, needs no packages and leaves an existing output file intact.

## Use a schedule you maintain

1. Start with the [example history]({{ '/calendar-kit/demo-history.json' | relative_url }}). For a new fixture, generate a fresh UID with `python3 -c "import uuid; print(uuid.uuid4())"`. Keep that UID for every verified update. Give a rematch its own UID.
2. Copy the two team names and the reported ISO start from your own event record. The API documents `id`, `canonical_event_id`, `home_team`, `away_team` and `commence_time`. Its documented canonical ID includes the date, so a cross-date move needs a separate identity check. Record the desk’s revision number, observation time and status yourself. [Event fields](https://parlay-api.com/docs#events)
3. If the start is missing or unreported, hold the export until you can establish it. If the fixture disappears from a response, investigate. Mark a cancellation only when your schedule source confirms one. The exporter uses the previous scheduled start to identify the calendar time of a cancellation.
4. Keep your actual fixture files in a private calendar and folder. The `CLASS:PRIVATE` field describes the event. Your calendar’s sharing settings still control who can see it. [iCalendar event specification](https://www.rfc-editor.org/rfc/rfc5545#section-3.6.1)

Working with your own fixtures? [Create a ParlayAPI research account](https://parlay-api.com/signup?utm_source=github&utm_medium=field_guide&utm_campaign=fixture_calendar&utm_content=revision_export). For a second identity test, [try the baseball doubleheader]({{ '/fixture-lifecycle/' | relative_url }}).
