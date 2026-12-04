---
layout: default
title: Follow changes to sports data tools
permalink: /sports-data-reading-desk/
field_note_updated: "2026-12-04T01:54:00Z"
description: "Follow NBA client releases, R Weekly, ParlayAPI service changes and hands-on exercises in one feed reader. Try a basketball box-score check before importing."
---

# Follow changes to sports data tools

Your box-score script takes the first team row and labels it “home.” It works until the visitors appear first. The [nba_api 1.12.0 release notes](https://github.com/swar/nba_api/releases/tag/v1.12.0) explain a change that helps you catch that mistake. The package now includes `homeTeamId` and `awayTeamId` on its V3 box-score datasets.

Try it on this fictional team table. The game identifies team 17 as home and team 42 as away.

| Team ID | Points |
| --- | ---: |
| 42 | 108 |
| 17 | 101 |

The home team scored **101**. Match team ID 17 even when the rows arrive in the opposite order.

## Add the four feeds to your reader

<a href="{{ '/downloads/sports-data-feeds.opml' | relative_url }}" download="sports-data-feeds.opml">Download the sports data reading list (.opml)</a>. In your feed reader, choose **Import OPML** and select the file. It contains four subscriptions. To follow just one, paste its feed URL into your reader.

| Feed | What to look for |
| --- | --- |
| [nba_api releases](https://github.com/swar/nba_api/releases.atom) | Changes to the Python client, including the team identifiers used above. |
| [R Weekly](https://rweekly.org/atom.xml) | Community-selected R tutorials and packages. [Issue 49](https://rweekly.org/2026-W49.html) includes an exercise on which price an analyst could have known at decision time. |
| [ParlayAPI changelog](https://parlay-api.com/changelog.rss) | Service changes that can affect your client. The [December 1 entry](https://parlay-api.com/changelog#2026-12-01) distinguishes two HTTP 403 responses. |
| [ParlayAPI Field Notes]({{ '/field-notes.atom.xml' | relative_url }}) | Hands-on exercises for checking a game, a quote or a report. Start with the [six-message replay]({{ '/point-in-time-replay/' | relative_url }}). |

Inoreader users can follow its [OPML import instructions](https://www.inoreader.com/help/basic/feeds-sources/can-i-import-feeds-from-another-rss-reader). ParlayAPI maintains this list and publishes the last two feeds. R Weekly and nba_api choose their own content.

## Try a basketball request

[Open the public NBA moneyline sample](https://parlay-api.com/v1/try/basketball_nba/odds) to inspect up to five events without a key. Each returned event names the home and away teams. Match an outcome to its team before recording its price. If you need to run requests against your own allowance, [create a ParlayAPI account](https://parlay-api.com/signup?utm_source=field_notes&utm_medium=reading_list&utm_campaign=sports_data_reading_desk).
