-- Fictional worksheet. Run in a new in-memory SQLite database.
-- Two archived views of one market, then a separate closing reference.
-- All IDs below are resolved LOCAL identifiers, not a join on player names.
-- Both prices on a row belong to one observation. UTC, whole seconds.
CREATE TEMP TABLE ladder (
    stage TEXT NOT NULL, book TEXT NOT NULL, game TEXT NOT NULL,
    athlete TEXT NOT NULL, market TEXT NOT NULL, period TEXT NOT NULL,
    rules TEXT NOT NULL, line REAL NOT NULL, over_us, under_us,
    observed TEXT NOT NULL, received TEXT NOT NULL
);

-- 18:00 and 18:05 decisions, 19:00 tip. The closing reference was
-- observed before tip but imported later. Never use it as an input.
INSERT INTO ladder VALUES
 ('early','A','g7','p17','points','game','OT',24.5,-105,-115,'2026-12-01T17:59:55Z','2026-12-01T17:59:57Z'),
 ('early','A','g7','p17','points','game','OT',34.5,+500,-750,'2026-12-01T17:59:55Z','2026-12-01T17:59:57Z'),
 ('early','B','g7','p17','points','game','OT',24.5,-110,-110,'2026-12-01T17:59:56Z','2026-12-01T17:59:58Z'),
 ('early','B','g7','p17','points','game','OT',34.5,+600,-900,'2026-12-01T17:59:56Z','2026-12-01T18:00:02Z'),
 ('entry','A','g7','p17','points','game','OT',24.5,-110,-110,'2026-12-01T18:04:55Z','2026-12-01T18:04:57Z'),
 ('entry','A','g7','p17','points','game','OT',34.5,+450,-650,'2026-12-01T18:04:55Z','2026-12-01T18:04:57Z'),
 ('entry','B','g7','p17','points','game','OT',24.5,-110,-110,'2026-12-01T18:04:56Z','2026-12-01T18:04:58Z'),
 ('entry','B','g7','p17','points','game','OT',34.5,+650,-1000,'2026-12-01T18:04:56Z','2026-12-01T18:04:58Z'),
 ('close','A','g7','p17','points','game','OT',24.5,-120,+100,'2026-12-01T18:59:50Z','2026-12-01T19:02:01Z'),
 ('close','A','g7','p17','points','game','OT',34.5,+350,-500,'2026-12-01T18:59:50Z','2026-12-01T19:02:01Z'),
 ('close','B','g7','p17','points','game','OT',24.5,-115,-105,'2026-12-01T18:59:52Z','2026-12-01T19:02:01Z'),
 ('close','B','g7','p17','points','game','OT',35.5,+750,-1100,'2026-12-01T18:59:52Z','2026-12-01T19:02:01Z');

-- These are separate pulls. Do not carry an absent line forward.
CREATE TEMP VIEW rungs AS
WITH windows(stage, starts, ends) AS (VALUES
 ('early','2026-12-01T17:55:00Z','2026-12-01T18:00:00Z'),
 ('entry','2026-12-01T18:00:00Z','2026-12-01T18:05:00Z'),
 ('close','2026-12-01T18:05:00Z','2026-12-01T19:00:00Z')),
books(book) AS (VALUES ('A'), ('B')),
lines(line) AS (VALUES (24.5), (34.5)),
cells AS (
 SELECT w.stage,b.book,t.line,COUNT(q.book) AS n,
        MIN(q.over_us) AS o,MIN(q.under_us) AS u,
        MIN(q.observed) AS seen,MIN(q.received) AS arrived,w.starts,w.ends
 FROM windows w CROSS JOIN books b CROSS JOIN lines t
 LEFT JOIN ladder q ON q.stage=w.stage AND q.book=b.book AND q.line=t.line
    AND q.game='g7' AND q.athlete='p17' AND q.market='points'
    AND q.period='game' AND q.rules='OT'
 GROUP BY w.stage,b.book,t.line,w.starts,w.ends
),
flags AS (
 SELECT *,CASE WHEN n=0 THEN 'missing'
           WHEN n<>1 THEN 'ambiguous'
           WHEN strftime('%Y-%m-%dT%H:%M:%SZ',seen,'+0 seconds') IS NOT seen
             OR strftime('%Y-%m-%dT%H:%M:%SZ',arrived,'+0 seconds') IS NOT arrived
             OR seen>arrived OR seen<=starts OR seen>=ends THEN 'clock'
           WHEN stage<>'close' AND arrived>ends THEN 'late'
           WHEN o IS NULL OR u IS NULL THEN 'one or both sides missing'
           WHEN typeof(o)<>'integer' OR typeof(u)<>'integer'
             OR o BETWEEN -99 AND 99 OR u BETWEEN -99 AND 99 THEN 'invalid'
           ELSE 'paired' END AS status
 FROM cells
),
probabilities AS (
 SELECT *,CASE WHEN status='paired' THEN
          CASE WHEN o>0 THEN 100.0/(100.0+o) ELSE (-1.0*o)/(100.0-o) END END AS po,
          CASE WHEN status='paired' THEN
          CASE WHEN u>0 THEN 100.0/(100.0+u) ELSE (-1.0*u)/(100.0-u) END END AS pu
 FROM flags
)
SELECT stage,book,line,status,seen,arrived,po,po/(po+pu) AS fair_over
FROM probabilities;

-- Only subtract tails from the same source observation. Withhold inversions.
SELECT a.stage,a.book,b.status AS over_34_5,
       ROUND(100*a.fair_over,2) AS pct_25_plus,
       ROUND(100*b.fair_over,2) AS pct_35_plus,
       CASE WHEN a.seen=b.seen AND a.fair_over>=b.fair_over
            THEN ROUND(100*(a.fair_over-b.fair_over),2) END AS pct_25_to_34
FROM rungs a JOIN rungs b USING(stage,book)
WHERE a.line=24.5 AND b.line=34.5 AND a.stage IN ('early','entry')
ORDER BY a.stage,a.book;

-- A missing exact close stays visible. CLV convention here is a
-- percentage-point difference, not the return on a wager.
SELECT e.book,e.line,e.status AS entry_status,c.status AS close_status,
       ROUND(100*e.po,2) AS break_even_pct,
       ROUND(100*c.fair_over,2) AS close_pct,
       ROUND(100*(c.fair_over-e.po),2) AS clv_points
FROM rungs e JOIN rungs c USING(book,line)
WHERE e.stage='entry' AND c.stage='close'
ORDER BY e.book,e.line;
