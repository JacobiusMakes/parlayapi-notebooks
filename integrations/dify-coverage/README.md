# Experimental Dify integration: private prop coverage

Use a fictional example to learn how a Dify tool can check one bookmaker and market before you connect your own API account. This tool returns counts, observation/write ages and incomplete-response warnings. It never emits prices, participant names or raw source rows.

## Run the packaged demo with Dify

Download [ParlayAPI Coverage 0.0.1](https://github.com/JacobiusMakes/parlayapi-notebooks/releases/tag/dify-coverage-dev-0.0.1). The release contains the plugin package for local development. The demo runs without an account, model or ParlayAPI key.

On macOS or Linux, install Python 3.12, uv and the [official Dify plugin CLI](https://github.com/langgenius/dify-plugin-daemon/releases/tag/0.6.16). With the CLI executable named `dify` on your path, run the following command from the download directory. The first launch installs the plugin's Python dependencies.

```sh
PYTHON_INTERPRETER_PATH="$(command -v python3.12)" UV_PATH="$(command -v uv)" dify plugin run parlayapi_coverage-0.0.1.difypkg --mode stdio --response-format json
```

After `plugin_ready`, paste this single line and press Enter:

```json
{"invoke_id":"demo","type":"tool","action":"invoke_tool","request":{"user_id":"fixture-user","provider":"parlayapi","tool":"props_coverage","credentials":{},"tool_parameters":{"mode":"demo"}}}
```

Find `synthetic: true` and `observed_selection_count: 1` in the JSON result. The single fictional selection belongs to the `method_of_victory_ko_tko` market. Stop the runner with Ctrl-C. The packaged tool also reports a missing key for Live mode, rejects an unknown mode and accepts an empty provider credential for Demo. Hosted workspace installation and Marketplace review are pending.

## Run the fictional example locally

Use Python 3.12 in an isolated environment. From this directory:

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r plugin/requirements.txt
.venv/bin/python run_demo.py
```

The demo requires no key and makes no network requests. It returns `synthetic: true`, one fictional observed selection, and separate age summaries. These are illustrative values, not current coverage.

To run the offline regression tests:

```bash
.venv/bin/python -m pip install pytest
.venv/bin/python -m pytest -q tests
```

Tests invoke the real SDK with synthetic data and mocked HTTP. They cover malformed responses, exact market scope, duplicate identities, metadata uncertainty, key validation, response bounds and redacted errors. SDK dependencies may emit upstream warnings under pytest.

## Develop in your private Dify workspace

The runtime source is in [plugin/](plugin/README.md), with provider credentials, tool schema, manifest and [privacy disclosure](plugin/PRIVACY.md). Follow the current [official plugin development documentation](https://docs.dify.ai/en/develop-plugin/overview) to obtain the Dify CLI and connect your authorized development workspace.

Run Demo first. If you explicitly select Live, supply your own ParlayAPI key through the provider secret field. One invocation sends one bounded props request and consumes the account's applicable credits. The key-check preflight consumes no credits. Keep your workspace private and never commit credentials or real outputs. Missing or malformed paging metadata cannot establish absent coverage; a recent observation is not a recent price change.

Before publishing a Marketplace PR, the [official checklist](https://docs.dify.ai/en/develop-plugin/publishing/standards/contributor-covenant-code-of-conduct) requires: “Works end-to-end. Tested via remote debugging; production-ready.” Remote workspace testing remains outstanding.

The software is covered by this repository's MIT license. API access and data-use rights are separate. This integration grants no public redistribution or white-label data rights. [API docs](https://parlay-api.com/docs) describe service access; no full coverage or profit guarantee is implied.
