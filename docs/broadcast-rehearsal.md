---
layout: default
title: Rehearsing a sports broadcast
permalink: /broadcast-rehearsal/
description: "Drag a 1920 × 1080 fictional sports ticker into OBS. Cue the Owls–Foxes matchup, watch the eight-second change and check that the prices clear your scorebug."
field_note_updated: "2026-12-03T23:38:22Z"
---

# Rehearsing a sports broadcast

The Harbor Owls are about to tip off. Put their fictional matchup over your rehearsal scene and check that the team names, prices and scorebug can all be read together.

## Run the ticker before the first live game

[Drag the fictional ticker into OBS](https://jacobiusmakes.github.io/parlayapi-notebooks/broadcast-assets/rehearsal.html?layer-name=Fictional%20sports%20ticker&layer-width=1920&layer-height=1080). Drop the link onto the scene preview. The link supplies the source name and a 1920 × 1080 canvas. If dragging is unavailable, add a **Browser** source, paste the link address into **URL**, and set the width to **1920** and height to **1080**.

To check the timing first, [preview the ticker on a dark background](https://jacobiusmakes.github.io/parlayapi-notebooks/broadcast-assets/rehearsal.html?bg=1) in a desktop browser. The OBS link keeps the background transparent. Once loaded, the three fictional matchups rotate locally without an odds request.

For an offline venue, [download rehearsal.html](https://github.com/JacobiusMakes/parlayapi-obs-overlay/releases/download/rehearsal-v1.0/rehearsal.html) ahead of time. In the Browser source properties select **Local file** and choose the download.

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
