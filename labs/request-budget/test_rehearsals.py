from contextlib import redirect_stdout
from copy import deepcopy
import io
import json
from pathlib import Path
import unittest

from budget_audit import parse_jobs_csv, audit_jobs
from build_rehearsals import notebook, schedule_csv
from rehearse import compare


class RehearsalsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases = json.loads(Path(__file__).with_name('rehearsals.json').read_text())

    def test_csv_reference_pairs(self):
        self.assertEqual(len(set(c['slug'] for c in self.cases)), 25)
        for case in self.cases:
            for side in ('baseline', 'revision'):
                with self.subTest(case=case['slug'], side=side):
                    report = audit_jobs(parse_jobs_csv(schedule_csv(case[side])))
                    self.assertEqual([report['planned_requests'], report['total_estimated_credits']], case['expected'][side])

    def test_adjusted_interval_is_local_to_first_revised_job(self):
        case = next(c for c in self.cases if c['slug'] == 'two-shapes')
        original = deepcopy(case)
        reports = compare(case, 60)
        self.assertEqual(case, original)
        self.assertEqual(reports['your_revision']['planned_requests'], 12)
        self.assertEqual(reports['your_revision']['total_estimated_credits'], '13')
        self.assertEqual(reports['your_revision']['jobs'][1], reports['revision']['jobs'][1])
        with self.assertRaises(ValueError):
            compare(case, 0)

    def test_notebook_runs_as_downloaded(self):
        state = {}
        with redirect_stdout(io.StringIO()):
            for item in json.loads(notebook(self.cases))['cells']:
                if item['cell_type'] == 'code':
                    exec(''.join(item['source']), state)
        self.assertEqual(state['audit_jobs'](state['jobs'])['planned_requests'], 3)
        self.assertEqual(state['case']['revision'][0]['interval_seconds'], 300)
