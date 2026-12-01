---
layout: default
title: Rehearsing a sports broadcast
permalink: /broadcast-rehearsal/
description: "Rehearse an OBS ticker with fictional prices, test an eight-second operator cue, and see how the graphic handles an empty update."
---

# Rehearsing a sports broadcast

For crews preparing a sports-data graphic in OBS. The downloadable rehearsal uses fictional teams and prices.

## Run the ticker before the first live game

Download the rehearsal HTML, add it as a local Browser source and cue the scene. The fictional teams rotate even when the production machine is offline.

[Download the rehearsal file](https://github.com/JacobiusMakes/parlayapi-obs-overlay/releases/tag/rehearsal-v1.0)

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
