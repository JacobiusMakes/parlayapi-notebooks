"""Exercise the standalone notebook, including the links a reader would copy."""
import contextlib
import io
import json
from pathlib import Path
import socket
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent
CALC = 'https://jacobiusmakes.github.io/parlayapi-collections/odds-api-cost/#schedule-v1/'


class MonthlyBudget(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cells = json.loads((ROOT / 'request-budget.ipynb').read_text())['cells']
        scope = {'__name__': '__notebook__'}
        with patch.object(socket, 'socket', side_effect=AssertionError('offline')), \
             patch('builtins.input', side_effect=AssertionError('no key prompt')), \
             contextlib.redirect_stdout(io.StringIO()) as captured:
            for cell in cells:
                if cell['cell_type'] == 'code':
                    exec(''.join(cell['source']), scope)
        cls.output = captured.getvalue()
        cls.estimate = staticmethod(scope['scoreboard_month'])

    def test_run_all(self):
        self.assertIn('NBA 720 scheduled calls + 36 reserved calls = 756 credits', self.output)
        self.assertIn('NFL 128 scheduled calls + 7 reserved calls = 270 credits', self.output)
        self.assertIn('26 credits over budget', self.output)
        self.assertIn(CALC + 'nfl/15/8/4/1/spreads-totals', self.output)

    def test_shared_limit_and_ceiling_per_job(self):
        for reserve, cost, remaining in [(0, 976, 24), (1, 988, 12), (5, 1026, -26)]:
            month, balance, links = self.estimate(15, 8, reserve, 1000)
            self.assertEqual(month['total_estimated_credits'], str(cost))
            self.assertEqual(balance, remaining)
            self.assertEqual(links, [CALC + 'nba/15/6/30/1/h2h',
                                     CALC + 'nfl/15/8/4/1/spreads-totals'])
        self.assertEqual(self.estimate(15, 8, 5, 1026)[1], 0)

    def test_shorter_sundays(self):
        month, balance, links = self.estimate(15, 6, 5, 1000)
        self.assertEqual(month['total_estimated_credits'], '958')
        self.assertEqual(balance, 42)
        self.assertEqual(links[1], CALC + 'nfl/15/6/4/1/spreads-totals')

    def test_each_interval_and_sunday_window(self):
        for minutes in (1, 5, 15, 60):
            for hours in range(1, 25):
                month, balance, links = self.estimate(minutes, hours, 0, 1000)
                self.assertEqual(month['planned_requests'], 10800 // minutes + hours * 16)
                self.assertEqual(balance, 1000 - 10800 // minutes - hours * 32)
                self.assertEqual(links, [CALC + 'nba/%d/6/30/1/h2h' % minutes,
                                         CALC + 'nfl/15/%d/4/1/spreads-totals' % hours])

    def test_invalid_schedules_stop_before_link_creation(self):
        for args in [(2, 8, 0, 10), (True, 8, 5, 1000), (1, 25, 0, 1000),
                     (1, 0, 0, 1000), (1, True, 0, 1000), (1, 2, -1, 50),
                     (1, 2, 1, -1), (1, 2, 1, 10.5), ('example', 1, 0, 1000)]:
            with self.assertRaises(ValueError):
                self.estimate(*args)
