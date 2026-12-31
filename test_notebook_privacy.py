"""Offline execution and network-spy tests; no real keys or API requests."""
import contextlib
import getpass
import io
import json
import os
from pathlib import Path
import socket
import unittest
from unittest.mock import patch

import requests
import pandas as pd

ROOT = Path(__file__).parent
NOTEBOOKS = sorted(ROOT.glob('*.ipynb'))
CANARY = 'TEST_ONLY_NOT_A_REAL_KEY'


def cells(path):
    return json.loads(path.read_text())['cells']


def run_cell(cell, namespace):
    exec(compile(''.join(cell['source']), '<notebook-cell>', 'exec'), namespace)


class Response:
    status_code = 200
    def __init__(self, payload):
        self.payload = payload
    def __enter__(self):
        return self
    def __exit__(self, *args):
        pass
    def iter_content(self, size):
        yield json.dumps(self.payload).encode()


class NotebookPrivacyTests(unittest.TestCase):
    def test_default_run_all_has_no_network_prompts_or_files(self):
        for path in NOTEBOOKS:
            with self.subTest(notebook=path.name):
                namespace = {'display': lambda *args, **kwargs: None}
                output = io.StringIO()
                with patch.dict(os.environ, {'PARLAYAPI_KEY': CANARY, 'PARLAY_API_KEY': CANARY}), \
                     patch.object(requests.sessions.Session, 'request', side_effect=AssertionError('Unexpected network')) as network, \
                     patch.object(socket.socket, 'connect', side_effect=AssertionError('Unexpected socket')), \
                     patch.object(getpass, 'getpass', side_effect=AssertionError('Unexpected key prompt')) as prompt, \
                     patch.object(pd.DataFrame, 'to_csv', side_effect=AssertionError('Unexpected CSV export')), \
                     contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
                    for cell in cells(path):
                        if cell['cell_type'] == 'code':
                            run_cell(cell, namespace)
                self.assertEqual(network.call_count, 0)
                self.assertEqual(prompt.call_count, 0)
                self.assertNotIn(CANARY, output.getvalue())
                if path.name == 'primera-consulta-nba.ipynb':
                    self.assertEqual(namespace['MODO'], 'ejemplo')
                    self.assertNotIn('_runtime_key', namespace)
                    self.assertNotIn('SAVE_PRIVATE_CSV', namespace)
                else:
                    self.assertIsNone(namespace['_runtime_key'])
                    self.assertFalse(namespace['SAVE_PRIVATE_CSV'])

    def test_demo_is_explicit_anonymous_and_ignores_environment_key(self):
        for path in NOTEBOOKS:
            notebook_cells = cells(path)
            fetch = next((c for c in notebook_cells if 'def fetch_odds(' in ''.join(c['source'])), None)
            if fetch is None:
                continue
            with self.subTest(notebook=path.name):
                namespace = {'display': lambda *args: None}
                with contextlib.redirect_stdout(io.StringIO()):
                    run_cell(notebook_cells[1], namespace)
                # Compile only definitions, leaving the actual request under test explicit.
                import ast
                tree = ast.parse(''.join(fetch['source']))
                tree.body = [node for node in tree.body if isinstance(node, ast.FunctionDef)]
                exec(compile(tree, '<fetch-definition>', 'exec'), namespace)
                namespace['MODE'] = 'demo'
                with patch.dict(os.environ, {'PARLAYAPI_KEY': CANARY, 'PARLAY_API_KEY': CANARY}), \
                     patch.object(requests, 'request', return_value=Response({'demo': True, 'events': []})) as network, \
                     patch.object(getpass, 'getpass', side_effect=AssertionError('Demo asked for key')):
                    self.assertEqual(namespace['fetch_odds'](), [])
                self.assertEqual(network.call_count, 1)
                args, kwargs = network.call_args
                self.assertTrue(args[1].startswith('https://parlay-api.com/v1/try/'))
                self.assertNotIn('X-API-Key', kwargs['headers'])
                self.assertFalse(kwargs['allow_redirects'])

    def test_account_mode_prompts_only_when_explicit_request_runs(self):
        namespace = {}
        with contextlib.redirect_stdout(io.StringIO()):
            run_cell(cells(NOTEBOOKS[0])[1], namespace)
        with patch.object(requests, 'request') as network, patch.object(getpass, 'getpass') as prompt:
            with self.assertRaises(RuntimeError):
                namespace['request_json']('/v1/sports/baseball_mlb/odds', account=True)
            network.assert_not_called()
            prompt.assert_not_called()
        namespace['MODE'] = 'account'
        with patch.object(requests, 'request', return_value=Response([])) as network, \
             patch.object(getpass, 'getpass', return_value=CANARY) as prompt:
            namespace['request_json']('/v1/sports/baseball_mlb/odds', account=True)
        prompt.assert_called_once()
        self.assertEqual(network.call_count, 1)
        args, kwargs = network.call_args
        self.assertNotIn(CANARY, args[1])
        self.assertEqual(kwargs['headers']['X-API-Key'], CANARY)
        self.assertFalse(kwargs['allow_redirects'])

    def test_moneyline_lessons_follow_mode_and_selected_sport(self):
        for path in sorted(ROOT.glob("0[235]-*.ipynb")):
            polling = path.name.startswith("03-")
            for mode in ("demo", "account"):
                for override in (None, "icehockey_nhl"):
                    sport = override or "basketball_nba"
                    with self.subTest(lesson=path.name, mode=mode, sport=sport):
                        ns = {"display": lambda *args: None}
                        private = mode == "account"
                        payload = [] if private else {"demo": True, "events": []}
                        out = io.StringIO()
                        with patch.object(requests, "request", return_value=Response(payload)) as calls, \
                             patch.object(getpass, "getpass", return_value=CANARY) as prompt, \
                             patch("time.sleep"), contextlib.redirect_stdout(out):
                            for cell in cells(path):
                                if cell["cell_type"] != "code":
                                    continue
                                code = "".join(cell["source"])
                                code = code.replace('MODE = "offline"', f'MODE = "{mode}"')
                                if override:
                                    code = code.replace('SPORT = "basketball_nba"', f'SPORT = "{sport}"')
                                if polling:
                                    code = code.replace("RUN_POLLING = False", "RUN_POLLING = True")
                                exec(code, ns)
                        self.assertEqual(calls.call_count, 5 if polling else 1)
                        self.assertEqual(prompt.call_count, int(private))
                        self.assertNotIn(CANARY, out.getvalue())
                        route = "sports" if private else "try"
                        for call in calls.call_args_list:
                            self.assertEqual(call.args, ("GET", f"https://parlay-api.com/v1/{route}/{sport}/odds"))
                            self.assertFalse(call.kwargs["allow_redirects"])
                            self.assertEqual(call.kwargs["headers"].get("X-API-Key"), CANARY if private else None)
                            if private:
                                self.assertEqual(call.kwargs["params"],
                                                 {"markets": "h2h", "regions": "us", "oddsFormat": "american"})
                            else:
                                self.assertIsNone(call.kwargs["params"])

    def test_polling_stops_on_refusal_without_reporting_an_empty_board(self):
        lesson = cells(ROOT / "03-line-movement.ipynb")
        for status in (403, 429):
            with self.subTest(status=status):
                refused = Response({})
                refused.status_code = status
                out = io.StringIO()
                ns = {}
                with patch.object(requests, "request", return_value=refused) as calls, \
                     patch.object(getpass, "getpass", return_value=CANARY), \
                     patch("time.sleep") as sleep, contextlib.redirect_stdout(out):
                    run_cell(lesson[1], ns)
                    ns.update(MODE="account", RUN_POLLING=True)
                    run_cell(lesson[2], ns)
                    run_cell(lesson[4], ns)
                self.assertEqual(calls.call_count, 1)
                sleep.assert_not_called()
                self.assertIn(str(status), out.getvalue())
                self.assertNotIn("not on the board", out.getvalue())
                self.assertNotIn(CANARY, out.getvalue())

    def test_quickstart_reconfiguration_clears_fictional_results(self):
        lesson = cells(ROOT / '01-quickstart.ipynb')
        tables = []
        ns = {'display': tables.append}
        with contextlib.redirect_stdout(io.StringIO()), patch.object(requests, 'request') as network:
            for i in (1, 2, 4, 6):
                run_cell(lesson[i], ns)
            self.assertEqual(len(ns['best']), 2)
            tables.clear()
            setup = ''.join(lesson[1]['source']).replace('MODE = "offline"', 'MODE = "account"')
            run_cell({'source': [setup]}, ns)
            run_cell(lesson[6], ns)
            self.assertFalse(tables, 'A comparison appeared without an account request')
            self.assertNotIn('best', ns)
            network.assert_not_called()

    def test_quickstart_refusal_clears_previous_export_and_leaders(self):
        lesson = cells(ROOT / '01-quickstart.ipynb')
        ns = {'display': lambda _: None}
        fixture = [{'id': 'test', 'sport_key': 'basketball_nba', 'home_team': 'A',
                    'away_team': 'B', 'bookmakers': [{'key': 'sample', 'markets': [
                        {'key': 'h2h', 'outcomes': [{'name': 'A', 'price': 110}]}]}]}]
        refused = Response({})
        refused.status_code = 403
        with contextlib.redirect_stdout(io.StringIO()), patch.object(getpass, 'getpass', return_value=CANARY), \
                patch.object(requests, 'request', side_effect=[Response(fixture), refused]) as net, \
                patch('tempfile.NamedTemporaryFile') as output:
            run_cell(lesson[1], ns)
            ns.update(MODE='account', SAVE_PRIVATE_CSV=True)
            for i in (2, 4, 6):
                run_cell(lesson[i], ns)
            self.assertEqual(len(ns['best']), 1)
            for i in (2, 8):
                run_cell(lesson[i], ns)
            output.assert_not_called()
            self.assertNotIn('best', ns)
            self.assertEqual(net.call_count, 2)

    def test_quickstart_helper_uses_one_market_by_default(self):
        lesson = cells(ROOT / '01-quickstart.ipynb')
        ns = {}
        with contextlib.redirect_stdout(io.StringIO()), patch.object(getpass, 'getpass', return_value=CANARY), \
                patch.object(requests, 'request', return_value=Response([])) as net:
            run_cell(lesson[1], ns)
            run_cell(lesson[2], ns)
            ns.update(MODE='account')
            ns['fetch_odds']()
            ns['fetch_odds'](markets='h2h,spreads,totals')
            self.assertTrue(all(c.kwargs["params"]["regions"] == "us" for c in net.call_args_list))
            self.assertEqual([call.kwargs['params']['markets'] for call in net.call_args_list],
                             ['h2h', 'h2h,spreads,totals'])

    def test_quickstart_mode_switch_keeps_the_selected_sport(self):
        setup, fetch = cells(ROOT / "01-quickstart.ipynb")[1:3]
        for override in (None, "icehockey_nhl"):
            sport = override or "basketball_nba"
            namespace = {}
            for mode in ("demo", "account"):
                with self.subTest(mode=mode, sport=sport):
                    # Re-run the configuration as a reader would, changing just MODE.
                    source = "".join(setup["source"]).replace('MODE = "offline"', f'MODE = "{mode}"')
                    if override:
                        source += f'\nSPORT = "{override}"\n'
                    private = mode == "account"
                    payload = [] if private else {"demo": True, "events": []}
                    out = io.StringIO()
                    with contextlib.redirect_stdout(out), \
                         patch.object(getpass, "getpass", return_value=CANARY) as prompt, \
                         patch.object(requests, "request", return_value=Response(payload)) as network:
                        run_cell({"source": [source]}, namespace)
                        run_cell(fetch, namespace)
                    network.assert_called_once()
                    route = "sports" if private else "try"
                    self.assertEqual(network.call_args.args, ("GET", f"https://parlay-api.com/v1/{route}/{sport}/odds"))
                    opts = network.call_args.kwargs
                    self.assertEqual(prompt.call_count, int(private))
                    self.assertEqual(opts["headers"].get("X-API-Key"), CANARY if private else None)
                    if private:
                        self.assertEqual(opts["params"]["markets"], "h2h")
                        self.assertIn(f"Account request for {sport} (h2h)", out.getvalue())
                    else:
                        self.assertIsNone(opts["params"])
                    self.assertNotIn(CANARY, out.getvalue())

    def test_first_request_uses_one_market_and_distinguishes_failure_from_empty(self):
        setup, fetch = cells(ROOT / "01-quickstart.ipynb")[1:3]
        for status in (200, 403):
            with self.subTest(status=status):
                out = io.StringIO()
                namespace = {}
                response = Response([])
                response.status_code = status
                with contextlib.redirect_stdout(out):
                    run_cell(setup, namespace)
                    namespace.update(MODE="account", SPORT="basketball_nba")
                    with patch.object(getpass, "getpass", return_value=CANARY), \
                         patch.object(requests, "request", return_value=response) as network:
                        run_cell(fetch, namespace)
                network.assert_called_once()
                self.assertEqual(network.call_args.kwargs["params"]["markets"], "h2h")
                self.assertNotIn(CANARY, out.getvalue())
                self.assertEqual("Returned 0 basketball_nba events" in out.getvalue(), status == 200)
                self.assertEqual("HTTP 403" in out.getvalue(), status == 403)

    def test_price_comparison_skips_unidentified_or_unpriced_outcomes(self):
        compare = cells(ROOT / "01-quickstart.ipynb")[6]
        row = dict(event_id="fixture", bookmaker="practice", market="h2h",
                   outcome="Comets", price=-115, home_team="Comets", away_team="Owls")
        for valid in ([], [row]):
            with self.subTest(valid=bool(valid)):
                seen = []
                invalid = [dict(row, price=p) for p in (None, 0, True, float("inf"), -8, "120")]
                invalid += [dict(row, **{field: ""}) for field in ("event_id","bookmaker","outcome")]
                with contextlib.redirect_stdout(io.StringIO()):
                    run_cell(compare, {"comparison_rows": pd.DataFrame(invalid + valid),
                                       "MODE": "demo", "display": seen.append})
                self.assertEqual(seen[-1]["price"].tolist(), [-115] if valid else [])

    def test_error_messages_do_not_echo_provider_or_key(self):
        namespace = {}
        with contextlib.redirect_stdout(io.StringIO()):
            run_cell(cells(NOTEBOOKS[0])[1], namespace)
        namespace['MODE'] = 'account'
        namespace['_runtime_key'] = CANARY
        with patch.object(requests, 'request', side_effect=requests.RequestException('provider echoed ' + CANARY)):
            with self.assertRaises(RuntimeError) as error:
                namespace['request_json']('/v1/sports/baseball_mlb/odds', account=True)
        self.assertNotIn(CANARY, str(error.exception))
        response = Response({})
        response.status_code = 302
        with patch.object(requests, 'request', return_value=response) as network:
            with self.assertRaisesRegex(RuntimeError, 'HTTP 302'):
                namespace['request_json']('/v1/sports/baseball_mlb/odds', account=True)
        self.assertEqual(network.call_count, 1)

    def test_quickstart_keeps_practice_rows_out_of_the_api_dataframe(self):
        cell = cells(ROOT / '01-quickstart.ipynb')[4]
        for mode in ('offline', 'demo', 'account'):
            with self.subTest(mode=mode):
                tables = []
                namespace = {'events': [], 'MODE': mode, 'display': tables.append}
                with contextlib.redirect_stdout(io.StringIO()) as output:
                    run_cell(cell, namespace)
                self.assertTrue(namespace['df'].empty)
                self.assertEqual(len(tables), 1)
                if mode == 'offline':
                    self.assertIn('Fictional', output.getvalue())
                    self.assertEqual(tables[0]['outcome'].tolist(), ['Comets', 'Owls'] * 2)
                else:
                    self.assertTrue(tables[0].empty)
                    self.assertNotIn('Fictional', output.getvalue())

                run_cell(cells(ROOT / '01-quickstart.ipynb')[6], namespace)
                if mode == 'offline':
                    best = namespace['best'][['outcome', 'bookmaker', 'price', 'books_compared']]
                    self.assertEqual(list(best.itertuples(index=False, name=None)), [
                        ('Comets', 'south-book', -110, 2), ('Owls', 'north-book', 105, 2)
                    ])
                else:
                    self.assertNotIn('best', namespace)
                self.assertTrue(namespace['df'].empty)

    def test_quickstart_keeps_tied_books_and_excludes_conflicting_quotes(self):
        compare = cells(ROOT / '01-quickstart.ipynb')[6]
        row = dict(event_id='game', home_team='Comets', away_team='Owls', market='h2h', outcome='Owls')
        quotes = [('a', 100), ('a', 100), ('b', -100), ('c', 115), ('c', 125), ('d', 900)]
        frame = pd.DataFrame([dict(row, bookmaker=b, price=p) for b, p in quotes])
        ns = dict(comparison_rows=frame, MODE='demo', display=lambda _: None)
        with contextlib.redirect_stdout(io.StringIO()):
            run_cell(compare, ns)
        self.assertEqual(ns['best']['bookmaker'].tolist(), ['a', 'b'])
        self.assertEqual(ns['best']['books_compared'].tolist(), [2, 2])

    def test_quickstart_preserves_source_times_and_labels_processing_time(self):
        import ast
        from datetime import datetime, timezone
        cell = cells(ROOT / '01-quickstart.ipynb')[4]
        tree = ast.parse(''.join(cell['source']))
        tree.body = [node for node in tree.body if isinstance(node, ast.FunctionDef)]
        namespace = {'pd': pd, 'datetime': datetime, 'timezone': timezone}
        exec(compile(tree, '<flatten-definition>', 'exec'), namespace)
        # Structural unit fixture only: no real teams, prices, or API observations.
        source_book = '2026-01-01T00:00:00Z'
        source_market = 'unparsed-source-marker'
        events = [
            {'id': 'unit-present', 'bookmakers': [
                {'key': 'unit-book', 'last_update': source_book, 'markets': [
                    {'key': 'h2h', 'last_update': source_market, 'outcomes': [{'name': 'Unit side'}]}]}]},
            {'id': 'unit-missing', 'bookmakers': [
                {'key': 'unit-book', 'markets': [{'key': 'h2h', 'outcomes': [{'name': 'Unit side'}]}]}]},
        ]
        rows = namespace['flatten'](events)
        self.assertEqual(rows.iloc[0]['bookmaker_last_update'], source_book)
        self.assertEqual(rows.iloc[0]['market_last_update'], source_market)
        self.assertTrue(pd.isna(rows.iloc[1]['bookmaker_last_update']))
        self.assertTrue(pd.isna(rows.iloc[1]['market_last_update']))
        self.assertIn('processed_at', rows.columns)
        self.assertNotIn('fetched_at', rows.columns)
        self.assertNotEqual(rows.iloc[0]['processed_at'], source_book)
        import csv
        exported = list(csv.DictReader(io.StringIO(rows.to_csv(index=False))))
        self.assertEqual(exported[0]['bookmaker_last_update'], source_book)
        self.assertEqual(exported[0]['market_last_update'], source_market)
        self.assertEqual(exported[1]['bookmaker_last_update'], '')
        self.assertEqual(exported[1]['market_last_update'], '')

    def test_refusal_and_empty_board_say_what_to_do(self):
        setup, fetch = cells(ROOT / "01-quickstart.ipynb")[1:3]
        empty = {"demo": True, "events": [], "try_sport": "basketball_ncaab"}
        for status, payload, mode, words in (
                (401, {}, "account", "key was not accepted"),
                (403, {}, "account", "credits may be used up"),
                (429, {}, "demo", "Too many requests"),
                (200, empty, "demo", 'set SPORT = "basketball_ncaab"'),
                (200, empty, "demo", "out of season or between games")):
            with self.subTest(status=status, words=words):
                response = Response(payload)
                response.status_code = status
                namespace, out = {}, io.StringIO()
                with contextlib.redirect_stdout(out), \
                     patch.object(getpass, "getpass", return_value=CANARY), \
                     patch.object(requests, "request", return_value=response):
                    run_cell(setup, namespace)
                    namespace["MODE"] = mode
                    run_cell(fetch, namespace)
                self.assertIn(words, out.getvalue())
                self.assertNotIn(CANARY, out.getvalue())

    def test_published_notebooks_have_no_outputs_or_literal_keys(self):
        import ast
        for path in NOTEBOOKS:
            nb = json.loads(path.read_text())
            self.assertTrue(nb['metadata']['colab']['private_outputs'])
            for cell in nb['cells']:
                if cell['cell_type'] != 'code':
                    continue
                self.assertEqual(cell.get('outputs'), [])
                self.assertIsNone(cell.get('execution_count'))
                for node in ast.walk(ast.parse(''.join(cell['source']))):
                    if isinstance(node, ast.Assign) and isinstance(node.value, ast.Constant):
                        for target in node.targets:
                            if isinstance(target, ast.Name) and target.id in {'API_KEY', '_runtime_key'}:
                                self.assertIn(node.value.value, (None, ''))


if __name__ == '__main__':
    unittest.main()
