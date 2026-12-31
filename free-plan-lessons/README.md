# Three short lessons with sports odds, on the Free plan

Each notebook teaches one method and runs as it is on a small **made-up** sample: no key, no API calls, 0 credits. With your own key it reads fresh data and stays under 100 of the Free plan's 1,000 monthly credits.

| Notebook | What you learn | Credits for a full run with a key |
|---|---|---|
| [1. Removing the margin](01-removing-the-margin.ipynb) | Two-way and three-way prices, three ways to take the margin out, and where they disagree | at most 2 |
| [2. Closing line value](02-closing-line-value.ipynb) | Grade your own list of bets against the closing price and against the close without margin | 10 per sport and game date in your list, at most 90 |
| [3. One prop, many books](03-one-prop-many-books.ipynb) | How far apart books are on the same player and number, and how much of that is age | at most 6 |

## Run them

```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt jupyterlab
jupyter lab
```

Or open a notebook in Colab with the link at its top and choose **Run all**.

To use your own data, [get a free API key](https://parlay-api.com/signup?utm_source=github&utm_medium=readme&utm_campaign=free_plan_lessons) and set `MODE = "key"` in the first code cell, or set the environment variable `PARLAY_MODE=key`. The key is asked for at a hidden prompt, or read from `PARLAY_API_KEY`. Each notebook counts the credits it uses and stops before it could reach 100.

## Your own bet list (notebook 2)

Put a file `my_bets.csv` next to the notebook:

```
game_date,sport_key,away_team,home_team,book,market,pick,line,odds
2026-12-24,basketball_nba,Elm Badgers,Flint Ravens,sandbox_book_2,h2h,Elm Badgers,,118
```

- The line above is made up. In your list, write the real teams and your book's key, for example `draftkings`. With a key and no `my_bets.csv`, the notebook requests nothing, because the example games do not exist.
- `game_date` is the UTC date of the start. An evening game in the Americas has the next day's date. The result shows the game and start time each ticket was graded against: check them.
- `market` is `h2h`, `spreads` or `totals`; `pick` is a team name, `Draw`, `Over` or `Under`.
- `line` is your handicap or total; leave it empty for `h2h`.
- `odds` is the American price you took.

The file may be saved with commas, semicolons or tabs. From five graded games on, the notebook also prints a range around your average.

The Free plan reaches the last 48 hours of history, so grade your tickets within two days of the games.

Keep a run with your own key to yourself: clear the outputs before you share the notebook. The data is for your own use under the terms below.

## About the samples

Everything in `samples/` is **made up**. No bookmaker showed any of these prices, and the teams, players and `sandbox_` books do not exist (the one exception to the invented names is the soccer file, which keeps the club names that the keyless sandbox uses).

| File in `samples/` | What it is |
|---|---|
| `closing_lines_made_up.json` | Invented closing lines of four basketball games at four invented books, in the shape of the API's closing rows. |
| `player_points_made_up.json` | Invented player points of two invented games, with invented price ages. |
| `soccer_made_up.json` | Invented prices in the shape of an odds answer, from the keyless sandbox. |
| `my_bets_example.csv` | Invented tickets on the invented games, written to show each case of notebook 2. |

The saved outputs in the notebooks come from these files. They show how each method works and say nothing about any real book, team or player. For real figures, run a notebook with your own key.

For research and education. Nothing here is betting advice. Betting is for adults (21+ in most US states). If gambling is a problem for you, in the US call 1-800-MY-RESET. Use of data follows the [ParlayAPI terms](https://parlay-api.com/terms).
