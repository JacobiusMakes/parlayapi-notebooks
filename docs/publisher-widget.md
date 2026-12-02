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

For a custom product that displays raw API data to customers, check the [data-use terms](https://parlay-api.com/legal/terms) for the agreement your use requires.
