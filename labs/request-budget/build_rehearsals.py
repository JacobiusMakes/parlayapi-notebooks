"""Build the notebook and offline archive for the polling schedule exercises."""
import argparse
import csv
import io
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from budget_audit import audit_jobs
from build_notebook import cell
from rehearsal_sheets import METHODS, ROLES, task_text

ROOT = Path(__file__).resolve().parent
ARCHIVE = ROOT.parents[1] / 'docs/downloads/budget-rehearsals.zip'
NOTEBOOK = ROOT / 'budget-rehearsals.ipynb'
GUIDE = 'https://jacobiusmakes.github.io/parlayapi-notebooks/request-budget/'
SIGNUP = 'https://parlay-api.com/signup?utm_source=github&utm_medium=workbook&utm_campaign=budget_rehearsals'


def schedule_csv(jobs):
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=list(jobs[0]), lineterminator='\n')
    writer.writeheader()
    writer.writerows(jobs)
    return buffer.getvalue()


def notebook(cases):
    core = (ROOT / 'budget_audit.py').read_text().split('def write_new_file(')[0]
    options = json.dumps([case['slug'] for case in cases])
    data = json.dumps(cases, ensure_ascii=False, separators=(',', ':'))
    select = (
        'from copy import deepcopy\n'
        'scenario = "partial-window" # @param ' + options + '\n'
        'case = next(item for item in cases if item["slug"] == scenario)\n'
        'print(case["title"], "\\n", case["question"])\n'
        'for name in ("baseline", "revision"):\n'
        '    print("\\n" + name, "\\n" + format_table(audit_jobs(case[name])))\n'
        'print(case["decision"], "\\n", case["missing"])\n'
    )
    doc = {
        'nbformat': 4, 'nbformat_minor': 5,
        'metadata': {'kernelspec': {'name': 'python3', 'display_name': 'Python 3', 'language': 'python'},
                     'language_info': {'name': 'python'}, 'colab': {'private_outputs': True}},
        'cells': [
            cell('markdown', 'start', '# What will this polling schedule cost?\n\nSelect a fictional scenario, run the reference pair, then change a cadence. All inputs are bundled. You can run this offline. Fees are teaching assumptions.'),
            cell('code', 'arithmetic', core),
            cell('code', 'examples', 'cases = json.loads(' + repr(data) + ')\n'),
            cell('code', 'choose', select),
            cell('markdown', 'change', '## Try your own interval\n\nEdit the following value to replace the polling interval of the first revised job. Other jobs and the reference pair retain their original assumptions.'),
            cell('code', 'calculate', 'seconds_between_polls = 120 # @param {type:"integer"}\njobs = deepcopy(case["revision"])\njobs[0]["interval_seconds"] = seconds_between_polls\nprint("Edited job:", jobs[0]["job_id"])\nprint(format_table(audit_jobs(jobs)))\n'),
            cell('markdown', 'takeaway', f'Write down the scope your result depends on. Confirm current pricing and access before using it for a live evaluation. [Download the CSVs and role worksheets]({GUIDE}) or [open a ParlayAPI evaluation account]({SIGNUP}).'),
        ],
    }
    return json.dumps(doc, ensure_ascii=False, indent=2) + '\n'


def sheet(case, role, method):
    role_slug, audience, assignment, acceptance = role
    method_slug, format_name = method
    slug = case['slug']
    return f"""# {case['title']}

{format_name} for the {audience.lower()}

{case['question']}

**Your task** — {assignment}

{task_text(case, audience, method_slug)}

## Reproduce the reference result

Open the [baseline](../../../cases/{slug}/baseline.csv) and [revision](../../../cases/{slug}/revision.csv). From the extracted archive directory, run:

```sh
python rehearse.py --case {slug}
python budget_audit.py --input cases/{slug}/revision.csv --format table
```

{case['decision']}

**Acceptance** — {acceptance}

All inputs and rates are invented. Keep private project details in your own copy.
"""


def files(cases):
    nb = notebook(cases)
    members = {'budget-rehearsals.ipynb': nb}
    for name in ['budget_audit.py', 'rehearse.py', 'rehearsals.json']:
        members[name] = (ROOT / name).read_text(encoding='utf-8')
    index = ['# Choose a polling schedule exercise', '',
             'Run `python rehearse.py --list` for the scenarios. Python 3.9 or newer is sufficient. '
             'To change the first job in a copy of the revision, try `python rehearse.py --case partial-window --interval-seconds 90`. '
             'To change other inputs edit a CSV, then run `python budget_audit.py --input path-to-your.csv --format table`.', '',
             'Each case includes two CSV files and ten worksheet formats for each role. Open a role below to choose one. '
             'The notebook includes the cases and the same calculator in one file.', '']
    for case in cases:
        slug = case['slug']
        for side in ('baseline', 'revision'):
            result = audit_jobs(case[side])
            if [result['planned_requests'], result['total_estimated_credits']] != case['expected'][side]:
                raise ValueError(f'{slug} {side} disagrees with reference arithmetic')
            members[f'cases/{slug}/{side}.csv'] = schedule_csv(case[side])
        index.append(f"## {case['title']}\n\n{case['question']}\n")
        for role in ROLES:
            folder = 'sheets/' + slug + '/' + role[0]
            links = []
            for method in METHODS:
                members[f'{folder}/{method[0]}.md'] = sheet(case, role, method)
                links.append(f'[{method[1]}]({folder}/{method[0]}.md)')
            index.append(role[1] + ' — ' + ' · '.join(links) + '\n')
    index += [f'[Online guide]({GUIDE}) · [Start an evaluation]({SIGNUP})']
    members['README.md'] = '\n'.join(index) + '\n'
    return {k: v.encode('utf-8') for k, v in members.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    cases = json.loads((ROOT / 'rehearsals.json').read_text())
    members = files(cases)
    if args.check:
        with ZipFile(ARCHIVE) as archive:
            if sorted(archive.namelist()) != sorted(members) or any(archive.read(k) != v for k, v in members.items()):
                raise SystemExit('Archive members differ from source')
        if NOTEBOOK.read_bytes() != members[NOTEBOOK.name]:
            raise SystemExit('Notebook differs from source')
        return
    NOTEBOOK.write_bytes(members[NOTEBOOK.name])
    with ZipFile(ARCHIVE, 'w') as archive:
        for name, content in sorted(members.items()):
            info = ZipInfo(name, date_time=(2026, 11, 30, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, content, compress_type=ZIP_DEFLATED)


if __name__ == '__main__':
    main()
