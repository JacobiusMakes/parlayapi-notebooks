# API integration checkpoints

Try the [browser exercises](https://jacobiusmakes.github.io/parlayapi-notebooks/integration-checkpoints/) or [download the offline kit](https://jacobiusmakes.github.io/parlayapi-notebooks/downloads/integration-checkpoints.zip). The kit contains 25 invented setup problems, 75 input records and worksheets for four roles. Node.js 18 or newer runs the examples without packages or network access.

From the root of this checkout or the unzipped kit, compare a wrong market with the one the brief requested.

```sh
node labs/integration-checkpoints/run.cjs --list
node labs/integration-checkpoints/run.cjs market-scope initial
node labs/integration-checkpoints/run.cjs market-scope corrected
node labs/integration-checkpoints/run.cjs market-scope missing
```

The three results are `blocked`, `passed`, and `unverified`. Use the same command with `stream-gap` to inspect a missing event or `write-timeout` to reconcile a simulated write. Each decision states its evidence limit.

To try a variation, edit a copy of a **fictional** record in the kit and pass its filename with `--file`. Results print the decision and its explanation. The runner does not display the provided values or transmit the record. For example:

```sh
node labs/integration-checkpoints/run.cjs market-scope --file fixtures/market-scope/initial.json
```

The `worksheets/` directory in the kit contains a quickstart, troubleshooting branch, fixture walkthrough, progress view, missing-input specimen, environment comparison, help packet, teammate replay, return path and observation record for each role. The browser uses the same decision functions and worksheet renderer as the offline kit.
