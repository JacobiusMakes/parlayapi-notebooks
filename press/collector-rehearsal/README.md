# A collector that knows when to stop

A sensor service returns five successful responses. Only one establishes the north sensor’s temperature. In a second scene, a Python collector loses its connection while a caller is waiting. You can show exactly when it cleans up and how many attempts it makes. Both scenes use fictional, in-memory fixtures. Python 3.9 or later is sufficient.

[Download the rehearsal](https://jacobiusmakes.github.io/parlayapi-notebooks/media-kit/collector-rehearsal.zip). Extract the three files into one directory. From that directory, run either scene independently.

## Scene 1 · What does a successful response establish?

| Time | Host cue | Demonstration |
| --- | --- | --- |
| 0–2 min | “If a response contains zero rows, what number would you put on a temperature chart?” | Run `python3 rehearse.py data`. The first response has no measurement. A chart can show a gap. |
| 2–4 min | “What if there is a row from another sensor?” | The second response has a row and zero matching series. Match both the sensor and the metric before accepting a reading. |
| 4–6 min | “Which clock would you print next to the measurement?” | The third response lacks the observation time. Its receipt time says when the collector received the response. It cannot date the reading. |
| 6–8 min | “Would you take the first of two matches?” | The fourth response has two candidates for one series. Choosing by row order would hide an unresolved selection. |
| 8–10 min | “When is zero an actual result?” | The fifth response has one matching value of 0 °C, observed at 12:00:02 UTC. The collector received it eight seconds later. |

**Recording cue** — read the last line aloud, then show the first line again. The sensor could have measured any temperature during the first request. The later zero cannot fill that gap.

## Scene 2 · Who owns a cancelled Python connection?

| Time | Host cue | Demonstration |
| --- | --- | --- |
| 0–2 min | “Where can this collector be interrupted?” | Open `collect` in `rehearse.py`. The task can be awaiting a read inside its connection context or waiting between attempts after the context has closed. |
| 2–5 min | “Cancel while the read is blocked.” | Run `python3 rehearse.py lifecycle`. The first case waits until the reader has entered the resource, cancels and awaits the task. One simulated connection opened and one closed. |
| 5–7 min | “Cancel while waiting to reconnect.” | In the second case the connection already closed. Cancelling the pending backoff leaves the count at one open. There is no second connection. |
| 7–10 min | “Let every reconnect fail.” | The final case permits three total attempts. Three connections close and two backoffs occur. The collector returns after the final failure. |

The rehearsal uses `asyncio.Event` gates so the presenter can reproduce both interruption points. The fixture records cleanup by leaving an async context manager. Real network transports have their own close and timeout behavior. The [WebSocket example](https://github.com/JacobiusMakes/parlay-api-python/releases/tag/ws-reconnect-lab-2026-12) is a separate exercise for a sports-data client.

## Check the output

```text
No rows | empty response; reading unknown
Wrong series | 0 matching rows; reading unknown
Missing clock | missing or ambiguous clock; age unknown
Ambiguous selection | 2 matching rows; reading unknown
Observed zero | north temperature_c = 0; observed 8 s before receipt
cancelled during read | opens=1 closes=1 backoffs=0
cancelled during backoff | opens=1 closes=1 backoffs=1
attempt limit reached | opens=3 closes=3 backoffs=2
```

Run `python3 -m unittest -v` for the nine tests. They also cover a successful read, timestamps with different UTC offsets, missing values, an invalid retry budget and a single permitted attempt. To rehearse a changed fixture, set the temperature in `data_scene` to 4 and rerun the data scene. The final reading becomes 4 °C. The four earlier responses still cannot supply the missing reading.

## About the example

The ParlayAPI team prepared this exercise for interviews about data quality and client reliability. Jacob Galperin built ParlayAPI and maintains its public Python client. The [editor’s media kit](https://jacobiusmakes.github.io/parlayapi-notebooks/media-kit/) includes his bio, source links and the business interview contact.
