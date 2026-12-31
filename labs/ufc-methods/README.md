# Which UFC method-of-victory markets can I actually get?

Check your own account for pre-fight fighter-to-win-by-decision, submission and knockout selections across FanDuel, DraftKings and Novig. In account mode the recipe makes one request and counts returned selections for events with a future scheduled start. It groups them by sportsbook and exact method, with the youngest and oldest collector observation ages. It does not print or save prices.

FanDuel and DraftKings pre-match delivery was verified on September 9, 2026. Novig is included in the same request. Availability changes by event and sportsbook; an empty result is not evidence that a sportsbook itself has no markets. Fanatics and theScore Bet method coverage is unverified and is not claimed here.

## Try the code without an account

[Download the Python recipe](https://github.com/JacobiusMakes/parlayapi-notebooks/releases/download/ufc-methods-reader-v3/ufc_methods.py). Open a terminal in the folder containing `ufc_methods.py`. The file runs with Python 3.10 or newer and uses only the standard library.

```sh
python3 ufc_methods.py --demo
```

On Windows, use `py` in place of `python3`. The demo uses invented fighters and clocks and runs offline.

| Book in the fictional card | Method returned for Example Fighter A | Selections |
|---|---|---:|
| DraftKings | KO/TKO/DQ | 1 |
| FanDuel | KO/TKO | 1 |
| Novig | Submission | 1 |

Example Fighter B is on the same card. Does that tell you whether the sample contains a submission selection for B? Run the filter and check the `coverage` list.

```sh
python3 ufc_methods.py --demo --player "Example Fighter B"
```

The list is empty. Every fictional selection names Fighter A. Switch the filter to `"Example Fighter A"` to see all three groups, including the two distinct knockout rules.

## What would it cost to monitor four fight nights?

A successful page costs **3 credits** across the three requested books, even when it returns an empty list. One run checks the whole returned page. Running the command separately for ten fighters requests that page ten times.

For four fight nights in one UTC calendar month, monitoring for five hours each night:

- Every five minutes, 240 checks cost 720 credits. For personal research, that fits the [1,000-credit Free plan](https://parlay-api.com/signup?utm_source=github&utm_medium=coverage_recipe&utm_campaign=mma_card_5m).
- Every minute, 1,200 checks cost 3,600 credits. [Starter at US$5 per month](https://parlay-api.com/signup?tier=starter&utm_source=github&utm_medium=coverage_recipe&utm_campaign=mma_card_1m) includes 20,000 credits.

These examples assume one successful page per check, with no other usage. The script runs once. Free is for personal evaluation and noncommercial research. Starter allows internal analysis within one organization. Customer-facing use requires a separate signed agreement. See the [terms](https://parlay-api.com/legal/terms).

## Check your own coverage

For a private check, [create a ParlayAPI account](https://parlay-api.com/signup?utm_source=github&utm_medium=coverage_recipe&utm_campaign=ufc_methods_first_run) or sign in to your existing dashboard. Review [plan allowances](https://parlay-api.com/pricing) and the [endpoint documentation](https://parlay-api.com/docs) before using a key. Each private run attempts one account request after you enter your key. The route can consume credits, including when a local filter finds no matches.

```sh
python3 ufc_methods.py --prompt-key
```

Enter your own key at the hidden prompt. To narrow the report, add `--player "Your Exact Fighter Name"` or `--date YYYY-MM-DD` to that command. The date is the UTC event date. Both filters run on the response already received. For existing private automation, the default invocation continues to read `PARLAY_API_KEY` from its environment.

### If your check stops before showing any fights

The reader makes no automatic retries. Replace earlier downloads to see the new messages.

- **HTTP 429** means slow down. Pause scheduled runs and respect `Retry-After` when provided.
- **HTTP 403 with `detail.error` of `CREDIT_LIMIT_REACHED` or `OUT_OF_USAGE_CREDITS`** means the request needs more credits than are available. Even two credits left would be short of the three needed here. Check your [balance](https://parlay-api.com/dashboard), wait for the reset or [review your existing plan](https://parlay-api.com/upgrade).
- **Payment issue**? Check [billing](https://parlay-api.com/dashboard/billing) on the same account first. For an unexplained refusal, check key permissions before changing plans.

## Keep different settlement rules separate

| Exact key | Meaning in this recipe |
|---|---|
| `method_of_victory_decision` | Fighter wins by decision |
| `method_of_victory_submission` | Fighter wins by submission |
| `method_of_victory_ko_tko` | FanDuel KO/TKO selection |
| `method_of_victory_ko_tko_dq` | DraftKings or Novig KO/TKO/DQ selection |

The script never merges KO/TKO with KO/TKO/DQ. Check each sportsbook's settlement rules before comparing or acting on prices. Collector observation age is when the collector observed the offer; it is not a promise about sportsbook update speed or end-to-end latency.

## The underlying request

The recipe sends a GET to `/v1/sports/mma_mixed_martial_arts/props` with your key in the `X-API-Key` header. It sets `bookmakers=fanduel,draftkings,novig`, `markets=method_of_victory`, `oddsFormat=american` and `limit=500`. The API response can contain prices. The report prints aggregate counts, label mismatches and observation ages. A count alone cannot establish that a selection has a usable price.

## When the report withholds counts

A final page can still be incomplete. For example, a source failure can leave one sportsbook missing even when `x-result-has-more` is false. If you downloaded version 1, replace it with the version 2 file linked above.

Version 2 requires an explicit final page and rejects marked source failures, truncation, stale fallback, a next offset, or a conflicting offset or row count. A valid empty list reports empty coverage. A rejected response prints no counts. A billed page can still fail these local checks.

The reader checks the declared length when supplied, caps the body at 2 MiB and checks the 15-second read budget between reads. It validates timestamps and required labels and reports fighter-label disagreements. It makes no retries, redirects or additional page requests.

Keep your account responses and executed outputs private. Do not publish live data, screenshots of account results, or keys in shared notebooks, repositories or websites. This is a bring-your-own-key client recipe, not a public odds feed or permission to redistribute data.

Run offline checks:

```sh
python3 -m unittest discover -s labs/ufc-methods -p 'test_*.py'
```

### Fighter labels need a separate identity check

`fighter_label_mismatches` counts selections whose exact `player` label differs from both event participant labels. Accents or other display differences can cause this, but an unrelated name is also flagged. These rows remain in the coverage counts and require manual identity checks before comparisons. The client preserves labels, does not strip accents or guess aliases, and does not certify cross-book fighter identity.
