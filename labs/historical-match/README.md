# Find closing odds for one football match

This notebook checks whether a single fixture has a complete set of closing home, draw and away prices. Run it in a workshop with the included fictional rows, then repeat it on an authorized local CSV. [Open in Colab](https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/labs/historical-match/closing-odds.ipynb) · [View the notebook](closing-odds.ipynb)

[Download the classroom worksheet and answer key (2-page PDF)](https://raw.githubusercontent.com/JacobiusMakes/parlayapi-notebooks/main/labs/historical-match/match-worksheet.pdf). Print the first page for participants and keep the second for discussion.

1. Run all cells with the default `SOURCE = "practice"`. Two matches share the same teams on different dates. The first is missing its closing draw price.
2. To use your own file, set `SOURCE = "local"`, point `LOCAL_CSV` at your UTF-8 CSV, and enter its division, date, home team and away team in `LOCAL_MATCH`. Keep private data on your own machine by running Jupyter locally.
3. Compare the output to the three Bet365 closing columns in the source row. The report preserves missing prices and flags ambiguous matches. The notebook includes an answer key for the practice exercise.

The practice data is invented. The field names follow [Football-Data.co.uk’s column definitions](https://www.football-data.co.uk/notes.txt). The publisher describes its free data as intended for private individuals and restricts commercial and automated uses. Check [its data-use notice](https://www.football-data.co.uk/data.php) for your project.

To evaluate a separate ParlayAPI project, record the fixture, market and fields you need in the [evaluation lab](https://parlay-api.com/tools/evaluation-lab?utm_source=github&utm_medium=workshop&utm_campaign=historical_match_classroom).
