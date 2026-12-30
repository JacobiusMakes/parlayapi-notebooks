---
layout: default
title: Should I poll or stream sports odds?
description: Compare REST polling and an odds stream against the same 20 seconds of fictional price changes. Check request counts, missed changes and what to do after a disconnect.
permalink: /polling-or-streaming/
---

# Should I poll or stream sports odds?

For a pregame report that displays the latest available price every five minutes, start with one REST request per refresh. For a dashboard that reacts when a quote changes, a stream can deliver updates between refreshes. If the job needs a complete price history, decide how you will detect and fill gaps before choosing either transport.

## Follow one moneyline for 20 seconds

North Owls play South Foxes. The table follows one fictional bookmaker’s full-game home moneyline. At second 7 the price returns to its opening value. At second 13 it changes while the stream reader is disconnected. The REST reader remains connected throughout this example. All clocks are seconds from the start.

<div class="table-wrap" style="max-width:100%;overflow-x:auto" role="region" aria-label="Fictional source changes and stream observations" tabindex="0" markdown="0">
<table id="quote-trace">
<caption>Source changes and stream observations</caption>
<thead><tr><th scope="col">Second</th><th scope="col">Available home quote</th><th scope="col">What this stream reader receives</th></tr></thead>
<tbody>
<tr data-second="0" data-price="-110"><th scope="row">0</th><td>−110</td><td>Initial state includes the selected row at −110.</td></tr>
<tr data-second="4" data-price="-115"><th scope="row">4</th><td>−115</td><td>Update with −115.</td></tr>
<tr data-second="7" data-price="-110"><th scope="row">7</th><td>−110</td><td>Update with −110.</td></tr>
<tr><th scope="row">12</th><td>−110</td><td>Connection drops. The reader clears its displayed quote.</td></tr>
<tr data-second="13" data-price="-120"><th scope="row">13</th><td>−120</td><td>Disconnected. The change is missed.</td></tr>
<tr><th scope="row">15</th><td>−120</td><td>Reconnect. The partial snapshot contains no matching row.</td></tr>
<tr data-second="16" data-price="-105"><th scope="row">16</th><td>−105</td><td>First matching update on the new connection, at −105.</td></tr>
</tbody></table></div>

The stream reader sees four of the five source observations. A fresh connection can restore a current price while the intervening changes remain unknown. The [downloadable Python replay](https://github.com/JacobiusMakes/parlay-api-python/releases/tag/ws-reconnect-lab-2026-12) shows how to handle a partial snapshot, a duplicate and a delayed callback from the earlier connection.

### What would a poll capture?

Each poll reads the latest available row, including its source clock. The first call is at second zero and the reader stops before second 20. Change the interval to see which observations reach this reader. The exercise runs locally in your browser.

<div markdown="0">
<label for="poll-interval"><strong>Polling interval</strong></label>
<select id="poll-interval" disabled>
<option value="2">2 seconds</option><option value="5">5 seconds</option><option value="10" selected>10 seconds</option>
</select>
<div aria-live="polite" aria-atomic="true">
<p id="poll-summary">2 calls observed 2 of 5 source rows.</p>
<ul id="poll-readings"><li>Poll at 0 s saw −110 from 0 s.</li><li>Poll at 10 s saw −110 from 7 s.</li></ul>
</div>
<noscript><p>The 10-second example is shown above. At a 5-second interval, four calls capture four distinct source rows. At a 2-second interval, ten calls capture all five source rows in this trace.</p></noscript>
</div>

At ten-second intervals the two prices look identical. Their row clocks show that an update occurred. Those two polls alone cannot recover the −115 quote at second 4. Even when every change in this example happens to be captured, a faster change between real polls can still be missed.

[Run a football dashboard handoff in Brazilian Portuguese](../pt-br/aceite-1x2/). A missed draw price, one duplicated message and a late update give the client three ways to check the work.

## Match the transport to the job

| Your job | What to compare before you commit |
| --- | --- |
| Refresh a report on a schedule | Poll once per refresh. Save the event, selection, source clock and receipt time. Mark an old or missing observation visibly. |
| React to changes for one fixture | Check whether the feed actually returns the required bookmaker, market and selection. On reconnect, clear the old state and wait for a matching observation. A heartbeat establishes connection activity. Its timestamp cannot give a quote a newer source clock. |
| Reproduce every intervening change | Ask which updates the feed retains, how ordering is defined and whether you can retrieve missing history for that exact selection. Keep uncovered intervals explicit. |

For a 90-minute window with one request per poll, a 10-second schedule makes **540 requests**. That assumes the first call is at the start, the end is excluded, and there are no retries or extra pages. Multiply by the number of independent request shapes and price each shape using its actual credit cost. For streaming, budget connection attempts, concurrent subscriptions and reconnects under the current plan. [Calculate a polling workload](https://parlay-api.com/tools/api-workload).

ParlayAPI offers REST odds on every plan. Odds streaming over WebSocket or SSE starts at Business. Play-by-play SSE starts at Starter and carries game events and scores. Before choosing a plan, check the [current entitlements](https://parlay-api.com/pricing) and [streaming documentation](https://parlay-api.com/docs/streaming). To test the event handler without an account, [read one fictional play-by-play event and close the connection](https://parlay-api.com/live-odds-api?utm_source=github&utm_medium=field_guide&utm_campaign=sports_data_preview&utm_content=poll_or_stream).

<script defer src="{{ '/checkpoint-assets/poll-observations.js' | relative_url }}"></script>
