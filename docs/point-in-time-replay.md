---
layout: default
field_note_updated: "2026-12-04T10:13:00Z"
title: Replaying a decision
permalink: /point-in-time-replay/
description: "Replay six fictional quote messages in base R. Use receipt time to work out which price was available when an analyst made a decision."
image:
  path: /images/decision-clocks.png
  alt: "At 14:00:04 the known price was 1.90. The 2.10 update stamped 14:00:03 arrived at 14:00:06."
---

# Replaying a decision

For analysts rebuilding a past decision from a log. All six source messages in the replay are fictional.

## Would your backtest give the analyst 2.10 too soon?

At 14:00:04 the analyst had seen 1.90. The 2.10 update carried an earlier source timestamp but arrived two seconds later. Try the cutoff that separates those answers.

![At 14:00:04 the known price was 1.90. The 2.10 update stamped 14:00:03 arrived at 14:00:06.]({{ "/images/decision-clocks.png" | relative_url }})

[Replay 14:00:04 in R](https://github.com/JacobiusMakes/parlayapiR/tree/main/tutorials/point-in-time)

## The last message in the queue can be older

At 14:00:07 a late packet carries 1.85. A fresher source update already put the home price at 2.10. Run both selection rules on the same six messages and compare their answers.

[Compare the two rules](https://github.com/JacobiusMakes/parlayapiR/tree/main/tutorials/point-in-time)

## Ask the room what to print at 14:00:09

Give everyone the six-message log. Have them write down a price or a state before revealing the withdrawal. Then advance to 14:00:11 and see who can explain why a price returns.

[Open the six-message lesson](https://github.com/JacobiusMakes/parlayapiR/tree/main/tutorials/point-in-time)

## What should a replay do when two updates disagree?

Give two observations the same source timestamp and different prices. The test file includes this tie and checks that the result carries a conflict state and an unknown price.

[Inspect the replay tests](https://raw.githubusercontent.com/JacobiusMakes/parlayapiR/refs/heads/main/tutorials/point-in-time/test_replay.R)

## Try all six deadlines in your browser

Start before the first observation arrives. Move through the six cutoffs and write down the first moment you can use 2.10. Compare your answer with the receipt time in the log.

[Launch the replay from the tutorial](https://github.com/JacobiusMakes/parlayapiR/tree/main/tutorials/point-in-time)

## Can I calculate a parlay return from two historical singles?

In the fictional replay, both legs won. Their separate decimal prices multiply to 3.42, but the book accepted the ticket at 3.20. A $10 winning ticket returned $32 including stake. Another case moves the decision time five seconds before a quote reached the desk.

[Run the six ticket cases and inspect the missing prices](https://jacobiusmakes.github.io/awesome-sports-betting-data/historical-parlay-replay/).

## Replay a local CSV at a millisecond cutoff

[Download the base-R log reader](https://github.com/JacobiusMakes/parlayapiR/releases/download/decision-log-kit-v1.2/decision-log-kit.zip). In the kit’s separate fictional example, North receives the 2.10 update at 14:00:06.050 UTC. Run the two commands in the extracted directory. Watch only North’s Harbor Owls row. South’s price belongs to a different book.

```sh
Rscript replay-log.R example-log.csv 2026-10-01T14:00:06.049Z
Rscript replay-log.R example-log.csv 2026-10-01T14:00:06.050Z
```

The first snapshot shows 1.90. The second shows 2.10. The [CSV format guide](https://github.com/JacobiusMakes/parlayapiR/blob/main/tutorials/point-in-time/log-guide.md) explains how to repeat the check on your own log and interpret a withdrawal or conflict.

To try one real observation, use **Start with one NBA preview** in the kit’s README. The capture makes one public request. The adapter uses the market update and your local receipt time to produce one replay row. Run the reader at receipt and one millisecond earlier to see when that row becomes available. [Follow the R example](https://github.com/JacobiusMakes/parlayapiR/tree/main/tutorials/point-in-time#replay-the-exact-moment-your-sample-arrived).

Ready to record updates from your own account? [Create a ParlayAPI account](https://parlay-api.com/signup?utm_source=github&utm_medium=field_guide&utm_campaign=point-in-time-replay).

[Follow future exercises and changes in your feed reader]({{ "/sports-data-reading-desk/" | relative_url }}).

[All field guides](https://jacobiusmakes.github.io/parlayapi-notebooks/)
