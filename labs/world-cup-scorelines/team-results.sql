WITH picked AS (
  SELECT *, team1 = trim(:team) AS first_side
  FROM matches
  WHERE CAST(tournament AS TEXT) = trim(:edition)
    AND trim(:team) IN (team1, team2)
)
SELECT match_date,
       coalesce(group_name, stage) AS round,
       CASE WHEN first_side THEN team2 ELSE team1 END AS opponent,
       CASE WHEN first_side THEN regulation1 || '-' || regulation2
            ELSE regulation2 || '-' || regulation1 END AS regulation,
       CASE WHEN first_side THEN extra_time1 || '-' || extra_time2
            ELSE extra_time2 || '-' || extra_time1 END AS after_extra_time,
       CASE WHEN first_side THEN shootout1 || '-' || shootout2
            ELSE shootout2 || '-' || shootout1 END AS penalties,
       CASE WHEN winner IS NULL THEN 'Draw'
            WHEN winner = trim(:team) THEN 'Won' ELSE 'Lost' END AS result,
       source_row
FROM picked
ORDER BY match_date, source_row
