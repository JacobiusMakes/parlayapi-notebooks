# Instructor notes

Give learners the two source files before they open the workflow. Ask what one row describes in each file. The observation table has a row per reading. The roster has a row per event and player.

| Observation | Row-index team | Event + player team |
| --- | --- | --- |
| O1 | Oaks | Bears |
| O2 | Ravens | Ravens |
| O3 | Bears | Bears |
| O4 | Wolves | Oaks |
| O5 | missing | missing |

Both append operations keep five rows. A row-count check alone misses the wrong assignments for O1 and O4. O1 and O3 are separate readings of P11 in E1. O4 uses the E2 roster for that player. O5 has no E2 roster record for P99.

Matching on the name alone produces a duplicate-key error in Orange because several eligible rows in Extra Data share “Jay Lee”. Matching on player ID alone also leaves P11 ambiguous across E1 and E2. In the final merge the right-side pair is unique, while repeated left-side pairs are expected. Orange may rename overlapping non-key columns when appending them. Use the observation ID and the added team column to grade the result.

Award one point for each of the following.

- States what a row represents in each table.
- Identifies both wrong row-index assignments despite the five-row result.
- Explains the ambiguity in a name or player-ID-only match.
- Produces the four known teams in order and leaves O5 missing.
- Gives a verification rule a colleague could use on a new file, including a right-side uniqueness check and review of unmatched left rows.

ParlayAPI prepared this independent lesson for educators. The exercise uses fictional observations. Orange Data Mining provides the software.
