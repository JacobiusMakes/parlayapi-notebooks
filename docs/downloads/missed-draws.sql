-- Run in DuckDB beside the downloaded world-cup-matches.parquet file.
-- Find tied regulation scores that a winner-only classifier would mislabel.
-- Team order follows the source. X means level after regulation, including stoppage time.
SELECT tournament, source_row, match_date, stage, team1, team2,
       regulation1, regulation2, 'X' AS expected_90,
       winner AS eventual_winner, decision
FROM read_parquet('world-cup-matches.parquet')
WHERE regulation1 = regulation2 AND winner IS NOT NULL
ORDER BY tournament, source_row;
