---
layout: default
title: How long was Game 7 tied?
description: Follow the three goals in Florida’s 2024 Stanley Cup clincher and reconstruct how long Florida led, Edmonton led or the score was tied.
permalink: /nhl-game-seven-clock/
image:
  path: /hockey-assets/game-7-clock.png
  width: 1200
  height: 630
  alt: "Florida beat Edmonton 2–1. The game was tied for 32:54 and Florida led for 27:06."
field_note_updated: "2026-12-04T21:20:00Z"
---

# How long was Game 7 tied?

Sam Reinhart put Florida ahead with 4:49 left in the second period. That goal won the Panthers their first Stanley Cup. But which lasted longer in Game 7 against Edmonton on June 24, 2024: Florida’s lead or the tie?

<details><summary>Reveal the answer</summary><p>The teams were tied for <strong>32:54</strong>. Florida led for <strong>27:06</strong> across two stretches. Edmonton tied the game once and spent <strong>0:00</strong> ahead.</p></details>

## Follow the four stretches

The score lists Edmonton first. The third column counts only running game clock. Stoppages and intermissions add no seconds.

| Stretch | Score | Game clock spent at that score |
| --- | --- | ---: |
| Opening faceoff to Carter Verhaeghe’s goal at 4:27 of the first | 0–0 | 4:27 |
| Verhaeghe’s goal to Mattias Janmark’s answer at 6:44 of the first | 0–1 | 2:17 |
| Janmark’s goal to Reinhart’s winner at 15:11 of the second | 1–1 | 28:27 |
| Reinhart’s goal to the final horn | 1–2 | 24:49 |

![A 60-minute timeline of Game 7. The score was tied for 4:27, Florida led for 2:17, the game was tied for 28:27 and Florida led the last 24:49.]({{ '/hockey-assets/game-7-clock.png' | relative_url }})

[Download the timeline graphic (PNG)]({{ '/hockey-assets/game-7-clock.png' | relative_url }}) · [Download the four intervals in seconds (JSON)]({{ '/hockey-assets/game-7-intervals.json' | relative_url }})

## Reproduce the clock

Reinhart’s goal is listed at **15:11 elapsed** and **4:49 remaining** in the second period. Add the first 20 minutes to 15:11 and you get 35:11 elapsed in the game. Subtract that from the final horn at 60:00 and you get the last 24:49 of Florida’s lead.

With Python 3, run these commands in an empty directory. The [clock reconstruction script]({{ '/hockey-assets/game_clock.py' | relative_url }}) checks each scoring change against the running score and reconciles the final result. It accepts completed three-period regulation games.

```sh
curl -fSsL 'https://api-web.nhle.com/v1/gamecenter/2023030417/play-by-play' -o game-7.json &&
curl -fSsL 'https://jacobiusmakes.github.io/parlayapi-notebooks/hockey-assets/game_clock.py' -o game_clock.py &&
python3 game_clock.py game-7.json
```

Check the scoring times in the [NHL’s official play-by-play report](https://www.nhl.com/scores/htmlreports/20232024/PL030417.HTM) and the final score in the [NHL’s Game 7 recap](https://www.nhl.com/news/edmonton-oilers-florida-panthers-game-7-recap-june-24).

## Compare a current hockey quote

This historical record contains the game clock and score. For bookmaker prices, [open ParlayAPI’s public preview](https://parlay-api.com/try?utm_source=field_guides&utm_medium=hockey_lesson&utm_campaign=nhl_game7_clock) and choose **Hockey (NHL)**. Pick a team, bookmaker and money line. Record the price and any supplied market timestamp. A quote’s timestamp and the time remaining in a period answer different questions.

[What happened between checks?](../nhl-line-movement/) Replay five checks with a missing quote in the fictional hockey example.
