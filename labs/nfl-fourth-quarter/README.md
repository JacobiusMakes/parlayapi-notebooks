# 2025 NFL third-quarter and final scores

Each row joins one regular-season game in Lee Sharpe’s nflverse schedule to its end-of-third-quarter play-by-play record. Scores are in away, home order. The final includes overtime when played. The `overtime` column uses 1 for games that went to overtime and 0 otherwise.

[Filter the games in your browser](https://jacobiusmakes.github.io/parlayapi-notebooks/nfl-fourth-quarter/) or [download the CSV](../../docs/nfl-score-assets/2025-quarter-and-final.csv).

Run from the repository root with Python 3.9 or later.

```sh
curl --fail --location --output games.csv 'https://raw.githubusercontent.com/nflverse/nfldata/c92af976af649938a4f90ba0523ab6a65106841d/data/games.csv' &&
curl --fail --location --output plays.csv.gz 'https://github.com/nflverse/nflverse-data/releases/download/pbp/play_by_play_2025.csv.gz' &&
python3 labs/nfl-fourth-quarter/build.py games.csv plays.csv.gz reproduced.csv &&
cmp reproduced.csv docs/nfl-score-assets/2025-quarter-and-final.csv
```

The extractor requires 272 distinct 2025 regular-season games, one unambiguous quarter-end marker per game, matching team identities and agreement between the last play-by-play score and the schedule final. The nflverse play-by-play release can be revised. The compressed file used for this snapshot had SHA-256 `c5d8ea60b5b9163a6db133a0a7a868fb4a325cda03a22e9e1cf620a6868ac280`.

ParlayAPI selected, joined and renamed fields from nflverse play-by-play and schedule data maintained by Lee Sharpe. The derived CSV retains the CC BY 4.0 data license. [Play-by-play source](https://github.com/nflverse/nflverse-data/releases/tag/pbp) · [Schedule source](https://github.com/nflverse/nfldata) · [nflverse licensing](https://github.com/nflverse/nflverse-data/blob/main/LICENSE.md) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

To recreate the editor scorecard, install Pillow and pass paths to a regular and a bold TrueType font.

```sh
python3 labs/nfl-fourth-quarter/scorecard.py docs/nfl-score-assets/2025-quarter-and-final.csv scorecard.png "$REGULAR_FONT" "$BOLD_FONT"
```
