"""Rebuild the self-contained offline notebook and example report from real code."""
import argparse
import ast
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def cell(kind, ident, text):
    item = {'cell_type': kind, 'id': ident, 'metadata': {}, 'source': text.splitlines(True)}
    if kind == 'code':
        item.update({'execution_count': None, 'outputs': []})
    return item


def generated_files():
    source = ROOT / 'budget_audit.py'
    text = source.read_text()
    tree = ast.parse(text)
    # Keep original source segments so generation is stable across Python versions.
    entry_test = ast.dump(ast.parse("__name__ == '__main__'", mode='eval').body)
    nodes = [node for node in tree.body if not (
        isinstance(node, ast.If) and ast.dump(node.test) == entry_test)]
    core = '\n\n'.join(ast.get_source_segment(text, node) for node in nodes) + '\n'
    notebook = {
        'nbformat': 4, 'nbformat_minor': 5,
        'metadata': {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'},
                     'language_info': {'name': 'python'},
                     'colab': {'provenance': [], 'private_outputs': True}},
        'cells': [
            cell('markdown', 'overview', '''# Budget several API jobs without hiding unknown costs

Run all cells with Python 3.9 or later. All cells work offline without installing packages,
entering an API key or writing files. Opening a calculator link is optional.

The first example uses invented jobs and rates. The second models two sports
using the assumptions shown below. It does not check current endpoint entitlement,
actual metering or account usage.
'''),
            cell('code', 'real-model', core),
            cell('markdown', 'two-jobs', '''## One known rate and one unknown rate

The first job has two readers sharing one declared upstream job. Its seven-minute
window has polls at zero and five minutes. The second starts at 23:55 and crosses
midnight. Each full window counts once. Its unit cost is deliberately blank.
'''),
            cell('code', 'run-example', "example_jobs = parse_jobs_csv(EXAMPLE_CSV)\nreport = audit_jobs(example_jobs)\nreport['invented_fixture'] = True\nreport['input_source'] = 'built_in_invented_example'\nprint(format_table(report))\nassert report['planned_requests'] == 117\nassert report['total_estimated_credits'] is None\n"),
            cell('code', 'clock-markers', "print(json.dumps(report['jobs'][1]['poll_markers'], indent=2))\n"),
            cell('markdown', 'entered-rate', '''## Try a second explicitly entered rate

The next cell supplies another invented rate of 0.2 credits per request. This
makes the arithmetic complete under those assumptions; it does not verify that
an API request is actually metered at that rate. Change the CSV values above to
rehearse a different window, number of pages or retry allowance.
'''),
            cell('code', 'all-priced', "priced_jobs = [dict(job) for job in example_jobs]\npriced_jobs[1]['credits_per_request'] = '0.2'\npriced_report = audit_jobs(priced_jobs)\nprint(format_table(priced_report))\nassert priced_report['total_estimated_credits'] == '13.3'\n"),
            cell('markdown', 'two-leagues', '''## Two leagues, one monthly limit

How much room does an NBA scoreboard leave for NFL Sundays? Start with pregame odds in one US region, one request per league per check, and one credit per requested billable market. Check your plan and rate before scheduling real requests. A market can cost a credit even when no book returns a price.

* [NBA moneylines](https://jacobiusmakes.github.io/parlayapi-collections/odds-api-cost/#schedule-v1/nba/15/6/30/1/h2h) for six hours on 30 days use 720 credits at 15-minute intervals.
* [NFL spreads and totals](https://jacobiusmakes.github.io/parlayapi-collections/odds-api-cost/#schedule-v1/nfl/15/8/4/1/spreads-totals) for eight hours on four Sundays use 256 credits at 15-minute intervals.

That leaves 24 of 1,000 credits. Set aside 5% extra calls for each job and round up separately. The estimate rises to 1,026. In the next input cell try `nfl_hours = 6` for a shorter Sunday window or `nba_minutes = 1` for a faster scoreboard. Each printed link opens a single job before retries. Neither job includes event detail, extra pages or other account use.
'''),
            cell('code', 'scoreboard-model', '''def scoreboard_month(nba_minutes, nfl_hours, reserve_percent, monthly_limit):
    if type(nba_minutes) is not int or nba_minutes not in (1, 5, 15, 60):
        raise ValueError('Pick an NBA interval of 1, 5, 15 or 60 minutes.')
    if type(nfl_hours) is not int or not 1 <= nfl_hours <= 24:
        raise ValueError('Pick 1 to 24 whole NFL hours.')
    if type(monthly_limit) is not int or monthly_limit < 0:
        raise ValueError('Enter a nonnegative whole credit limit.')
    schedules = [
        ('nba', nba_minutes, 6, 30, 'h2h'),
        ('nfl', 15, nfl_hours, 4, 'spreads-totals'),
    ]
    jobs = []
    links = []
    for league, minutes, hours, days, markets in schedules:
        jobs.append(dict(job_id=league, interval_seconds=minutes * 60,
                         active_minutes=hours * 60, active_windows=days,
                         sports=1, requests_per_refresh=1, retry_percent=reserve_percent,
                         credits_per_request=str(len(markets.split('-')))))
        links.append('https://jacobiusmakes.github.io/parlayapi-collections/odds-api-cost/'
                     f'#schedule-v1/{league}/{minutes}/{hours}/{days}/1/{markets}')
    month = audit_jobs(jobs)
    balance = monthly_limit - int(month['total_estimated_credits'])
    return month, balance, links
'''),
            cell('code', 'scoreboard-inputs', '''nba_minutes = 15
nfl_hours = 8
reserve_percent = 5
monthly_limit = 1000

month, balance, schedules = scoreboard_month(nba_minutes, nfl_hours, reserve_percent, monthly_limit)
for job, url in zip(month['jobs'], schedules):
    print(job['job_id'].upper(), job['base_requests'], 'scheduled calls +',
          job['additional_retry_requests'], 'reserved calls =', job['estimated_credits'], 'credits')
    print('Edit this job before retries:', url)
print('Total with reserve:', month['total_estimated_credits'], 'credits')
print(abs(balance), 'credits left' if balance >= 0 else 'credits over budget')
'''),
            cell('markdown', 'next-step', '''## Take the assumptions into your own evaluation

Use the [evaluation workbench](https://parlay-api.com/tools/evaluation-lab?utm_source=colab&utm_medium=notebook&utm_campaign=request-budget-kit)
to record the exact output and fields your project needs. Verify current request
costs and entitlement in the [documentation](https://parlay-api.com/docs).

The [source kit](https://github.com/JacobiusMakes/parlayapi-notebooks/tree/main/labs/request-budget)
includes a CSV template and a command-line JSON export. Keep your own assumptions,
keys and private API responses out of public notebooks. Published outputs are
empty. Anyone who can view a shared copy may see your edits.
'''),
        ],
    }
    spec = importlib.util.spec_from_file_location('request_budget_core', source)
    model = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(model)
    report = model.audit_jobs(model.parse_jobs_csv(model.EXAMPLE_CSV))
    report['invented_fixture'] = True
    report['input_source'] = 'built_in_invented_example'
    return {
        'request-budget.ipynb': json.dumps(notebook, indent=2, ensure_ascii=False) + '\n',
        'example-jobs.csv': model.EXAMPLE_CSV,
        'example-report.json': json.dumps(report, indent=2, ensure_ascii=False) + '\n',
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    for name, text in generated_files().items():
        path = ROOT / name
        if args.check:
            if not path.exists() or path.read_text() != text:
                raise SystemExit('Generated file is stale: ' + name)
        else:
            path.write_text(text)


if __name__ == '__main__':
    main()
