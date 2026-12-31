# Find closing odds for one football match

This notebook checks whether a single fixture has a complete set of closing home, draw and away prices. Run it in a workshop with the included fictional rows, then repeat it on an authorized local CSV. [Open in Colab](https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/labs/historical-match/closing-odds.ipynb) · [View the notebook](closing-odds.ipynb)

[Download the classroom worksheet and answer key (2-page PDF)](https://raw.githubusercontent.com/JacobiusMakes/parlayapi-notebooks/main/labs/historical-match/match-worksheet.pdf). Print the first page for participants and keep the second for discussion.

## Try both modes with one download

[Download the football fixture workshop](https://github.com/JacobiusMakes/parlayapi-notebooks/releases/download/football-fixture-workshop-v2/football-fixture-workshop.zip). Extract the ZIP and open `closing-odds.ipynb` in a local Python 3 Jupyter notebook. The ZIP includes the worksheet and six invented rows in `season.csv`. The notebook uses Python's standard library and reads the CSV beside it. If you cloned the repository, copy [fictional-season.csv](fictional-season.csv) to `season.csv` beside the notebook before running local mode.

1. Run all cells in **practice** mode. For Harbor FC at home to Valley FC on 16 August, the closing draw is missing.
2. In the first code cell, change only `SOURCE = "practice"` to `SOURCE = "local"`. Run all cells again. The same fixture now has all three prices in the separate teaching file. Check that the source printed is `season.csv`.
3. Keep the home and away teams fixed. Change the division or date in `LOCAL_MATCH` and predict the report before rerunning. The file uses day/month/year.

| Division | Date | Answer for Harbor FC at home to Valley FC |
| --- | --- | --- |
| T0 | 16/08/2024 | One row. Closing home 2.30, draw 3.25, away 3.10. |
| T1 | 16/08/2024 | One row in a different division. Prices are 1.95, 3.55 and 4.00. |
| T0 | 23/08/2024 | One row with a missing closing draw. The 3.40 draw is from before the close. |
| T0 | 30/08/2024 | Two conflicting rows match. The report says `ambiguous` and leaves prices unresolved. |
| T0 | 06/09/2024 | Zero matching rows. This file contains no record for that fixture. |

The practice rows and the local CSV are separate fictional datasets. Their price differences teach source selection. They describe no real match or price movement.

## Use a CSV from your project

Run Jupyter locally for a private file. Set `SOURCE = "local"`, point `LOCAL_CSV` at your authorized UTF-8 CSV and enter its division, date, home team and away team in `LOCAL_MATCH`. The report reads the three closing columns from the matching fixture. Keep the pre-closing observations separate. Use comma-separated columns with decimal points. If a column is blank, keep its place. In earlier downloads, an unquoted 3,10 in the last column could be read as 3. Replace the notebook before using your own file.

The practice data is invented. The field names follow [Football-Data.co.uk’s column definitions](https://www.football-data.co.uk/notes.txt). The publisher describes its free data as intended for private individuals and restricts commercial and automated uses. Check [its data-use notice](https://www.football-data.co.uk/data.php) for your project.

## What if the draw price is missing?

Leave it blank in this dataset. To research a separate league match from five days ago, [check the archive by sport and source](https://parlay-api.com/historical-coverage) first. The date range can have gaps. Verify the fixture, book, full-time rules and all three outcomes before using a price.

The classroom files are free to use offline. For a separate ParlayAPI query, five days falls outside Free’s 48 hours. [Starter monthly](https://parlay-api.com/signup?tier=starter&billing_interval=month&utm_source=github&utm_medium=workshop&utm_campaign=football_week_lab&utm_content=five_days) includes seven days of history. Budget up to 10 credits per page of [closing odds](https://parlay-api.com/docs#historical), or up to 30 for three pages. A longer window cannot supply missing rows. The fictional matches above are only in the teaching data.

To evaluate a separate ParlayAPI project, record the fixture, market and fields you need in the [evaluation lab](https://parlay-api.com/tools/evaluation-lab?utm_source=github&utm_medium=workshop&utm_campaign=historical_match_classroom).
