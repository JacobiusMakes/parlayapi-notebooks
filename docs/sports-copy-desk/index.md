---
layout: default
title: Check a basketball quote at the WordPress copy desk
permalink: /sports-copy-desk/
description: "Take a basketball moneyline from CSV to WordPress. Check the price sign, convert a New York timestamp to UTC and see how a one-second delay changes the verdict."
field_note_updated: "2026-12-31T14:28:40Z"
---

# Can this price go in tonight’s story?

The Metro Owls play the Peaks twice this week. Your reporter files “Owls −110” just before deadline. You have the team and the price. Do you have the right game?

[Open Sports Copy Desk in WordPress Playground](https://playground.wordpress.net/?blueprint-url=https%3A%2F%2Fjacobiusmakes.github.io%2Fparlayapi-notebooks%2Fsports-copy-desk%2Fblueprint.json). Give WordPress a moment to start. It opens **Tools → Sports Copy Desk** in a temporary dashboard with four fictional assignments. You can try all four without a WordPress account or API key.

| Assignment | What to look for |
| --- | --- |
| The opening tip | The market updated at 19:59:30 UTC. The desk received the quote at 19:59:55. At 20:00 the quote was 30 seconds old, and the editor had it for five seconds. |
| Same teams, different game | Compare the last digit of each event ID. The price belongs to the rematch. |
| A quote arrives after deadline | The market timestamp precedes deadline, but the desk received the record nine seconds late. |
| A quote with no market timestamp | You know when the record arrived. How old the price was then remains unknown. |

Try changing the deadline in the opening example to `2026-01-12T19:59:54Z`. The same quote now arrives one second late. **Reload example** restores the assignment.

## Why did WordPress reject my CSV price?

A positive price can lose its plus sign in a spreadsheet. The preview also displays time differently from the WordPress fields. Try this fictional shift change in **The opening tip**. Replace the example values on both sides.

1. Under **What the story needs**, enter source event ID `a`, team `Home`, bookmaker `example` and deadline `2026-12-22T00:01:00Z`.
2. Under **What the source recorded**, enter the same three identifiers. The CSV price is `120`. Type **`+120`** in WordPress. For a negative price, keep the minus sign.
3. The market updated at 7:00:30 pm in New York on December 21. The CSV says `2026-12-21T19:00:30-05:00` and the preview shows `2026-12-22 00:00:30 UTC`. Enter **`2026-12-22T00:00:30Z`** in Market update. Notice the date changed.
4. Enter `2026-12-22T00:00:55Z` for receipt. The quote was 30 seconds old at deadline and the desk had it for five seconds. Change receipt to `2026-12-22T00:01:01Z`. WordPress now holds the same quote because it arrived one second late.

### Try a row from the NBA preview

[Open the NBA preview](https://parlay-api.com/try?sport=basketball_nba), expand a game's book count and choose **Download CSV** when available. Pick one `h2h` row. Compare its `event_id`, `outcome_name` and `bookmaker_key` with the assignment you recorded independently. Check that the market covers the full game including overtime.

Use that row's `price` and `market_last_update`. If the market time is missing, leave it blank and hold the quote. The bookmaker's update and the scheduled start answer different questions. Record your own receipt time when the data arrives. Neither receipt nor deadline comes from the CSV. The plugin takes whole seconds, so keep the original timestamps if fractions could decide a close call.

## Use it in your newsroom

[Download Sports Copy Desk 1.0.0 for WordPress]({{ '/downloads/sports-copy-desk-1.0.0.zip' | relative_url }}). A site administrator can upload the ZIP under **Plugins → Add Plugin → Upload Plugin** and activate it. Editors then open **Tools → Sports Copy Desk**. Access requires the WordPress capability `edit_others_posts`.

Enter one provider’s full-game basketball moneyline including overtime, keeping the event ID, team, bookmaker and UTC clocks with the quote. The plugin checks the records you enter. A match tells you which quote your desk had in hand at deadline. To establish that the book subsequently moved its price, you need a second observation.

Edits stay in the open dashboard page and disappear on reload. The plugin has no feed connection. For a real project, [inspect the public sports preview](https://parlay-api.com/try), [review data-use terms](https://parlay-api.com/terms), or [create a ParlayAPI account for your own requests](https://parlay-api.com/signup?utm_source=github_pages&utm_medium=field_guide&utm_campaign=wordpress_copy_desk).

## Budget an internal desk check

For a private NBA project, one standard moneyline request in one region costs one credit. Over 20 shifts of four hours each, checking every five minutes takes 960 credits. Checking every minute takes 4,800. Allow for retries and other calls.

[Start with Free for 960 checks](https://parlay-api.com/signup?utm_source=github_pages&utm_medium=field_guide&utm_campaign=wp_desk_clock&utm_content=free) or [choose monthly Starter for 4,800](https://parlay-api.com/signup?tier=starter&billing_interval=month&utm_source=github_pages&utm_medium=field_guide&utm_campaign=wp_desk_clock&utm_content=starter). The plugin still requires manual entry. Confirm publication rights separately before displaying any data to readers.

[Read the plugin source and reproduce the ZIP](https://github.com/JacobiusMakes/parlayapi-notebooks/tree/main/integrations/wordpress).
