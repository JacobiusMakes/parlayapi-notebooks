CREATE VIEW standings AS
WITH scenarios(scenario, last_matchday) AS (
    VALUES ('after_33', 33), ('final', 34), ('dortmund_extra_goal', 34)
), scores AS (
    SELECT scenario, home, away, away_goals,
           home_goals + CASE
             WHEN scenario = 'dortmund_extra_goal' AND matchday = 34
              AND home = 'Borussia Dortmund' AND away = '1. FSV Mainz 05' THEN 1
             ELSE 0 END AS home_goals
    FROM fixtures JOIN scenarios ON matchday <= last_matchday
), appearances(scenario, team, scored, conceded) AS (
    SELECT scenario, home, home_goals, away_goals FROM scores
    UNION ALL
    SELECT scenario, away, away_goals, home_goals FROM scores
)
SELECT scenario, team, COUNT(*) AS played,
       SUM(scored > conceded) AS wins, SUM(scored = conceded) AS draws,
       SUM(scored < conceded) AS losses, SUM(scored) AS goals_for,
       SUM(conceded) AS goals_against, SUM(scored - conceded) AS goal_difference,
       SUM(CASE WHEN scored > conceded THEN 3 WHEN scored = conceded THEN 1 ELSE 0 END) AS points
FROM appearances GROUP BY scenario, team;

CREATE VIEW title_race AS
SELECT scenario, team, played, points, goal_difference
FROM standings
WHERE team IN ('FC Bayern München', 'Borussia Dortmund')
ORDER BY CASE scenario WHEN 'after_33' THEN 1 WHEN 'final' THEN 2 ELSE 3 END,
         points DESC, goal_difference DESC;
