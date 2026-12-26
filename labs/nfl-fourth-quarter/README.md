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

## Compare eleven seasons

From the repository root, run the two comparisons on the included data without an account, packages or network access.

```sh
python3 labs/nfl-fourth-quarter/decade.py docs/nfl-score-assets/2015-2025.csv
```

The last row for the eight-point cutoff shows 37 games entering and 28 leaving the close group in 2025. The ten preceding seasons supply every comparison rate. A game contributes the earlier change rate at its own absolute third-quarter margin, with gaps of 17+ pooled. The cutoff includes ties. Each final includes overtime. These are two snapshots, so an intervening rally can disappear from the count.

For a separate win benchmark, take the [home win probability](https://github.com/nflverse/nflreadr/blob/main/data-raw/dictionary_pbp.csv) on the end-of-third marker. Use `home_wp` for a trailing home team or `1 - home_wp` for a trailing visitor. Sum over all teams trailing by more than the cutoff. A final tie contributes zero actual wins. This is a retrospective comparison using the published model values. We cannot establish what probability a viewer saw in real time or which seasons informed the underlying model. The margin-only rate ignores field position, possession and team strength.

To rebuild the score file, use a new working directory for the inputs. The downloads total about 200 MB. This Bash example stops if a download fails.

```bash
(
  set -e
  mkdir nfl-inputs
  curl -fsSL 'https://raw.githubusercontent.com/nflverse/nfldata/c92af976af649938a4f90ba0523ab6a65106841d/data/games.csv' -o nfl-inputs/games.csv
  for year in {2015..2025}; do
    curl -fsSL "https://github.com/nflverse/nflverse-data/releases/download/pbp/play_by_play_${year}.csv.gz" -o "nfl-inputs/${year}.csv.gz"
  done
  python3 labs/nfl-fourth-quarter/decade.py build nfl-inputs rebuilt.csv
  cmp rebuilt.csv docs/nfl-score-assets/2015-2025.csv
)
```

The extractor reconciles the Raiders (OAK/LV), Chargers (SD/LAC) and Rams (STL/LA) franchise codes, checks one period marker per game, and checks both final scores against the schedule. One 2017 marker has a time suffix. The schedule contains 271 completed regular-season games in 2022. If a release changes, compare the [input hashes](inputs.sha256) before interpreting different results. The derived CSV is covered by the same nflverse attribution and CC BY 4.0 license above.
