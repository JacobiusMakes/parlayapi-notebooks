---
layout: default
title: Rehearsing a sports broadcast
permalink: /broadcast-rehearsal/
description: "Rehearse a two-point basket corrected to three in OBS. Step through the five cues, print the operator sheet or check the eight-second ticker in a landscape or portrait scene."
field_note_updated: "2026-12-04T11:15:00Z"
---

# Rehearsing a sports broadcast

The Harbor Owls are about to tip off. Put their fictional matchup over your rehearsal scene and check that the team names, prices and scorebug can all be read together.

[Call the basketball scoring review](#call-a-shot-under-review) to practice holding the on-screen score until a ruling arrives.

## Run the ticker before the first live game

[Drag the fictional ticker into OBS](https://jacobiusmakes.github.io/parlayapi-notebooks/broadcast-assets/rehearsal.html?layer-name=Fictional%20sports%20ticker&layer-width=1920&layer-height=1080). Drop the link onto the scene preview. The link supplies the source name and a 1920 × 1080 canvas. If dragging is unavailable, add a **Browser** source, paste the link address into **URL**, and set the width to **1920** and height to **1080**.

To check the timing first, [preview the ticker on a dark background](https://jacobiusmakes.github.io/parlayapi-notebooks/broadcast-assets/rehearsal.html?bg=1) in a desktop browser. The OBS link keeps the background transparent. Once loaded, the three fictional matchups rotate locally without an odds request.

For an offline venue, [download rehearsal.html](https://github.com/JacobiusMakes/parlayapi-obs-overlay/releases/download/rehearsal-v1.0/rehearsal.html) ahead of time. In the Browser source properties select **Local file** and choose the download.

## Rehearse a vertical scene

For a 9:16 clip, [drag the portrait ticker into OBS](https://jacobiusmakes.github.io/parlayapi-notebooks/broadcast-assets/portrait-rehearsal.html?layer-name=Portrait%20sports%20rehearsal&layer-width=1080&layer-height=1920). Use a **1080 × 1920** scene and Browser source. If you add the source manually, paste the link into its URL field and enter the same dimensions.

[Preview the portrait layout](https://jacobiusmakes.github.io/parlayapi-notebooks/broadcast-assets/portrait-rehearsal.html?bg=1) or [download the offline file](https://github.com/JacobiusMakes/parlayapi-obs-overlay/releases/download/portrait-rehearsal-v1/portrait-rehearsal.html). With captions and player controls visible on your phone, read both teams, both prices and the fictional-data label. The card sits left of the reaction rail and leaves the bottom quarter open. Check each app you plan to publish to.

## Call a shot under review

Harbor leads Valley 61–60 with eight seconds left. Valley scores and the official signals two. Five seconds remain when the crew checks whether the shooter was behind the arc.

Click the score graphic once for each call. When the review begins, read back the clock and both scores. After the ruling, check how many points you added. Left Arrow goes back one cue and Home restarts.

<iframe title="Interactive score review in a fictional women's college basketball game" src="{{ '/broadcast-assets/score-review.html' | relative_url }}?preview=1" loading="lazy" style="width:100%;max-width:660px;height:245px;border:1px solid #c5c2ba;background:#ece9e2" sandbox="allow-scripts"></iframe>

| Call | Clock | Harbor | Valley |
| --- | ---: | ---: | ---: |
| Basket counted for two | 0:05 | 61 | 62 |
| Under official review | 0:05 | 61 | 62 |
| Corrected to three | 0:05 | 61 | 63 |
| Final | 0:00 | 61 | 63 |

For a production rehearsal, [download the single-file scorebug](https://github.com/JacobiusMakes/parlayapi-obs-overlay/releases/download/score-review-v1/score-review.html). Add it as a local **Browser** source in OBS and choose **Interact** to move to the next cue. The landscape and portrait layouts use the same offline file. [Print the one-page cue sheet](https://github.com/JacobiusMakes/parlayapi-obs-overlay/releases/download/score-review-v1/score-review-cues.pdf) or [read the setup instructions](https://github.com/JacobiusMakes/parlayapi-obs-overlay/blob/main/SCORE-REVIEW.md).

If your next step is connecting a scoreboard to event data, [inspect a play-by-play example](https://parlay-api.com/live-odds-api?utm_source=github_pages&utm_medium=operator_guide&utm_campaign=obs_score_review#sample-heading). The five cues above are a scripted rehearsal.

## Give the operator an eight-second cue

Start on the Harbor Owls and Valley Foxes. After eight seconds, look for the Kites and Lynx. That change gives the director and operator a shared visual cue for the rehearsal.

[Run the scene change](https://github.com/JacobiusMakes/parlayapi-obs-overlay#rehearse-a-scene-offline)

## Will the lower third cover your scorebug?

Place the transparent rehearsal source over your actual scene at 1920 × 1080. Let two fictional matchups rotate while you adjust the position against the rest of the graphic.

[Set up the transparent lower third](https://github.com/JacobiusMakes/parlayapi-obs-overlay#rehearse-a-scene-offline)

## What should the ticker show after an empty response?

In the feed preview, a successful empty response clears the board. A failed refresh with prices already on screen keeps them visible with a cached-status label. Use both cases in the operator handoff.

[Read the ticker’s refresh behavior](https://github.com/JacobiusMakes/parlayapi-obs-overlay#what-the-feed-preview-shows)

## Give the backup operator the same rehearsal file

Save rehearsal.html with the show files. Have the backup operator open it locally and read back the first matchup and the fictional-data label before taking over the scene.

[Get the offline handoff file](https://github.com/JacobiusMakes/parlayapi-obs-overlay/releases/tag/rehearsal-v1.0)

Evaluating a feed for your own production? [Create a ParlayAPI account](https://parlay-api.com/signup?utm_source=github&utm_medium=field_guide&utm_campaign=broadcast-rehearsal).

[All six field guides](https://jacobiusmakes.github.io/parlayapi-notebooks/)
