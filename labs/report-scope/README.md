# Check a sports-data report against its brief

A feed can return a real price for a different game, market, period or time. This packet gives your team 25 fictional reporting tasks and 75 records to classify. Its example fields are invented for the exercises. They do not describe a provider's response schema.

[Download and unzip the practice packet](https://jacobiusmakes.github.io/parlayapi-notebooks/downloads/report-scope-practice.zip). Open `cases.json` and `my-answers.json` side by side in a text editor. Every task specifies the piece of work the row must support. For each record ID enter one decision.

- **use** when the supplied evidence meets the task.
- **reject** when a field contradicts the task or contains an invalid value.
- **hold** when a necessary fact is missing and the answer remains open.

Discuss what single field would change your decision. A missing price may be a valid finding when the report specifically asks what a scoped query returned. Missing data has meaning only in relation to the task.

From the extracted directory run `python3 grade.py my-answers.json`. Python's standard library is sufficient. A partial answer sheet is allowed. The grader reports unanswered items separately. `answer-key.json` explains every choice. You can also [read the examples and explanations in your browser](https://jacobiusmakes.github.io/parlayapi-notebooks/report-scope-practice/).

For repository maintainers, the examples live in `docs/_data/report_cases.json`. Run `python3 labs/report-scope/build_packet.py` to rebuild the downloadable copy. Add `--check` to check reproducibility.
