"""Notebooks 06 to 08: made-up samples without a key, account mode against a made-up API."""
import contextlib
import getpass
import io
import json
import os
import socket
import statistics
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

import matplotlib
matplotlib.use('Agg')
import requests

ROOT = Path(__file__).parent
NAMES = ['06-player-line-gaps.ipynb', '07-last-three-hours.ipynb', '08-testing-a-betting-idea.ipynb']
CANARY = 'TEST_ONLY_NOT_A_REAL_KEY'


def code_cells(name):
    notebook = json.loads((ROOT / name).read_text())
    return [''.join(c['source']) for c in notebook['cells'] if c['cell_type'] == 'code']


def run(name, namespace=None, edit=lambda source: source):
    namespace = {'display': lambda *a, **k: None, **(namespace or {})}
    output = io.StringIO()
    previous = os.getcwd()
    os.chdir(ROOT)
    try:
        with contextlib.redirect_stdout(output), patch('matplotlib.pyplot.show'):
            for source in code_cells(name):
                exec(compile(edit(source), name, 'exec'), namespace)
    finally:
        os.chdir(previous)
        matplotlib.pyplot.close('all')
    return namespace, output.getvalue()


class Response:
    status_code = 200

    def __init__(self, payload, headers=None):
        self.payload, self.headers = payload, headers or {}

    def json(self):
        return self.payload


class FakeApi:
    """One made-up game yesterday, with five books moving by one step an hour."""
    BOOKS = ['draftkings', 'fanduel', 'betmgm', 'caesars', 'bet365']

    def __init__(self):
        day = datetime.now(timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0) - timedelta(days=1)
        self.start = (day + timedelta(hours=20, minutes=30)).strftime('%Y-%m-%dT%H:%M:%SZ')
        ahead = datetime.now(timezone.utc) + timedelta(days=1)
        self.next_start = ahead.strftime('%Y-%m-%dT%H:%M:%SZ')
        self.calls = []

    def __call__(self, method, url, params=None, headers=None, **kwargs):
        assert url.startswith('https://parlay-api.com/v1/') and kwargs['allow_redirects'] is False
        assert headers['X-API-Key'] == CANARY and CANARY not in url
        self.calls.append((url, params))
        if url.endswith('/closing-odds'):
            return Response([{'canonical_event_id': 'g1', 'bookmaker': b, 'commence_time': self.start,
                              'home_odds': -130, 'away_odds': 110} for b in self.BOOKS])
        if url.endswith('/historical/sports/basketball_ncaab/odds'):
            outcomes = [{'name': 'Comets', 'price': -115}, {'name': 'Owls', 'price': -105}]
            books = [{'key': b, 'markets': [{'key': 'h2h', 'outcomes': outcomes}]} for b in self.BOOKS]
            event = {'id': 'g1', 'home_team': 'Comets', 'away_team': 'Owls', 'commence_time': self.start,
                     'bookmakers': books}
            return Response([event], {'X-Historical-Granularity': 'hourly',
                                      'X-Historical-Snapshot-End': params['date']})
        game = {'id': 'g2', 'home_team': 'Comets', 'away_team': 'Owls', 'commence_time': self.next_start}
        if url.endswith('/events'):
            return Response([game])
        outcomes = [{'name': f'{side} Jo Doe', 'description': 'Jo Doe', 'point': 17.5, 'price': -110}
                    for side in ('Over', 'Under')]
        books = [{'key': b, 'markets': [{'key': 'player_points', 'outcomes': outcomes}]} for b in self.BOOKS]
        return Response({**game, 'bookmakers': books}, {'x-requests-last': '4'})


