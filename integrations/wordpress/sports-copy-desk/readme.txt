=== Sports Copy Desk ===
Requires at least: 6.0
Requires PHP: 7.4
Stable tag: 1.0.0
License: MIT

Check one basketball quote against a newsroom assignment and copy deadline.

== Installation ==

Upload the ZIP under Plugins > Add Plugin > Upload Plugin and activate it. Open Tools > Sports Copy Desk in an account with the edit_others_posts capability (Editor or Administrator in a default single-site install).

== Using the desk ==

Choose a fictional example or type your own records. Use one provider's exact event IDs, team names and bookmaker names. Compare only full-game basketball moneylines that include overtime. All three clocks use UTC and whole seconds. The result updates as you edit. Reload example restores the selected fixture.

A match means the submitted records agree on those three identifiers and that the supplied quote was at the desk by the stated deadline. The tool does not measure changes after the market timestamp or certify a sportsbook's current price.

== Data handling ==

The editing controls run in the browser. The plugin has no API connection, credential field, save operation, public post, shortcode, tracker or background job. Opening the field guide is optional and takes you to the ParlayAPI notebook site. Network access is needed to initially load WordPress Playground or download the ZIP. Use records you have permission to inspect.

== Changelog ==

= 1.0.0 =
Four fictional assignments, editable records and UTC deadline checks.
