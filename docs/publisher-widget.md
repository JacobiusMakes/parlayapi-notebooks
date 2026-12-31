---
layout: default
permalink: /publisher-widget/
title: Embed an NBA moneyline table on a publisher site
description: Try the branded NBA moneyline widget on GitHub Pages and copy the same two HTML elements into a page that allows external scripts.
---

# Embed an NBA moneyline table

This page runs on GitHub Pages. The table loads from ParlayAPI when you open it. An editor can publish the same branded widget inside an article without putting an API key in the page.

<div data-parlayapi-widget data-sport="basketball_nba"><a href="https://parlay-api.com/widget">Open the odds widget builder</a></div>
<script async src="https://parlay-api.com/widget.js"></script>

Look for the team and its American moneyline under the bookmaker column. A dash means that cell has no displayed price. The feed can return an empty board. The footer’s time refers to the age of the cached feed when the response was prepared. It gives no quote timestamp for an individual bookmaker.

## Publish it in an article

Paste both lines into a custom HTML block on a page that permits external scripts. Preview the published page at phone width. Check that the table or its status message and the “Live odds by ParlayAPI” link are visible. Keep the attribution link with the widget.

```html
<div data-parlayapi-widget data-sport="basketball_nba"></div>
<script async src="https://parlay-api.com/widget.js"></script>
```

If your editor removes scripts, link readers to the [widget builder](https://parlay-api.com/widget?utm_source=github_pages&utm_medium=field_guide&utm_campaign=api-evaluation&utm_content=publisher_widget_builder). You can also use the builder to choose a different sport.

<section id="custom-display" aria-labelledby="custom-title">
<h2 id="custom-title">What would a custom scoreboard cost?</h2>
<p>A sports desk with 20,000 readers can have its server fetch the NBA board once per refresh. With a single request every five minutes for six hours on 20 game days, that comes to <strong>1,440 scheduled requests a month</strong>. Add any extra pages and retries. Ask for a quote to find out what display rights would cost.</p>
<p>Keep the branded widget and its credit together. If you build your own public table, sell alerts to subscribers or build a product for a client using API data, you need a separate agreement signed by ParlayAPI. A paid key alone does not grant those rights. See <a href="https://parlay-api.com/legal/terms">section 4 of the terms</a>.</p>
<h3>Ask for a quote before promising a launch date</h3>
<p>Adapt this example with your actual audience, territory, sources, delivery method and dates. Include your organization and whether you need to store the data. Leave out credentials and customer information.</p>
<blockquote><p>Could you quote a license for our NBA scoreboard? We want to show pregame moneylines and book names from three US sportsbooks on a public, ad-supported website in Canada. We expect 20,000 readers per month. Our server would refresh every five minutes for six hours on 20 game days per month, with no download or historical archive. We'd like to run it for three months. Which books could we show, what attribution would you require and what would the license and API access cost?</p></blockquote>
<p><a href="https://parlay-api.com/support?utm_source=field_guides&amp;utm_medium=referral&amp;utm_campaign=publisher_display_scope"><strong>Request a display quote from ParlayAPI Support</strong></a>. Choose <strong>Integration / API</strong> and use the subject <strong>Scoreboard license inquiry</strong>. For an existing ticket, reply in the same email thread with its number.</p>
</section>
