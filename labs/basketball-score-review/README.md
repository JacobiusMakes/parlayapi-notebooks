# A three becomes a two

In a fictional women's pro basketball game, Mara Vale scores four points in overtime. A correction changes one regulation basket from three points to two. The notebook shows the original and revised grades for both period scopes, including totals that land exactly on the line.

[Run in molab](https://molab.marimo.io/github/JacobiusMakes/parlayapi-notebooks/blob/main/labs/basketball-score-review/score_review.py/wasm) · [Read the saved notebook](https://molab.marimo.io/github/JacobiusMakes/parlayapi-notebooks/blob/main/labs/basketball-score-review/score_review.py) · [Open the player-props checklist](https://jacobiusmakes.github.io/parlayapi-notebooks/player-props-checklist/#review-a-score-correction)

Start with Over 25.5 and include overtime. Change **First final** to **Corrected final**. Then select **Overtime points missing** and compare the two period scopes. Try **Played, scored zero** and **Did not play** to see how participation affects the report.

## Run locally

With Python 3.10 or newer and marimo installed, run the following from this folder.

```sh
python -m marimo run score_review.py
```

The notebook includes the six fictional records. It makes no sports-data requests and uses no credentials. The rules shown belong to the exercise. A real project needs the applicable event, participation, overtime and correction rules from its source.

Run the fixture checks with `python -m unittest discover -s tests`.
