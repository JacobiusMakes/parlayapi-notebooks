"""Compare two fictional polling schedules and try a change locally."""
import argparse
from copy import deepcopy
import json
from pathlib import Path

from budget_audit import audit_jobs, format_table


def compare(case, interval_seconds=None):
    schedules = {name: case[name] for name in ('baseline', 'revision')}
    if interval_seconds is not None:
        changed_jobs = deepcopy(case['revision'])
        changed_jobs[0]['interval_seconds'] = interval_seconds
        schedules['your_revision'] = changed_jobs
    return {name: audit_jobs(jobs) for name, jobs in schedules.items()}


def main():
    cases = json.loads(Path(__file__).with_name('rehearsals.json').read_text(encoding='utf-8'))
    by_slug = {case['slug']: case for case in cases}
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--list', action='store_true')
    mode.add_argument('--case', choices=by_slug, metavar='SLUG')
    parser.add_argument('--interval-seconds', type=int, help='change only the first job in a copy of the revision')
    args = parser.parse_args()
    if args.list:
        if args.interval_seconds is not None:
            parser.error('--interval-seconds requires --case')
        for slug, case in by_slug.items():
            print(f"{slug:18} {case['title']}")
        return
    case = by_slug[args.case]
    try:
        reports = compare(case, args.interval_seconds)
    except ValueError as error:
        parser.error(str(error))
    print(case['question'])
    for label, report in reports.items():
        print('\n' + label + '\n' + format_table(report))
    print('Reference decision for the supplied pair:', case['decision'])
    print('Missing evidence:', case['missing'])


if __name__ == '__main__':
    main()
