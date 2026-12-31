-- Compare two sources at one fictional snapshot. Run in a fresh in-memory database.
-- Source player codes stay text because leading zeroes can be significant.
CREATE TABLE roster_map (
    source TEXT NOT NULL,
    player_code TEXT NOT NULL,
    local_roster_id INTEGER NOT NULL,
    PRIMARY KEY (source, player_code)
);

INSERT INTO roster_map VALUES
    ('A', '007', 17), ('A', '7', 34),
    ('B', '7', 17),   ('B', '007', 34);

CREATE TABLE quotes (
    source TEXT NOT NULL,
    player_code TEXT,
    display_name TEXT,
    sport TEXT,
    event_id TEXT,
    market TEXT,
    period TEXT,
    settlement TEXT,
    line REAL,
    side TEXT,
    american_price INTEGER
);

INSERT INTO quotes VALUES
    ('A','007','J. Lee','basketball_nba','game-7','player_points','full_game','includes_ot',22.5,'over', -110),
    ('A','007','J. Lee','basketball_nba','game-7','player_points','full_game','includes_ot',22.5,'under',-105),
    ('B','7',  'J. Lee','basketball_nba','game-7','player_points','full_game','includes_ot',22.5,'over', +105),
    -- Jamie's under and an unmapped player's under both look like Jordan's by name.
    ('B','007','J. Lee','basketball_nba','game-7','player_points','full_game','includes_ot',22.5,'under',-115),
    ('B','x',  'J. Lee','basketball_nba','game-7','player_points','full_game','includes_ot',22.5,'under',-120),
    -- Each remaining row differs from the requested contract in one field.
    ('B','7','J. Lee','basketball_nba','game-8','player_points','full_game','includes_ot',22.5,'under',-125),
    ('B','7','J. Lee','basketball_nba','game-7','player_points','first_half','includes_ot',22.5,'under',-125),
    ('B','7','J. Lee','basketball_nba','game-7','player_points','full_game','regulation',22.5,'under',-125),
    ('B','7','J. Lee','basketball_nba','game-7','player_points','full_game','includes_ot',23.5,'under',-125),
    ('B','7','J. Lee','basketball_nba','game-7','player_rebounds','full_game','includes_ot',22.5,'under',-125),
    ('B','7','J. Lee','basketball_wnba','game-7','player_points','full_game','includes_ot',22.5,'under',-125);

-- For a different report, edit this target. Both input sources have already been
-- normalized to the same fixture and period vocabulary at the same snapshot.
CREATE VIEW requested AS
SELECT 'basketball_nba' AS sport, 'game-7' AS event_id, 17 AS local_roster_id,
       'player_points' AS market, 'full_game' AS period,
       'includes_ot' AS settlement, 22.5 AS line;

CREATE VIEW matching_quotes AS
SELECT q.source, q.side, q.american_price
FROM quotes AS q
JOIN roster_map AS m ON m.source = q.source AND m.player_code = q.player_code
JOIN requested AS r ON r.local_roster_id = m.local_roster_id
    AND r.sport = q.sport AND r.event_id = q.event_id AND r.market = q.market
    AND r.period = q.period AND r.settlement = q.settlement AND r.line = q.line;

-- Start with all four expected cells so a missing side remains visible.
CREATE VIEW source_prices AS
WITH sources(source) AS (VALUES ('A'), ('B')),
     sides(side) AS (VALUES ('over'), ('under')),
     cells AS (
         SELECT s.source, t.side, COUNT(q.source) AS matching_rows,
                MAX(q.american_price) AS candidate
         FROM sources AS s CROSS JOIN sides AS t
         LEFT JOIN matching_quotes AS q ON q.source = s.source AND q.side = t.side
         GROUP BY s.source, t.side
     ),
     classified AS (
         -- Check the stored value after SQLite applies integer affinity.
         -- Never use MAX to choose a winner among duplicates.
         SELECT *, CASE
             WHEN matching_rows = 0 THEN 'missing_side'
             WHEN matching_rows > 1 THEN 'ambiguous'
             WHEN candidate IS NULL THEN 'missing_price'
             WHEN typeof(candidate) <> 'integer' OR candidate BETWEEN -99 AND 99
                 THEN 'invalid_price'
             ELSE 'priced'
         END AS status
         FROM cells
     )
SELECT source, side, matching_rows, status,
       CASE WHEN status = 'priced' THEN candidate END AS american_price
FROM classified;

SELECT source, side, matching_rows, status, american_price
FROM source_prices ORDER BY source, side;

-- Emit only same-side comparisons for which both sources supplied one price.
SELECT a.side, a.american_price AS price_a, b.american_price AS price_b
FROM source_prices AS a JOIN source_prices AS b ON b.side = a.side
WHERE a.source = 'A' AND b.source = 'B' AND a.status = 'priced' AND b.status = 'priced'
ORDER BY a.side;
