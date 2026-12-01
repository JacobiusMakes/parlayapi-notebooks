"""Role and task prompts used with an actual, reproducible schedule comparison."""
ROLES = [
    ('builder', 'Independent API builder', 'Trace the request count from the job rows, then export the inputs another developer needs.',
     'A second run with your exported rows reproduces the estimate.'),
    ('reviewer', 'Engineering reviewer', 'Inspect window boundaries, the number of independent jobs and per-job retry rounding. Record which assumption explains the change.',
     'A second engineer can locate the changing input and reproduce the discrepancy.'),
    ('buyer', 'Evaluation budget owner', 'Identify the decision you can fund, its period, any unknown unit cost and the evidence still needed for approval.',
     'The approval identifies the requested scope, known subtotal and each outstanding price or output condition.'),
    ('educator', 'Developer educator', 'Have a learner predict the result before running the example. Ask them which missing detail would invalidate their prediction.',
     'The learner can reconstruct the result and explain the missing evidence without seeing the answer key.'),
]

METHODS = [
    ('worked', 'Worked planning specimen'), ('incomplete', 'Missing-assumption contrast'),
    ('edit', 'Editable budget rehearsal'), ('handoff', 'Portable estimate handoff'),
    ('invitation', 'Task-language invitation'), ('teach', 'Budget teach-back'),
    ('route', 'Relevant-resource route'), ('peer', 'Peer estimate review'),
    ('return', 'Return-to-budget check'), ('event', 'Useful-planning event'),
]

ROUTES = {
    'calculator': ('Model the schedule', 'https://parlay-api.com/tools/api-workload', 'Carry the active minutes, cadence, call shape and retry allowance into the workload planner.'),
    'cost': ('Check current plan terms', 'https://parlay-api.com/pricing', 'Find the current plan and find a dated unit-cost source for this exact scope. A subscription price alone cannot establish the unit cost.'),
    'scope': ('Test the required result', 'https://parlay-api.com/tools/evaluation-lab', 'Take the required output fields with you and record whether a scoped sample actually satisfies them.'),
    'transport': ('Review the transport documentation', 'https://parlay-api.com/docs', 'Check the proposed transport, access terms and delivery shape before comparing it with scheduled HTTP requests.'),
}


def totals(case, side):
    requests, credits = case['expected'][side]
    cost = 'total credits unknown' if credits is None else f'{credits} estimated credits'
    return f'{requests} planned requests, {cost}'


def task_text(case, role, method):
    slug = case['slug']
    before, after = (totals(case, side) for side in ('baseline', 'revision'))
    label, url, carry = ROUTES[case['route']]
    if method == 'worked':
        return f"Reproduce both schedules. Annotate the job row responsible for each change.\n\nBaseline result — {before}.\n\nRevision result — {after}.\n\nReason for the decision — {case['decision']}\n\nYour trace (job, inputs, calculation): _____"
    if method == 'incomplete':
        return f"**With the supplied inputs** — {after}. {case['decision']}\n\n**With the evidence removed** — {case['missing']}\n\nWhich quantity can you still report? _____\n\nWhich conclusion must stay open, and what would resolve it? _____"
    if method == 'edit':
        return f"Open the revision CSV and save a private copy. Change one input and keep the original beside it. Run the file through the command below.\n\nReference before your edit — {after}.\n\n| Job and field | Original | Edited | Requests after edit | Credits after edit |\n|---|---:|---:|---:|---|\n| _____ | _____ | _____ | _____ | _____ |\n\nExplain a result that stayed constant or changed: _____"
    if method == 'handoff':
        return f"**Decision record for {role.lower()}**\n\nAttach both CSVs. Baseline — {before}. Proposed revision — {after}.\n\nDecision and constraint — {case['decision']}\n\nOpen assumption — {case['missing']}\n\nPrepared on _____ for period _____. Recipient's independent reading _____; differences to resolve _____."
    if method == 'invitation':
        return f"Use one of these task labels for the same fictional scenario.\n\n- A — Calculate {case['baseline'][0]['job_id']} requests from its schedule.\n- B — Check what changes in “{case['title']}”.\n\nAssign each consenting eligible {role.lower()} one label before they open the baseline. Both labels lead to the same CSV pair. Count one accepted task when the reader reproduces {after} and explains the constraint below. Record assignment _____ and verified result _____. Button presses alone do not meet that criterion."
    if method == 'teach':
        return f"Ask the learner: {case['question']} Have them sketch their answer before running a command.\n\nAward one point each for reproducing {before}, reproducing {after}, and explaining this constraint in their own words: {case['missing']}\n\nRecord the unaided explanation _____ and score _____ / 3. Use the decision below to discuss a missed point."
    if method == 'route':
        return f"**Point of difficulty** — {case['missing']}\n\n[{label}]({url}). {carry}\n\nStart from the revision ({after}). Record the field or returned evidence _____ and decide whether you can resolve the original issue _____. A page visit alone leaves the issue open."
    if method == 'peer':
        return f"- [ ] Reviewer ran each CSV without editing it.\n- [ ] Reviewer compared the job assumptions and window rule with the question.\n- [ ] Reviewer can explain the following decision: {case['decision']}\n\n| Version | Reference | Reviewer's result | Field behind discrepancy | Resolution |\n|---|---|---|---|---|\n| Baseline | {before} | _____ | _____ | _____ |\n| Revision | {after} | _____ | _____ | _____ |"
    if method == 'return':
        return f"**First visit** — run the baseline and save {before} with the CSV and date _____.\n\n**Return visit** — reopen that record. Compare the revision rows, recompute {after} and retain the original.\n\nChanged field or job _____; old value _____; new value _____; date _____; conclusion that needs review _____.\n\nUse this constraint when deciding whether the old conclusion still applies: {case['missing']}"
    return f"Record a local `budget_brief_reviewed` only after inspecting the artifact. Fields: scenario `{slug}`, role `{role.lower()}`, input version, request total, credit value or explicit unknown, evidence status, decision. Exclude credentials and customer data.\n\n**Accept** a revision reproducing {after} with this scope decision: {case['decision']}\n\n**Reject** opening a sheet, clicking a link, or entering a total without the assumption: {case['missing']}\n\nAccepted briefs _____ / eligible completed evaluations _____. A zero denominator leaves the rate undefined."
