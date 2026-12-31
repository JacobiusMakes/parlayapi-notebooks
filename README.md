# ParlayAPI notebooks: private sports-data research in Python

**ParlayAPI account:** Free 1,000 credits a month, no card. Starter is $5 a month for 20,000 credits ([all plans](https://parlay-api.com/pricing)).

[What does a second league cost?](https://jacobiusmakes.github.io/parlayapi-notebooks/first-odds/#monthly) Run the public CSV examples and estimate a monthly schedule for the NBA, NHL and Premier League.

[Hockey and football odds worksheets](https://jacobiusmakes.github.io/parlayapi-notebooks/odds-practice/) · Change one quote, check every probability and run the Python example. English, français, español and português.

Five self-contained notebooks for learning the analysis code before connecting
an account. Open a notebook in Colab and choose **Run all**: the default `offline`
mode runs the local mathematical examples without API calls or key prompts.
Illustrative calculations are not current market observations.

| Notebook | Topic | Run in Colab |
|---|---|---|
| [01 Quickstart](01-quickstart.ipynb) | Nested event data, a DataFrame, and an optional private CSV | [Open](https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/01-quickstart.ipynb) |
| [02 No-vig and EV](02-no-vig-and-ev.ipynb) | [How a rematch creates a fictional 25% edge](https://jacobiusmakes.github.io/parlayapi-notebooks/nba-moneyline-margin/#rematch) · proportional and additive margin removal | [Open](https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/02-no-vig-and-ev.ipynb) |
| [03 Line movement](03-line-movement.ipynb) | Optional polling and a movement chart | [Open](https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/03-line-movement.ipynb) |
| [04 Closing line value](04-closing-line-value.ipynb) | Local grading examples and an optional account archive request | [Open](https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/04-closing-line-value.ipynb) |
| [05 Parlay pricing](05-parlay-pricing.ipynb) | Why the best two prices can overstate a $50 parlay return by $25 in a fictional example. Compare one book, joint wins and the cost of tracking 45 pairs. | [Open](https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/05-parlay-pricing.ipynb) |

[Brasileirão em Python](https://jacobiusmakes.github.io/parlayapi-notebooks/pt-br/brasileirao-1x2/) · Por que o Flamengo aparece com 100% de vitórias em casa? [Recalcule os 380 jogos de 2025 no Colab](https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/docs/pt-br/brasileirao-1x2/empate.ipynb).

The same first request is also available in Spanish: [primera-consulta-nba.ipynb](primera-consulta-nba.ipynb) ([open in Colab](https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/primera-consulta-nba.ipynb)).

To see real prices without a key in notebooks 01, 02 or 05, set `MODE = "demo"` in the first code cell and run all again. Notebook 03 also needs `RUN_POLLING = True`. To run on your own computer, see [Local use and checks](#local-use-and-checks).

## Studies and lessons on made-up samples

These run without a key on **made-up** samples: invented books, players and prices, so what a sample shows says nothing about a real market. With your own key they read real data, and each says what that costs in credits.

| Question | What you practise | Run in Colab |
|---|---|---|
| [How far apart are books on one player line?](06-player-line-gaps.ipynb) | Find each book's main line, then compare numbers and prices | [Open](https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/06-player-line-gaps.ipynb) |
| [How does a closing line move in the last three hours?](07-last-three-hours.ipynb) | Measure the distance to the close and test whether an early move continues | [Open](https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/07-last-three-hours.ipynb) |
| [How to test a betting idea without fooling yourself](08-testing-a-betting-idea.ipynb) | Compare an idea with random picks. Part 1 uses real NFL results from nflverse, where the best of 60 rules was what luck alone gives | [Open](https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/08-testing-a-betting-idea.ipynb) |

In these three, set `MODE = "account"` for fresh data. Betting is for adults (21+ in most US states). If gambling is a problem for you, in the US call 1-800-MY-RESET.

**[Three lessons on the Free plan](free-plan-lessons/)** Take the margin out of two-way and three-way prices, grade your own bet list against the close, and see how far apart books are on one player prop.

**[What happens when the model picks the underdog?](https://jacobiusmakes.github.io/parlayapi-notebooks/nfl-market-benchmark/)** See the 200 games an NFL model called differently from the market, then [change the test in Colab](https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/labs/nfl-market-benchmark/market-vs-model.ipynb).

**[Why did 900 winning NFL picks lose $398.51?](https://jacobiusmakes.github.io/parlayapi-notebooks/nfl-favorites/)** Replay five regular seasons at $10 per favorite. Change the price in your browser or download the [game rows](https://jacobiusmakes.github.io/parlayapi-notebooks/nfl-favorites/games.csv) and [Python script](https://jacobiusmakes.github.io/parlayapi-notebooks/nfl-favorites/replay.py). A [read-only OpenAPI definition](https://jacobiusmakes.github.io/parlayapi-notebooks/nfl-favorites/openapi.json) returns the season records, sources and calculation rules.

**[Hit OUT_OF_USAGE_CREDITS on The Odds API?](https://jacobiusmakes.github.io/parlayapi-notebooks/the-odds-api-credits/)** Check whether twelve copies of the same dashboard are paying for the same minute of basketball. [Replay it in Colab](https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/labs/credit-audit/duplicate-polls.ipynb) without a key.

**Can NBA and NFL odds share 1,000 credits?**

A daily NBA moneyline check and four Sundays of NFL spreads and totals fit with **24 credits left**. Add a 5% retry allowance to each job and you're **26 credits over**. [Run both jobs in Colab](https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/labs/request-budget/request-budget.ipynb) or [edit the NBA schedule](https://jacobiusmakes.github.io/parlayapi-collections/odds-api-cost/#schedule-v1/nba/15/6/30/1/h2h) in the browser. Neither example needs an API key.

- [Replay a Premier League backtest](https://jacobiusmakes.github.io/parlayapi-notebooks/premier-league-backtest/) Burnley won. Should the model have picked them? Check 26 matches against two versions of the same season in Python.

- [Check table tennis odds API coverage](https://jacobiusmakes.github.io/parlayapi-notebooks/table-tennis-odds-api/) Pick a game date, compare archive ranges and run the public lookup without a key.

- [Try the Ligue 1 odds API in Python](https://jacobiusmakes.github.io/parlayapi-notebooks/ligue-1-odds-api/) [Tester le filtre France](https://jacobiusmakes.github.io/parlayapi-notebooks/ligue-1-odds-api/#france) · [Preview a UK Premier League request](https://jacobiusmakes.github.io/parlayapi-notebooks/ligue-1-odds-api/#uk).

- [Check college basketball spreads](https://jacobiusmakes.github.io/parlayapi-notebooks/college-basketball-odds-api/) Compare four books offline. See why +100 loses when −105 wins and price a three-minute pregame schedule.

[Check moneyline coverage in your browser](https://jacobiusmakes.github.io/parlayapi-notebooks/moneyline-coverage/) before loading a board into Python. Count sources with both teams priced for each game, or require all three outcomes for the Premier League. The public sample needs no API key.

[Explore the sports data field guides](https://jacobiusmakes.github.io/parlayapi-notebooks/) for short exercises in report writing, quote freshness, request budgets, World Cup results and broadcast rehearsal.

[Explore Serie A results and test a soccer moneyline feed](https://jacobiusmakes.github.io/parlayapi-notebooks/serie-a-draws/). Choose a matchday, inspect missing scores, then decide which of three fictional markets can be compared.


[Diagnose your first API response](https://jacobiusmakes.github.io/parlayapi-notebooks/first-response-recovery/) with eight offline cases and a runnable Python notebook.

## Focused recipes

[Replay 50 fictional baseball fixtures](https://jacobiusmakes.github.io/parlayapi-notebooks/fixture-lifecycle/) in your scheduling tests. Two games have the same teams and date. A postponed game gets a new date under its original ID. Download the JSON or generate new opponents locally.

[Explore World Cup scores across five tournaments](labs/world-cup-scorelines/). Query 360 men's World Cup matches from 2010 through 2026 in your browser or download CSV and SQLite. Separate the regulation score, the cumulative score after extra time and the penalty shoot-out result.

[Choose a next check after an API response](labs/response-triage/README.md): rehearse twelve invented authentication, access, rate-limit and transport cases with explicit attempt and wait budgets. The Python command makes no requests and keeps useful output unverified.

[Find closing odds for one football match](labs/historical-match/README.md). Match a fixture by division, date and teams, then check all three closing outcomes. Start with the offline exercise or load an authorized local season CSV.

[Check a sports data assistant’s answer](https://jacobiusmakes.github.io/parlayapi-notebooks/assistant-evidence/) in the browser. Compare a failed request with a complete empty result, then grade another case with the downloadable workshop.

[Troubleshoot an API integration](https://jacobiusmakes.github.io/parlayapi-notebooks/integration-checkpoints/) with 25 fictional setup problems and a downloadable Node.js runner. [Watch a 32-second stream recovery example](https://jacobiusmakes.github.io/parlayapi-notebooks/integration-checkpoints/#stream-lesson), then reproduce its three decisions with a teammate.

[Budget several API jobs](labs/request-budget/README.md): an offline CSV-to-JSON command and self-contained notebook for mixed request costs, unknown rates, shared readers and windows crossing midnight. Start with the invented example, then retain your own assumptions privately.

[Plan and check a small API evaluation](labs/api-evaluation/README.md): a worked polling window, portable requirements brief and exact field-check examples, with free browser tools and JSON downloads. No key or live request is needed for the teaching exercise.

[CSV identifier integrity](labs/csv-identifiers/README.md): preserve leading zeros and long IDs, distinguish missing observations from empty text, and run an offline example with literal expected output.

[UFC method-of-victory coverage](labs/ufc-methods/README.md): a standard-library Python client that checks FanDuel, DraftKings and Novig in one private request. Start with the synthetic demo, then use your own key to see counts and observation ages. KO/TKO and KO/TKO/DQ stay distinct.

[Experimental Dify coverage tool](integrations/dify-coverage/README.md): run a fictional example through the Dify SDK, then develop a private own-key coverage diagnostic. Local SDK tests only; Dify installation and Marketplace publication remain unverified.

[Private Prefect coverage flow](integrations/prefect/README.md): a synthetic-first, one-shot UFC diagnostic with aggregate-only task results, no caching and an explicit own-key live option. Tested with the local Prefect runtime.

[Private Mastra moneyline check](integrations/mastra-coverage/README.md): a two-step workflow that refuses incomplete soccer outcome sets before private analysis. Start with fictional presence metadata, then optionally make one own-key request. Tested with the local Mastra runtime.

[PydanticAI sport metadata report](integrations/pydanticai-coverage/README.md): typed event-count observations that preserve missing and unknown data, with a validated agent tool and an explicit public MCP metadata option. No API or model calls by default.

[Hamilton odds comparability dataflow](integrations/hamilton-comparability/README.md): run the existing fictional comparison rules as an explicit Python dataflow. Missing outcomes, ambiguous matches, different settlement rules and stale source timestamps remain visible in the result. No account or network access is needed.

## Scope a client integration

Use the [Sports Data Project Brief](https://parlayapi-project-brief.jgalperin98.chatgpt.site) to agree on required books and markets, model a polling workload, and export a private client scope with acceptance checks. It does not collect API keys or call the API. Requirements and workload assumptions are not proof of priced coverage or a subscription quote.

## Choose API access explicitly

[Watch the five-minute Python walkthrough](https://jacobiusmakes.github.io/parlayapi-notebooks/first-request/) to see the public request and the private-account rehearsal.

In the [DataFrame quickstart](https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/01-quickstart.ipynb), **Run all** compares four fictional prices for the Comets and Owls game and shows the leading bookmaker for each team. To see a public board, change the first setting to `MODE = "demo"` and rerun. The example requests NBA moneylines. If that board is empty, the sport is out of season or between games: set `SPORT` in the same cell to one of `basketball_nba`, `basketball_ncaab`, `americanfootball_nfl`, `americanfootball_ncaaf`, `icehockey_nhl`, `soccer_epl`, `baseball_mlb` or `mma_mixed_martial_arts`.

The configuration cell has three modes:

- `offline`: the default. No network requests, account prompts, polling, or CSV export.
- `demo`: a limited anonymous sample. Environment keys are ignored. The odds demo
  returns at most five US moneyline events, with a shared limit of 60 requests per
  hour per IP. Availability varies; an empty response does not explain missing data.
- `account`: requests within your own account allowance. A hidden runtime prompt
  asks for your key when the first account request is made. Never paste a key into
  a code cell. Existing environment keys do not change the selected mode.

Use a private notebook copy before selecting `account`. Each reader supplies
their own [account and key](https://parlay-api.com/signup). Current endpoint
access, source coverage and allowances are described in the
[API docs](https://parlay-api.com/docs) and [pricing](https://parlay-api.com/pricing).
A free account does not promise every event, source, or market.

When a request is refused, the notebook prints the status code and what to do: 401 means the key was not
accepted, 403 usually means the monthly credits are used up or the plan does not include the request, and
429 means too many requests.

Additional actions have separate switches, all off by default:
`RUN_EXTRA_API_CHECKS`, `RUN_POLLING`, and `SAVE_PRIVATE_CSV`.
The line-movement lesson only polls after `RUN_POLLING` is enabled in a live mode.
The quickstart writes an optional CSV to a private temporary file outside the
repository. Its `processed_at` marks local flattening time; `bookmaker_last_update`
and `market_last_update` preserve source fields separately, including missing values.
These fields do not establish freshness. The request code uses the fixed HTTPS API origin, does not follow
redirects, bounds response size and time, and does not retry automatically.

## Keep keys and results out of shared code

Published notebooks have empty outputs and execution counts, except the three
lessons in `free-plan-lessons/`, whose saved outputs come from made-up samples. Colab's output
omission setting is enabled as an additional precaution. Other notebook hosts
may handle this differently; it is not access control or a guarantee that a
modified notebook cannot save output.

Keep executed account notebooks and CSVs private. Clear every output before
sharing code or saving a notebook to GitHub. Do not upload API responses, keys,
or private bet logs. Finish by restarting the runtime; the final cell also drops
the notebook's stored key reference. Changing modes alone does not erase outputs
from earlier cells.

The MIT license covers software. API access does not grant public redisplay or
redistribution rights. Data use follows the [applicable terms](https://parlay-api.com/terms)
and any written agreement. These defaults do not amend existing customer contracts.

## Local use and checks

You need Git and Python 3 (on Windows, use `py` in place of `python3` and `.venv\Scripts\activate`):

```bash
git clone https://github.com/JacobiusMakes/parlayapi-notebooks.git
cd parlayapi-notebooks
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter lab
```

Run the offline tests after installing the dependencies:

```bash
MPLBACKEND=Agg python -m unittest -v test_notebook_privacy.py test_closing_grade.py test_study_notebooks.py
```

The tests execute every default notebook cell with network and key prompts
blocked, then separately exercise explicit anonymous and account requests with
mocked responses and a fake key. They do not contact ParlayAPI.

For the maintained one-request Python command and response validation, see the
[parlay-api SDK](https://github.com/JacobiusMakes/parlay-api-python).
The notebooks retain their existing educational analysis methods; those methods
are assumptions and examples, not trading recommendations or profit forecasts.

## Odds Reality Check

[Try the twelve-case evidence challenge](labs/odds-reality-check/README.md): test whether a betting-data claim is supported, contradicted, or still unknown. Play in the browser or use the local scorer. Fictional records, explained answers and no account or model calls required. This educational challenge is not a commercial-model ranking or a production certification.

[Challenge media brief](press/odds-reality-check.md) · [ParlayAPI media kit and editorial contact](https://jacobiusmakes.github.io/parlayapi-notebooks/media-kit/).

## Interactive synthetic lab

[Run the basketball scoring lab](labs/basketball-score-review/README.md). A fictional scorer changes a three to a two. Compare the two finals, switch the overtime rule and see which player-points reports change.

Read [A valid schema can still describe the wrong comparison](labs/odds-comparability/data-contracts.md), a practical article on semantic matching, source timestamps and preserving unresolved candidates, with fictional examples and runnable code.

The [odds comparability lab](https://github.com/JacobiusMakes/parlayapi-notebooks/tree/774d5f347e0d9d36e43d392941efacaf8a7260d3/labs/odds-comparability)
is a version-pinned lesson. Its synthetic cases explore comparison
rules and polling budgets without API data or keys. [Open the version-pinned lesson in marimo](https://molab.marimo.io/github/JacobiusMakes/parlayapi-notebooks/blob/774d5f347e0d9d36e43d392941efacaf8a7260d3/labs/odds-comparability/odds_comparability.py/wasm?mode=read&show-code=false).
