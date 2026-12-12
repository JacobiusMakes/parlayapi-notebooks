---
layout: default
field_note_updated: "2026-12-05T20:07:27Z"
title: Replaying a decision
permalink: /point-in-time-replay/
description: "Replay a delayed basketball quote, then change a two-book age limit in a downloadable spreadsheet to see which of twelve decisions qualify."
image:
  path: /images/decision-clocks.png
  alt: "At 14:00:04 the known price was 1.90. The 2.10 update stamped 14:00:03 arrived at 14:00:06."
---

# Replaying a decision

For analysts rebuilding a past decision from a log. All six source messages in the replay are fictional.

[Try a real pregame deadline]({{ "/forecast-cutoff/" | relative_url }}). See how many NBA, NFL and MLB forecasts were saved at least 30 minutes before the listed start.

## Would your backtest give the analyst 2.10 too soon?

At 14:00:04 the analyst had seen 1.90. The 2.10 update carried an earlier source timestamp but arrived two seconds later. Try the cutoff that separates those answers.

![At 14:00:04 the known price was 1.90. The 2.10 update stamped 14:00:03 arrived at 14:00:06.]({{ "/images/decision-clocks.png" | relative_url }})

[Replay 14:00:04 in R](https://github.com/JacobiusMakes/parlayapiR/tree/main/tutorials/point-in-time)

## When could you publish a two-book comparison?

In a separate fictional basketball log, South offered **1.95** on the Harbor Owls to win at 14:00:05 UTC. North’s eligible price was **1.90**. At 14:00:07, North had the higher price at **2.10**. A four-second age limit allowed those two comparisons across twelve one-second deadlines.

[Download the editable decision-window workbook]({{ "/downloads/two-book-decision-window.xlsx" | relative_url }}). Set the amber cell **B4** to **3,999 ms**, then **4,000 ms**. Both comparisons appear at the second setting because North’s source update is exactly four seconds old at each deadline. At **5,000 ms**, four decisions qualify. The **Snapshots** sheet shows each book’s source age and North’s withdrawal.

[Open the browser report or download the base R project](https://jacobiusmakes.github.io/parlayapiR/two-book-window/) to repeat the comparison on your own timestamped log.

## The last message in the queue can be older

At 14:00:07 a late packet carries 1.85. A fresher source update already put the home price at 2.10. Run both selection rules on the same six messages and compare their answers.

[Compare the two rules](https://github.com/JacobiusMakes/parlayapiR/tree/main/tutorials/point-in-time)

## Ask the room what to print at 14:00:09

Give everyone the six-message log. Have them write down a price or a state before revealing the withdrawal. Then advance to 14:00:11 and see who can explain why a price returns.

[Open the six-message lesson](https://github.com/JacobiusMakes/parlayapiR/tree/main/tutorials/point-in-time)

## What should a replay do when two updates disagree?

Give two observations the same source timestamp and different prices. The test file includes this tie and checks that the result carries a conflict state and an unknown price.

[Inspect the replay tests](https://raw.githubusercontent.com/JacobiusMakes/parlayapiR/refs/heads/main/tutorials/point-in-time/test_replay.R)

<span id="try-all-six-deadlines-in-your-browser"></span>

## Compare eight decision times

At 14:00:08 the source stamped its withdrawal. For one more second, the analyst’s screen still showed 2.10. At 14:00:10 the reverse happened. The source had issued a new price while the analyst still saw a withdrawal.

![Timeline of the fictional home moneyline. Three decision times where the answers differ are listed below.]({{ "/images/replay-clock-timeline.png" | relative_url }})

| Decision time (UTC) | Received by the analyst | Source clock alone |
| --- | --- | --- |
| 14:00:04 | 1.90 | 2.10 |
| 14:00:08 | 2.10 | Withdrawn |
| 14:00:10 | Withdrawn | 1.97 |

[Run the eight-cutoff exercise in your browser][two-clocks]. R and Shiny load on first use. For a slide or handout, [download the timeline (PNG)]({{ "/images/replay-clock-timeline.png" | relative_url }}).

[two-clocks]: https://shinylive.io/r/app/#code=NobwRAdghgtgpmAXGKAHVA6ASmANGAYwHsIAXOMpMAGwEsAjAJykYE8AKAZwAtaJWAlAB0InIgFdGBOOyFhGcVNSitsc3AAJqRAlGoaAvBoAqWAKoBRYRBHaA5hoA8AWg1wAHrCVwA%2BvfbW4rROrgBm1EEAJgAKUHYyIhoapHGcACQwUHxcpKzUcIYacpnuzgDutJGk3IgALAAcCjAA3JmMdnyIAExNGlDipETNqFCRkXx2iAAMGgCMTeqJSRrcs7JgAOq8BNwaAI7iROQro32MjLQAbnCRAPxyArhLSajrAIIaobQEpLQkehp6FBOABrOCkIHUfR2WAFbjAjScWjufaHY7wTicOJwTgYDTRb4gvoaSJwAi0JEkZK0eDJIgaYgwEYKZLcOFEWmoC7SVkFKDQaisTikE6RDQKaRXG4aCrVXkaLnfPmAqAEEHkYUyiTUMXApF2CAacRIiAOMSSHm-DEpJmcPraCBwDAPJ6G5bMcZEABCA0GonWnDJJEi6iKYAAImSKX9DVaCuwzMYAMLCPDPZYZzNJHZEJV2oyB0gAOVhnHYBHYU00tU0ADZNAB2TT1TQATk0syrc1mj3TWf7A8HL2B5Cm61mtWmU0QoYrcimU1D89qS7AU1rq6mDc39U3rdXnYPsweAl7bqHmcD%2BR%2B0qMNY0fDojsKpksZ4zKTs6XGl3YAAMWFoKBnDoa4-0KORUCIOhyFDACLmAqBBhgb5wKMORSEYcQ4EWc9lnCKIsCIMpZDwjNiAiGAIHYesVi6dYsDJOApTFehWHlfk9CFUgXQVHJGBIOx2HIdxSAAeQGVABnWflODKOBGFDR8%2BAKIxXysU9337CjxComjNG4ei5AAZQkKQCgIbQ1XtEgcLAR4%2BOFATTWEjxxMk6S5HNcyfFk%2BTFLwB8ICfVSTHMDTTz7DRrAzLSXlc0SJNIKTSHWDwlE434SCU4KVJfcLT1dDNuAAZnWABZHEsXiO0JWY65WPY6oClJclKVjGk7Li5JUjSH8cjyUK5CIa5GHCYjnHcRB%2BkGVooFKCoqhqTspgAUlDAT8gg%2BQ4A6bK0zIgd4KAkCoHoOBqDQsNGMlBrUSOAoMWqnFQxSeg%2BFJFF0LXXCLySN78iSlKZPOK49E4E8iuWV45GMNhWQpGVaDlfk%2Bh%2BcQARheA8V%2BzMoHWABJURUDJEVmoVcR6DoAgNCLL0Pi5OBLloOAylxrNuAUUJtu4Uhks4RAAHpBeZZRWGcNBaAwRlBcw1hbgGGAfG86QDB4Pg8ilAAyRWfHgcZdIMRgfFIAYiAQ6gddIJXdCZLIDSNnxLJ0EEnY5ZkKX2qGsxSdpwW2nwqf5EENou7aICIIgScdRgNAjrmFIUALuqSOQ%2BggMUJXNsUyjZQ1WDMhk6AoEU6qlO1yYUTgoNEJ0TDZDQ2jBMnOuFLwgvlKua8DB87SgRFFBYJCCiIehA0YS4kJjZ17KWaxrHH0aQk%2BcQIB%2BGN2D4FLNAkZKBk0QNMRjAQNBAJYCDN0JuZccU4FVX5rnYDwvHyZXfdSk%2BAGo%2BlxPhyHiRgm8IApTSIGYgGdIpunGNXMWPgDgPWXqEVe68SDsAEmUE%2BZ88JyWRjsNBxFQEpHIN7ZY8DyBigLIqMgoR1irQwF0bmrUaR6A2gQxU0gU5GlrhQbaRZ6RkIKKwcE7Nliym4JEZgZRDTfQ2MjcRkibAHSzOA8I3wRTfSTCQVR69TSNyqtiCGYB0wxQ0AAXyWLvEBfkFLLwUBnBSxg3LsGgRlVgcC0QyAEb5VK9hNByG4ByOymgL6DCvgETSFiPKkFAWZaQvlRD%2BVsRQUkjBHGiWcRSVx7iHrsC8UhdgviwwBPgLOS%2BNCHLO2st9cQqBIjDxDPZSBSRLEDDSOlZQ0AsqGhvnYlJaTUpYIzDg0geCt6tLAcGEhqcfpgG2sYBu9gGQkBSHwO0yhyCxwEbiWmtlRRnAuHdXOPDqiIyYe1GUCJMikhnlMsMK5ZnfXmQULoGBOxGlqcPC5doCAKHqX0EUE4pzTBKniAmIoWAHJxMkMo9IJkZz7qEDZCM7RnOniI6ZG4HlhieRoF5byal1OOBC8ubhPA-EFP8%2BUISiBX3TmKRGEcyhuDoB0KmTp0Vhm3FiuQHxSRi2lLMDA9QACsejMTYg0AAK2NOC0GDVQWkDtCrAoBLPmI2gik1kqNyZ4pmKq8gNyopyF3NysAOLlWIhtCTXUSNqgSKgGUAESE5iTgXNMeoeIcWcUFJqYUtAoSIgdbi15eqyD%2BvlE9CVxK7q7LhWKdZClDWHTkPuU15rYkFDERI1m8oBF4iTBC1gExg1vNCObR1jAc7anpRAa4ZB059Env6s6W12HsqUZmOQh400NwtW3Jk0p%2B6OiZYK1sDZ7pEoBa66cnZPUN29dxS1-r9BYiZf3LNkiASr1%2BPoQFbrZiCo5V248PaCgWopJwbCNrh0Tr5Iimx5MN0Or0DPYxSxTEmJadE6N4Mkn2NSS2mQgz3TETtDfewwB7BpDLndRwRhqVhIcgAXXTISqAGBQjMHgOwYyF1SYxkKOg9ITk74wFuYOMwHzyGFDLYwTIqUiNpH1TcPxYBVoAAlECrXKlx4yr0ABe21ExJhdFFQcN16q3k%2BObej%2BCyjpBgyxsMHGuM8dWnxwKpBBPfWE6Jw6g5jJENCoxtuxD8TcmM6BtIbaTGmM0OMDoirChdE0NAbagAUAgeCIcxoheD8DeOgdgQQD4KVGtYPAYBcgkyoCJUgYA7PgGgPAKgChXHYAi%2BA8glBkAAGINAfBI7AB8pIw1fChbsr4olJBwE0PQSOIJMhgkYJoJu4JNAkwuEQXUGcB7Xi6c6CAeW3gBtHovKeJA7R8GRaSl%2BfIWR8DreQz1rczgFGEwN5%2BTJX5t0YCKG%2BSC15dICD-DA0QxLGQJgADR%2BOsLoUwui1mcJ2ZwUxZguqBQuATQnkxeZsI6TwW3fCLP28go7mClikBmDfTb3g34sA-ksNDGGsMJGwZhUjhQ5xgGKUEsMz7WCrhx4TwJxOSmBX8ST%2ByJDmMUOSDMb%2BFZZiaBcxoEqzPmwdimN1RTtPIcaAZ%2BwFnbONC0SbBods3ZuqmdCljgRDTWNy9XIr8nYBlesafVIpXHiGndTbZj9go6uyCvqF2XVHYhXCs0EWN4PhfnUB8ObsdUvMITE4G8TgAAxe%2B5t8waA928AAMsZCwc9vMiBEHkvbYRQcb0KYVsjDIynBKskSeD6weerhpyeU%2B58U-L3ozsDALAhKVJBCY4UUdaChAjqlCkGAkeYdhAUogdhOFZj0NQcsAZ0ewEz1Rm4q4M8q%2Bl6uNtDwNCrT4KtOOpZm%2Bt7b5mOvOwh43kAfHhy%2BRTTVH4qRk%2BBgjCzAD5oAAhHX6AO-YAOQgPx5fa%2Be8wAXxmPgbILiKvLEnsMZ2LvXZ4lTrQFA7Bt8ENQg98D8j9e4MM%2BBkYZBgDH9lhn8FJkYywoMadWMv8rsfheIEDX9kCW9oMmIWI0DzsMDf84CkgO9N5cQvgIBoC58mN%2B9IhCp7RO869qDaCoMedCoxM8YoQ6CecNAAA%2BIwFAhghyY-fkVga3Og9fcjHgzva-W-aQ%2B-JgigqDaXCfKfBkdYNXMMDXRRLg-TRfXECAXSRAisKDGzExOXZeNQozQwb6ZXJYCvVAKvGvdgCg1gqA8gOgttYAOXJDE%2BLWLQPA3w-wwQuYMg5gygjAc-CwizYAY-fwiJP7JIEERlbpVwCDWw35GAewy1HIjQIIiDYAUvJDJDJweDD-ezASVAQof3IPCwFDN0KucQagKPEkJCdDRvbDePQoePYJMpTHD-dQ6pbhRRWQv6ZYGnQoYEU7Ygn-dga3W3O%2Be3HeC4DoaRMMWYMdKYF7WYPYr7HTH7KnbgyYl4CzQoJYu3B3fI13d3L3H4H3OowPYPExKvDQdgY-CAdBdgNI4iCAU8W%2BU2RgaiFoto6wJYME6JaYm%2BEoX49I%2BgwlG4ExBNTUG%2BP4qRYADEiAREv5ffW%2BS9No3E8hTQaoqOZ4hopopIaXMDVwVeWgA4GQVE0gEo7vYeUfCzB4AIpYd49gb44iHIYeTgE%2BAQuYAPcHPCKEwhT5G%2BOQFRamX-dMBQYE0EnEVo0gWzSEtUok9Qm%2BGk6U2CZo7U6JPXPUozdIMfI0wkniCAHzEQXkzgIUGI7omQUAjQKYcUnPN0YHVwGHV%2BfwExVLMWGwtAJQDgCsLse8UXNsDsHsTQA7FBaiYUr0jMSPOfVjInQKP03wHbD%2BfnREWzExKhVKSIIgaWCgxgd6DOTQIMlQBydBGI0sCk14sPCACLKLBAZAWLeLJDIAA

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
