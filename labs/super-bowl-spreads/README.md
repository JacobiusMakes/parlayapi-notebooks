# Rebuild the Super Bowl scorecard

The [published scorecard](https://jacobiusmakes.github.io/parlayapi-notebooks/super-bowl-spreads/) contains one completed championship game for every NFL season from 1999 through 2025. The season is the year the regular season began. `game_date` is the date the championship was played.

From this directory, run the two commands below. Python uses only its standard library.

```sh
curl -fsSL https://raw.githubusercontent.com/nflverse/nfldata/722e551ac71fd68c9966a5aaf62960f98f2c405a/data/games.csv -o games.csv
python3 scorecard.py games.csv > super-bowl-spreads.csv
```

A positive `home_spread_line` in the source means the designated home team was favored. A negative value means the away team was favored. `expected_margin` is the absolute line. `favorite_margin` is the favorite’s final score minus the opponent’s score. Subtracting the expected margin gives `margin_above_line`. A favorite can win with a negative margin above the line. A result of exactly zero is a push.

The script handles a zero line as a pick ’em with no favorite. None of the 27 games has that designation. It stops if a selected game is missing a score or line, or a season is missing or duplicated.

The public [nflverse schedule release](https://github.com/nflverse/nflverse-data/releases/tag/schedules) matched the pinned source on all eight input fields for all 27 games. The [data dictionary](https://github.com/nflverse/nfldata/blob/722e551ac71fd68c9966a5aaf62960f98f2c405a/DATASETS.md) defines the home-team convention. Each fixture has one listed spread. The schedule gives no book, quote time or execution price for that line.

Data credit goes to nflverse under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). ParlayAPI selected championship games and derived the favorite, margins and result groups.

To regenerate the PNG, install Matplotlib and run `python3 chart.py super-bowl-spreads.csv super-bowl-spreads.png`. The downloadable CODAP document includes all 27 computed rows, a linked case table, the four result groups and source credit.
