# Baseball moneyline and run line in JavaScript

The Chicago Cubs won the deciding game of the 2016 World Series 8–7 in ten innings. Grade two example full-game markets against that final or switch to a hypothetical score. Each market has its own pair of invented prices. [MLB’s recap](https://www.mlb.com/video/recap-chc-8-cle-7-f-10-c1211083783)

[Open the scorecard](https://jacobiusmakes.github.io/parlayapi-notebooks/baseball-run-line/). The controls run in your browser. They use the ES module from the [ParlayAPI 0.5.0 release](https://github.com/JacobiusMakes/parlay-api-js/releases/tag/v0.5.0). The SDK license is included in this directory.

[Edit the example in LiveCodes](https://livecodes.io/?config=https%3A%2F%2Fjacobiusmakes.github.io%2Fparlayapi-notebooks%2Fbaseball-run-line%2Fplayground.json&editor=codejar&welcome=false). Change Chicago’s score from 8 to 9, then try −110 for both fictional moneyline prices. The preview runs the same grading code and released SDK as the scorecard.

Run locally with Node.js 18 or later. There are no install steps.

```sh
npm test
npm start
```

Open the printed local address. `markets.js` grades the score and calls `devig` on the two sides of each market. Change a price in the page to recalculate. The example creates no API client and needs no account or credentials.
