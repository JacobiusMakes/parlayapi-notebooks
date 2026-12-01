"use strict";

const IntegrationCheckpoints = (() => {
  const roles = [
    {id: "builder", name: "First-time builder", action: "Run the initial fixture, change one input, and explain the first checkpoint that passed."},
    {id: "maintainer", name: "Integration maintainer", action: "Replay the failing and missing-field controls, then confirm recovery preserves the original scope."},
    {id: "author", name: "Help author", action: "Write a minimal explanation with the failing field, next check and evidence limit."},
    {id: "reviewer", name: "Independent reviewer", action: "Predict the result before replaying the saved inputs. Record any disagreement."}
  ];
  const formats = [
    ["quickstart","Quickstart fragment"],["troubleshooting","Troubleshooting branch"],
    ["walkthrough","Fixture walkthrough"],["progress","Checkpoint navigation"],
    ["invalid","Invalid-input specimen"],["environment","Environment comparison"],
    ["support","Sanitized help packet"],["reproduce","Teammate reproduction"],
    ["return","Resume after interruption"],["observation","Outcome observation"]
  ];
  function sameSet(a,b) {
    return a.length===b.length && new Set(a).size===a.length && b.every(v=>a.includes(v));
  }
  const checks = {
    "credential-example": x => x.credential_source==="environment-variable" && x.variable_name==="PARLAY_API_KEY",
    "required-row": x => x.http_status===200 && x.priced_rows>=1,
    "market-scope": x => x.requested_market===x.brief_market,
    "rate-limit": x => x.attempts_left>=1 && x.retry_after_seconds>=0 && x.planned_wait_seconds>=x.retry_after_seconds && x.planned_wait_seconds<=x.max_wait_seconds,
    "write-timeout": x => x.ledger_receipt==="committed" && x.receipt_operation_id===x.operation_id && x.planned_writes===0,
    "last-page": x => x.next_cursor===null && x.requested_followups===0,
    "date-boundary": x => {
      if (!/(Z|[+-]\d{2}:\d{2})$/.test(x.observed_at)) return false;
      const ms=Date.parse(x.observed_at);
      return Number.isFinite(ms) && new Date(ms).toISOString().slice(0,10)===x.selected_utc_day;
    },
    "missing-field": x => x.returned_fields.includes(x.required_field),
    "dated-snippet": x => x.snippet_version===x.documented_version,
    "timeout-budget": x => x.fixture_response_ms>=0 && x.timeout_ms>0 && x.timeout_ms>=x.fixture_response_ms && x.timeout_ms<=x.task_deadline_ms,
    "resume-step": x => x.resume_at===x.first_failed_step && !x.completed_steps.includes(x.resume_at),
    "shell-example": x => x.chosen_shell===x.example_shell && x.example_uses==="named-placeholder",
    "safe-handoff": x => sameSet(x.shared_fields,x.permitted_fields),
    "help-context": x => sameSet(x.attached_fields,x.needed_fields),
    "notebook-replay": x => sameSet(x.replay_cells,x.read_only_cells),
    "runtime-boundary": x => x.chosen_runtime===x.required_runtime && x.credential_source==="server environment",
    "callback-verdict": x => ["valid","invalid"].includes(x.verifier_result) && x.accepted===(x.verifier_result==="valid"),
    "duplicate-event": x => x.delivery_ids.length>0 && x.downstream_effects===new Set(x.delivery_ids).size,
    "stream-gap": x => x.received.length>0 && x.received.every((n,i)=>n===x.last_cursor+i+1),
    "initial-snapshot": x => x.frame_types[0]==="snapshot" && x.frame_types.slice(1).every(type=>type==="delta"),
    "wrapper-fields": x => x.required_fields.every(f=>x.raw_fields.includes(f) && x.wrapper_fields.includes(f)),
    "minimal-reproducer": x => sameSet(x.export_fields,x.minimum_fields),
    "environment-diff": x => x.teammate_settings.mode===x.expected_settings.mode && x.teammate_settings.schema===x.expected_settings.schema,
    "fallback-identity": x => x.returned_subject===x.required_subject,
    "serving-evidence": x => x.local_fixture_passed && x.expected_version===x.served_version && x.reader_path_passed
  };
  function fixture(c,variant) {
    if (!["initial","corrected","missing"].includes(variant)) throw new Error("Unknown fixture variant");
    const input=Object.assign({},c.context);
    if (variant!=="missing") input[c.field]=variant==="initial" ? c.before : c.after;
    return input;
  }
  function sameShape(value,example) {
    if (example===null) return value===null;
    if (Array.isArray(example)) return Array.isArray(value) && value.every(x=>sameShape(x,example[0]));
    if (typeof example==="object") return value!==null && typeof value==="object" && !Array.isArray(value)
      && Object.keys(example).every(k=>Object.hasOwn(value,k) && sameShape(value[k],example[k]));
    if (typeof example==="number") return Number.isSafeInteger(value);
    return typeof value===typeof example;
  }
  function diagnose(c,record) {
    const expected=fixture(c,"initial");
    if (!record || typeof record!=="object" || Array.isArray(record)) return {state:"unverified",detail:"Supply a fixture object."};
    const missing=Object.keys(expected).filter(k=>!Object.hasOwn(record,k));
    if (missing.length) return {state:"unverified",detail:"Missing fixture fields: "+missing.join(", ")+".",missing};
    if (!sameShape(record,expected)) return {state:"unverified",detail:"One or more fields have the wrong type for this fixture."};
    const passed=checks[c.id](record);
    return {state:passed?"passed":"blocked",detail:passed?c.ready:c.next};
  }
  const command=(c,v)=>"node labs/integration-checkpoints/run.cjs "+c.id+" "+v;
  function sheet(c,role,format) {
    const cmd=(v)=>command(c,v);
    const states=Object.fromEntries(["initial","corrected","missing"].map(v=>[v,diagnose(c,fixture(c,v)).state]));
    const value=x=>JSON.stringify(x);
    const sections={
      quickstart:()=>[["Goal",c.task],["Run first",cmd("initial")],["Change",c.next],["Checkpoint",cmd("corrected")+" → "+states.corrected]],
      troubleshooting:()=>[["Observed input",c.field+" = "+value(c.before)],["When blocked",c.next],["When missing","Keep the outcome unverified and recover the field "+c.field+"."],["After correction",c.ready]],
      walkthrough:()=>[["Fixed context",value(c.context)],["Initial",value(fixture(c,"initial"))+" → "+states.initial],["Corrected",value(fixture(c,"corrected"))+" → "+states.corrected],["Changed field",c.field]],
      progress:()=>[["Starting point","Retain this fixture scope: "+value(c.context)],["Checkpoint 1",cmd("initial")+" → "+states.initial],["Checkpoint 2","Resolve "+c.field+". "+c.next],["Checkpoint 3",cmd("corrected")+" → "+states.corrected]],
      invalid:()=>[["Missing-field control",value(fixture(c,"missing"))],["Expected decision",states.missing],["Restore",c.field+" = "+value(c.after)],["Failure condition","Reporting a pass with the observed field absent invalidates this check."]],
      environment:()=>[["Environment","Local Node.js 18+, no packages, account or network"],["Fixed assumptions",value(c.context)],["Initial input",c.field+" = "+value(c.before)],["Revised input",c.field+" = "+value(c.after)]],
      support:()=>[["Task",c.task],["Observed fixture",c.id+" / initial; checkpoint "+states.initial],["Minimal reproduction",cmd("initial")],["Question for the help owner",c.next],["Shareable scope","Use the supplied fictional values. Keep account details outside the handoff."]],
      reproduce:()=>[["Prediction","Write your expected state for the initial, corrected and missing inputs before running them."],["Replay",[cmd("initial"),cmd("corrected"),cmd("missing")].join("\n")],["Compare",value(states)],["Record","Which observation justifies accepting "+c.field+"?"]],
      return:()=>[["Saved scope",value(c.context)],["Interrupted at",c.field+" = "+value(c.before)],["Resume with",c.next],["Verify",cmd("corrected")],["If the value is unavailable",cmd("missing")+" → "+states.missing]],
      observation:()=>[["Eligible attempt",c.task],["Positive observation",c.ready],["Negative control",c.field+" = "+value(c.before)+" → "+states.initial],["Unknown control","Omit "+c.field+" → "+states.missing],["Record after a human attempt","Expected state, observed state, disagreement and next check."]]
    };
    const label=formats.find(x=>x[0]===format)[1];
    return {title:c.title+" — "+label,role:role.name,assignment:role.action,sections:sections[format](),limit:c.limit};
  }
  function markdown(s) {
    return "# "+s.title+"\n\n"+s.role+"\n\n"+s.assignment+"\n\n"+s.sections.map(([label,body])=>"## "+label+"\n\n"+body).join("\n\n")+"\n\n## Evidence limit\n\n"+s.limit+"\n";
  }
  return {roles,formats,fixture,diagnose,sheet,markdown};
})();
if (typeof module!=="undefined" && module.exports) module.exports=IntegrationCheckpoints;
