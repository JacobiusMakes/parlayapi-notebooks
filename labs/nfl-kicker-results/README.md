# 2025 NFL extra points by kicker and game

[Search the bilingual guide](https://jacobiusmakes.github.io/parlayapi-notebooks/nfl-kicker-extra-points/) or [download the CSV](../../docs/nfl-kicker-data/2025-regular-season.csv).

The unit is one player, team and regular-season game with a recorded kick for an extra point. The player ID is nflverse’s GSIS player identifier. The game date uses the nflverse game date. In every row, attempts equal made plus missed plus blocked. Here `missed` excludes blocked kicks. No row is created for a player with zero attempts, an unresolved identity, a nullified kick or a two-point try.

## Reproduce

Use Python 3.9 or newer. From the repository root, download the two nflverse releases and compare the generated files.

```sh
curl -fL https://github.com/nflverse/nflverse-data/releases/download/stats_player/stats_player_week_2025.csv.gz -o weekly.csv.gz &&
curl -fL https://github.com/nflverse/nflverse-data/releases/download/pbp/play_by_play_2025.csv.gz -o plays.csv.gz &&
python3 labs/nfl-kicker-results/build.py weekly.csv.gz plays.csv.gz results.csv table.html &&
cmp results.csv docs/nfl-kicker-data/2025-regular-season.csv &&
cmp table.html docs/_includes/nfl-kicker-games.html
```

The public upstream files can be revised. The compressed SHA-256 hashes used for this edition are:

| Asset | SHA-256 |
| --- | --- |
| Weekly player stats | `ad847cdaa9bccb89b70116ab0174bf57c6f75abc1268885009e106ca98955b76` |
| Play-by-play | `c5d8ea60b5b9163a6db133a0a7a868fb4a325cda03a22e9e1cf620a6868ac280` |

The build inspects all 272 game IDs, groups 1,262 credited plays by game ID, kicking team and kicker ID, and matches each group to the corresponding weekly row. All four count fields agree for all 495 rows. The releases come from the same nflverse ecosystem and may share upstream inputs.

One query you can run locally on the CSV with DuckDB:

```sql
SELECT game_date, away, home, made, attempts
FROM read_csv_auto('docs/nfl-kicker-data/2025-regular-season.csv')
WHERE player = 'Jake Bates' AND (made = 7 OR made = 0)
ORDER BY game_date;
```

ParlayAPI selected and joined fields from nflverse, added the lookup table and checked outcomes. The derived CSV is licensed under CC BY 4.0. [nflverse weekly player data](https://github.com/nflverse/nflverse-data/releases/tag/stats_player) · [nflverse play-by-play](https://github.com/nflverse/nflverse-data/releases/tag/pbp) · [Source license](https://github.com/nflverse/nflverse-data/blob/main/LICENSE.md) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