class StudyNotebookTests(unittest.TestCase):
    def offline(self, name):
        with patch.object(requests.sessions.Session, 'request', side_effect=AssertionError('network')), \
             patch.object(socket.socket, 'connect', side_effect=AssertionError('socket')), \
             patch.object(getpass, 'getpass', side_effect=AssertionError('key prompt')):
            return run(name)

    def account(self, name):
        api = FakeApi()
        with patch.object(requests, 'request', side_effect=api), \
             patch.object(getpass, 'getpass', return_value=CANARY) as prompt:
            namespace, output = run(name, edit=lambda s: s.replace('MODE = "offline"', 'MODE = "account"'))
        self.assertEqual(prompt.call_count, 1)
        self.assertNotIn(CANARY, output)
        self.assertIsNone(namespace['_runtime_key'])
        return api, namespace, output

    def test_player_lines_from_the_made_up_sample(self):
        namespace, _ = self.offline(NAMES[0])
        self.assertGreater(len(namespace['spread']), 20)
        self.assertGreater(namespace['rows'].book.nunique(), 8)
        self.assertEqual([b for b in set(namespace['rows'].book) if not b.startswith('sandbox_')], [])
        self.assertEqual(set(namespace['main']['kind']), {'sportsbook', 'exchange', "pick'em"})
        self.assertGreater((namespace['rows'].from_even > 0.10).sum(), 0)  # alternate numbers are there to leave out
        self.assertTrue((namespace['books']['kind'] == 'sportsbook').all())
        # the main-line cut: a source whose closest number is under 40% is left out
        self.assertLessEqual(namespace['main'].from_even.max(), 0.10)
        self.assertEqual(len(namespace['spread']), 112)

    def test_player_lines_account(self):
        api, namespace, output = self.account(NAMES[0])
        self.assertEqual(len(api.calls), 2)
        self.assertEqual(api.calls[1][1]['markets'], 'player_points,player_rebounds')
        self.assertEqual(namespace['spread'].gap.tolist(), [0.0])

    def test_player_game_cap_before_prompt(self):
        for limit in ('-1', '0', '4', 'True', '1.5'):
            with self.subTest(limit=limit), patch.object(requests, 'request') as send, \
                    patch.object(getpass, 'getpass', return_value=CANARY) as prompt:
                with self.assertRaisesRegex(ValueError, 'MAX_GAMES'):
                    run(NAMES[0], edit=lambda s: s.replace('MODE = "offline"', 'MODE = "account"')
                        .replace('MAX_GAMES = 3', 'MAX_GAMES = ' + limit))
                prompt.assert_not_called()
                send.assert_not_called()

    def test_player_schedule_and_reported_credits(self):
        for cap, markets, bound in [(3, 'player_points,player_rebounds', 12), (1, 'player_points', 2)]:
            api = FakeApi()

            def games(method, url, **kwargs):
                response = api(method, url, **kwargs)
                if url.endswith('/events'):
                    game = response.payload[0]
                    response.payload = [dict(game, id=k) for k in ('g2', 'g2', 'g3', 'g4', 'g5')]
                else:
                    key = url.split('/')[-2]
                    response.payload['id'] = key
                    response.headers = {'X-Requests-Last': {'g2': '2', 'g3': '0', 'g4': '4'}[key]}
                return response

            with patch.object(requests, 'request', side_effect=games), patch.object(getpass, 'getpass', return_value=CANARY):
                state, output = run(NAMES[0], edit=lambda s: s.replace('MODE = "offline"', 'MODE = "account"')
                                    .replace('MAX_GAMES = 3', f'MAX_GAMES = {cap}')
                                    .replace('player_points,player_rebounds', markets))
            self.assertEqual([u.split('/')[-2] for u, _ in api.calls[1:]], ['g2', 'g3', 'g4'][:cap])
            self.assertIn(f'Budget up to {bound} credits', output)
            self.assertIn(f'Reported event credits: {6 if cap == 3 else 2}', output)
            self.assertNotIn(CANARY, output)
            self.assertIsNone(state['_runtime_key'])

    def test_player_missing_charge_and_failed_rerun(self):
        setup, load = code_cells(NAMES[0])[:2]
        state = {}
        exec(setup, state)
        api = FakeApi()

        def missing(method, url, **kwargs):
            response = api(method, url, **kwargs)
            response.headers = {}
            return response

        state['MODE'] = 'account'
        output = io.StringIO()
        with patch.object(requests, 'request', side_effect=missing), patch.object(getpass, 'getpass', return_value=CANARY), \
                contextlib.redirect_stdout(output):
            exec(load, state)
        self.assertIn('Reported event credits: unknown', output.getvalue())
        self.assertIsNone(state['_runtime_key'])
        self.assertFalse(state['rows'].empty)
        with patch.object(requests, 'request', return_value=type('Denied', (), {'status_code': 403})()) as send, \
                patch.object(getpass, 'getpass', return_value=CANARY):
            with self.assertRaisesRegex(RuntimeError, 'HTTP 403'):
                exec(load, state)
        self.assertEqual(send.call_count, 1)
        self.assertIsNone(state['_runtime_key'])
        self.assertNotIn('rows', state)

    def test_player_wrong_event_stops_further_calls(self):
        setup, load = code_cells(NAMES[0])[:2]
        state = {}
        exec(setup, state)
        state['MODE'] = 'account'
        api = FakeApi()

        def wrong_game(method, url, **kwargs):
            response = api(method, url, **kwargs)
            if url.endswith('/events'):
                response.payload.append(dict(response.payload[0], id='g3'))
            else:
                response.payload['id'] = 'different-game'
            return response

        with patch.object(requests, 'request', side_effect=wrong_game), patch.object(getpass, 'getpass', return_value=CANARY):
            with self.assertRaisesRegex(RuntimeError, 'Event ID'):
                exec(load, state)
        self.assertEqual(len(api.calls), 2)
        self.assertNotIn('events', state)
        self.assertIsNone(state['_runtime_key'])

    def test_last_three_hours_from_the_made_up_sample(self):
        namespace, output = self.offline(NAMES[1])
        self.assertGreater(len(namespace['games']), 20)
        self.assertEqual(len(namespace['summary']), 3)
        self.assertNotIn('INTERIM', output)
        self.assertIn('too few to say whether early moves continue', output)

    def test_last_three_hours_account(self):
        api, namespace, _ = self.account(NAMES[1])
        self.assertEqual(len(api.calls), 4)  # closing lines and three hours
        game, = namespace['games']
        self.assertEqual(list(game['points']), ['2-3h before', '1-2h before', 'last hour', 'close'])

    def test_testing_an_idea_without_a_key(self):
        namespace, output = self.offline(NAMES[2])
        self.assertEqual(len(namespace['nfl']), 1359)
        self.assertEqual(len(namespace['rules']), 60)
        self.assertGreater(namespace['offers'].game.nunique(), 20)
        self.assertIn('random at the best price', output)
        # a best price is never worse than a random book on the same side, so this is no skill
        self.assertGreaterEqual(namespace['random_best'].mean(), namespace['random_book'].mean())
        # the long-shot lesson: the same list, positive by one margin method and negative by the other
        self.assertGreater(namespace['outliers'].grade.mean(), 0)
        self.assertLess(namespace['outliers'].grade_power.mean(), 0)

    def test_testing_an_idea_account(self):
        api, namespace, _ = self.account(NAMES[2])
        self.assertEqual(len(api.calls), 4)
        self.assertEqual(namespace['offers'].game.nunique(), 1)

    def test_the_best_price_rule_is_measured_from_fair_value_and_says_so(self):
        namespace, output = self.offline(NAMES[2])
        fair_home, games = namespace['fair_home'], {g['id']: g for g in namespace['games']}

        def edge(row):  # recomputed here: decimal price x median margin-removed chance over all books - 1
            points = games[row.game]['points']
            moment = next(m for m in namespace['POINTS'][:3] if len(points.get(m, {})) >= 3)
            chance = statistics.median(fair_home(pair) for pair in points[moment].values())
            return row.decimal * (chance if row.side == 0 else 1 - chance) - 1

        best = namespace['best']
        expected = best[best.apply(edge, axis=1) >= 0.02]
        label = "best price 2%+ above the books' fair price now"
        self.assertEqual(namespace['ideas'][label].index.tolist(), expected.index.tolist())
        self.assertEqual(len(expected), 7)
        self.assertEqual(len(namespace['outliers']), 28)
        self.assertIn(label, output)
        text = (ROOT / NAMES[2]).read_text()
        self.assertNotIn('above the other books', text + output)
        self.assertIn('not the same as a price 2% higher than', text)
        self.assertNotIn('from the same side of the market', text)

    def test_a_snapshot_of_another_hour_is_not_filed_under_the_hour_asked(self):
        api = FakeApi()

        def one_hour_missing(method, url, params=None, **kwargs):
            answer = api(method, url, params=params, **kwargs)
            if url.endswith('/odds') and sum(u.endswith('/odds') for u, _ in api.calls) == 2:
                end = datetime.strptime(params['date'], '%Y-%m-%dT%H:%M:%SZ') - timedelta(hours=1)
                answer.headers['X-Historical-Snapshot-End'] = end.strftime('%Y-%m-%dT%H:%M:%SZ')
            return answer

        with patch.object(requests, 'request', side_effect=one_hour_missing), \
             patch.object(getpass, 'getpass', return_value=CANARY):
            namespace, output = run(NAMES[1], edit=lambda s: s.replace('MODE = "offline"', 'MODE = "account"'))
        self.assertIn('that hour is skipped', output)
        self.assertEqual(list(namespace['games'][0]['points']), ['2-3h before', 'last hour', 'close'])

    def test_cut_closing_lines_are_reported(self):
        for value, warned in (('game_lines', True), ('false', False)):
            api = FakeApi()

            def marked(method, url, params=None, **kwargs):
                answer = api(method, url, params=params, **kwargs)
                if url.endswith('/closing-odds'):
                    answer.headers['x-archive-truncated'] = value
                return answer

            for name in NAMES[1:]:
                with self.subTest(name=name, value=value), patch.object(requests, 'request', side_effect=marked), \
                     patch.object(getpass, 'getpass', return_value=CANARY):
                    _, output = run(name, edit=lambda s: s.replace('MODE = "offline"', 'MODE = "account"'))
                    self.assertEqual('closing lines were cut' in output, warned)

    def test_the_samples_say_they_are_made_up_and_name_no_real_book(self):
        lines = json.loads((ROOT / 'samples/player_lines_made_up.json').read_text())
        hours = json.loads((ROOT / 'samples/last_hours_made_up.json').read_text())
        books = {b['key'] for e in lines['events'] for b in e['bookmakers']}
        books |= {b for g in hours['games'] for moment in g['points'].values() for b in moment}
        self.assertEqual([b for b in books if not b.startswith('sandbox_')], [])
        for data in (lines, hours):
            self.assertIn('MADE-UP', data['about'])
        self.assertIn('invented', (ROOT / 'samples/README.md').read_text())
        for name in NAMES:
            self.assertIn('made-up', (ROOT / name).read_text(), name)
        self.assertIn('except the three\nlessons', (ROOT / 'README.md').read_text())

    def test_hours_older_than_the_plan_are_skipped_after_one_refusal(self):
        api = FakeApi()
        refused = Response({})
        refused.status_code = 403

        def only_two_hours(method, url, params=None, **kwargs):
            if url.endswith('/odds') and sum(u.endswith('/odds') for u, _ in api.calls) >= 1:
                api.calls.append((url, params))
                return refused
            return api(method, url, params=params, **kwargs)

        with patch.object(requests, 'request', side_effect=only_two_hours), \
             patch.object(getpass, 'getpass', return_value=CANARY):
            namespace, output = run(NAMES[1], edit=lambda s: s.replace('MODE = "offline"', 'MODE = "account"'))
        self.assertEqual(len(api.calls), 3)  # closing lines, one snapshot, one refusal
        self.assertIn('refused', output)
        self.assertEqual(list(namespace['games'][0]['points']), ['last hour', 'close'])

    def test_refusal_stops_without_retry(self):
        refused = Response({})
        refused.status_code = 403
        for name in NAMES:
            with self.subTest(name), patch.object(requests, 'request', return_value=refused) as calls, \
                 patch.object(getpass, 'getpass', return_value=CANARY):
                with self.assertRaisesRegex(RuntimeError, 'HTTP 403'):
                    run(name, edit=lambda s: s.replace('MODE = "offline"', 'MODE = "account"'))
                self.assertEqual(calls.call_count, 1)


if __name__ == '__main__':
    unittest.main()
