# Who played for which team?

You are checking a box-score report from two fictional scrimmages. Two players share the name Jay Lee. One player appears in both scrimmages and plays for a different team in each. Your job is to attach the right team to each observation and identify any observation you cannot resolve.

Allow about 15 minutes. Use Orange Data Mining 3.41.0. The exercise runs locally and needs no account.

1. Extract the entire ZIP into one folder. Open `team-joins.ows` in Orange. Keep both CSV files beside the workflow. The two CSV File Import widgets read the five observations and four roster entries. If you moved a file separately, use its import widget to locate it again.
2. Open **Merge Data**. Select **Append columns from Extra data**. Under **Row matching**, choose **Row index** on both sides. Open the output **Data Table**. Record the row count and the team assigned to O1 and O4. Check those assignments against the two source files.
3. Replace the row-index match with `display_name` on both sides. Record the duplicate-key message and whether Merge Data produces a table. Identify the roster entries that make “Jay Lee” ambiguous.
4. Set the first match to `event_id` on both sides. Add a second matching condition with **+** and select `player_id` on both sides. Record the five output rows in observation order. Explain why O1 and O3 should both remain and why O5 has no matching team.

For a final check, predict what happens if you match by player ID alone. Test it, then restore the two-column match before saving your own copy.

The source tables are invented for teaching. [Orange Merge Data documentation](https://orangedatamining.com/widget-catalog/transform/mergedata/) · [Instructor answers](instructor.md)
