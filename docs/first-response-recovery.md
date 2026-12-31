---
layout: default
title: Why did my first odds API request fail?
permalink: /first-response-recovery/
description: Replay eight fictional Python responses. Distinguish an exhausted allowance from a historical access limit, then find exactly where a successful odds response loses the selection you need.
---

# Why did my first odds API request fail?

Suppose your dashboard needs one number, the decimal moneyline for Mesa at a particular book. Your first request produces a blank cell. It could mean the account ran out of credits. It could also mean the call succeeded and that bookmaker was absent. Those two failures look identical after a careless `except: return []`. They call for different actions.

[Run the eight cases in Colab](https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/labs/response-triage/first-response-recovery.ipynb) or [read the Python notebook on GitHub](https://github.com/JacobiusMakes/parlayapi-notebooks/blob/main/labs/response-triage/first-response-recovery.ipynb). The examples use invented teams and responses. Every cell runs offline with Python’s standard library.

<a id="csv"></a>

## Why does my CSV only have column names?

The [PyPI 0.3.3 starter](https://pypi.org/project/parlay-api/0.3.3/) requests MLB by default. On December 28, 2026, the command finished successfully and wrote the header with zero data rows. In the same session, choosing a sport explicitly returned 150 NBA rows, 180 NHL rows and 135 Premier League rows. Each sample covered at most five events. The number of rows changes with the selections available.

[Pick a sport and compare monthly plans in your language](../first-odds/). For Python, use the environment where you installed the package. Run one of these commands and leave your previous CSV untouched.

```sh
python -m parlay_api --sport basketball_nba
python -m parlay_api --sport icehockey_nhl
python -m parlay_api --sport soccer_epl
```

Look for the exported row count in the terminal, then check an event ID, book, outcome and price in the CSV. An empty export alone cannot tell you why a quote is missing. An HTTP 429 means you should pause. These public examples need no key. The [GitHub 0.3.7 release](https://github.com/JacobiusMakes/parlay-api-python/releases/tag/v0.3.7) defaults to NBA. Naming the sport makes the command unambiguous across both versions.

For a single market in one region at one credit per standard account request, 20 four-hour sessions a month cost 960 credits at five-minute intervals, or 4,800 at one-minute intervals. The calculation excludes the end of each session, extra pages, retries and other calls. The free public preview has its own limits. For a full project, check the [cost calculator](https://parlay-api.com/cost?utm_source=github_pages&utm_medium=developer_guide&utm_campaign=csv_recovery_033&utm_content=calculator) against your actual schedule.

<a id="same-sport"></a>

## Why did my first account export switch sports?

The NFL preview in the [0.3.3 package instructions](https://pypi.org/project/parlay-api/0.3.3/) sets the sport for one command. Run the next example with just `--full` and this version requests baseball, even if your last export was football. Check the sport before spending credits.

For an NFL comparison, run this public sample first. It ignores your key.

```sh
python -m parlay_api --sport americanfootball_nfl
```

For the account request, set `PARLAY_API_KEY` privately in the same terminal. Choose **one** of the following commands. Each makes one US request and prints CSV. For hockey, replace `americanfootball_nfl` with `icehockey_nhl` in both the preview and your chosen command.

**Moneylines, including scheduled starts that have passed** (1 credit).

```sh
python -m parlay_api --sport americanfootball_nfl --full
```

**Pregame moneylines, spreads and totals** (3 credits).

```sh
python -m parlay_api --sport americanfootball_nfl --full --markets h2h,spreads,totals --no-include-live
```

Compare the same event ID, bookmaker, market and side. The public sample is limited to five events. A game missing from that sample can still appear in the account response.

For 16 four-hour game days in one month, checking every five minutes means 768 requests. Moneylines alone use 768 credits and fit [Free for personal evaluation](https://parlay-api.com/signup?utm_source=github_pages&utm_medium=developer_guide&utm_campaign=csv_keep_sport&utm_content=nfl_single). All three markets use 2,304 credits and fit [monthly Starter](https://parlay-api.com/signup?tier=starter&billing_interval=month&utm_source=github_pages&utm_medium=developer_guide&utm_campaign=csv_keep_sport&utm_content=nfl_three). Allow extra for retries and other calls. The commands above never schedule a second request.

## Two HTTP 403s with different remedies

<video controls playsinline preload="none" width="270" height="480" aria-label="Why two HTTP 403 responses need different fixes, 38 seconds" poster="{{ '/first-response-assets/two-403-responses.jpg' | relative_url }}" style="max-width:100%;height:auto;display:block">
  <source src="{{ '/first-response-assets/two-403-responses.mp4' | relative_url }}" type="video/mp4">
  <track kind="captions" srclang="en" label="English" src="{{ '/first-response-assets/two-403-responses.vtt' | relative_url }}" default>
  <track kind="captions" srclang="es" label="Español" src="{{ '/first-response-assets/two-403-responses.es.vtt' | relative_url }}">
  <a href="{{ '/first-response-assets/two-403-responses.mp4' | relative_url }}">Download the 38-second video</a>.
</video>

[Download the captioned video]({{ '/first-response-assets/two-403-responses.mp4' | relative_url }}).

Compare these response bodies from the exercise. Both have status 403.

```json
{"detail": {"error": "OUT_OF_USAGE_CREDITS"}}
```

```json
{"detail": {"error": "HISTORICAL_LIMIT"}}
```

In the first case, pause paid reads and inspect the account’s allowance and reset. In the second, check the requested date against the plan’s historical lookback. Changing dates changes the research question. Before collecting another sample, confirm that the new date is relevant and that the requested sport and source have archive rows.

The ParlayAPI Python 0.3.5 client maps these structured refusals to `CreditLimitExceededError` and `TierGatedError`. A generic 403 without a recognized detail gives you less information. Record that uncertainty. [Released client examples](https://github.com/JacobiusMakes/parlay-api-python/tree/v0.3.5/examples/first-response)

## Find the first missing part of a 200 response

The authenticated sport odds route returns an array. The keyless preview wraps its array in an `events` field. Choose the parser for the route you called. Calling `body.get("events", [])` on the authenticated list raises an attribute error. If your error handler returns an empty list, a parser bug now looks like a board with no games.

Work from the fixture toward the price. In this exercise the event ID is `practice-17`. First require one event with that ID and confirm its sport. Within that event, require one matching bookmaker, then the `h2h` market, then the named team. This function checks one level of the chain.

```python
def exactly_one(rows, field, value, label):
    if not isinstance(rows, list) or not all(
        isinstance(row, dict) and field in row for row in rows
    ):
        raise ValueError(f"Check the {label} response shape")
    found = [row for row in rows if row[field] == value]
    if len(found) != 1:
        raise ValueError(f"{len(found)} matching {label} rows")
    return found[0]
```

Here is what the notebook prints for three successful HTTP responses.

| Fictional response | What the parser can establish |
| --- | --- |
| Empty array | `0 matching event rows` |
| Correct event with an empty bookmaker list | `0 matching book rows` |
| Correct event, book, market and side with decimal price 1.91 | The selected price is 1.91. Its market clock still needs checking. |

A different bookmaker may have a price for the same team. Substituting it silently would hide the very coverage gap you’re investigating. The notebook also rejects a duplicate fixture and a fixture carrying a different sport key. A prop exercise would need further identity fields such as player, period and line.

## Decide whether another request is warranted

- **401**. Check the selected account key privately. Keep raw request URLs, headers and credentials out of issue trackers.
- **429**. Pause callers sharing the limit. A supplied `Retry-After` gives a waiting instruction. Check the scope and budget before making another call.
- **Timeout before a response**. Record the client’s UTC time and route. Server execution and credit use can be unknown even when the client received no response.
- **200 with an older price**. Compare the timestamp for the selected market or quote with the time your client received it. A current HTTP date cannot tell you when the bookmaker last changed that price.

If the result is still unexplained, give Support a small, reviewed account of one request. The downloadable Python tool accepts selected metadata and omits request IDs by default. The web form accepts a text excerpt. [Private support report](https://github.com/JacobiusMakes/parlay-api-python/releases/tag/support-report-2026-12) · [Support form](https://parlay-api.com/support)

## Try it with a public response

[Open the keyless odds preview](https://parlay-api.com/try?utm_source=github_pages&utm_medium=developer_guide&utm_campaign=notebook_setup&utm_content=first_response_preview). Select a sport and load its sample. Pick one event and look for the book and outcome you need. A missing book tells you about that sample only. The [first-request walkthrough]({{ "/first-request/" | relative_url }}) shows how to save the returned rows in Python.

When you need to run an authenticated request for your own project, [create a ParlayAPI account](https://parlay-api.com/signup?utm_source=github_pages&utm_medium=developer_guide&utm_campaign=notebook_setup&utm_content=first_response_signup).
