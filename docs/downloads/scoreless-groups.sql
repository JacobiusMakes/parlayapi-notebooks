-- Download world-cup-matches.parquet to the current directory, then run in DuckDB.
SELECT tournament,
       count(*) FILTER (WHERE regulation1 = 0 AND regulation2 = 0) AS scoreless,
       count(*) AS matches_played,
       round(100.0 * scoreless / matches_played, 1) AS percent_scoreless
FROM read_parquet('world-cup-matches.parquet')
WHERE stage = 'Group'
GROUP BY tournament
ORDER BY tournament;
