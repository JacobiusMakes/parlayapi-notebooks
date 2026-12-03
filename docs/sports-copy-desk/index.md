---
layout: default
title: Check a basketball quote at the WordPress copy desk
permalink: /sports-copy-desk/
description: "Work four fictional newsroom assignments in WordPress. Match a basketball quote to the right game, then check what the desk knew at deadline."
field_note_updated: "2026-12-03T20:45:00Z"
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

## Use it in your newsroom

[Download Sports Copy Desk 1.0.0 for WordPress]({{ '/downloads/sports-copy-desk-1.0.0.zip' | relative_url }}). A site administrator can upload the ZIP under **Plugins → Add Plugin → Upload Plugin** and activate it. Editors then open **Tools → Sports Copy Desk**. Access requires the WordPress capability `edit_others_posts`.

Enter one provider’s full-game basketball moneyline including overtime, keeping the event ID, team, bookmaker and UTC clocks with the quote. The plugin checks the records you enter. A match tells you which quote your desk had in hand at deadline. To establish that the book subsequently moved its price, you need a second observation.

Edits stay in the open dashboard page and disappear on reload. The plugin has no feed connection. For a real project, [inspect the public sports preview](https://parlay-api.com/try), [review data-use terms](https://parlay-api.com/terms), or [create a ParlayAPI account for your own requests](https://parlay-api.com/signup?utm_source=github_pages&utm_medium=field_guide&utm_campaign=wordpress_copy_desk).

[Read the plugin source and reproduce the ZIP](https://github.com/JacobiusMakes/parlayapi-notebooks/tree/main/integrations/wordpress).
