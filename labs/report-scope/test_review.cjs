const assert = require("node:assert/strict");
const test = require("node:test");
const {roles, methods, render} = require("../../docs/review-assets/review-core.js");
const cases = require("../../docs/_data/report_cases.json");

test("each report has a distinct matched, conflicting and unresolved specimen", () => {
  assert.equal(cases.length,25);
  for (const c of cases) {
    assert.ok(Object.hasOwn(c.record,c.field));
    assert.notEqual(c.record[c.field],null);
    assert.notDeepEqual(c.record[c.field],c.contrary);
    const packet = render(c,"builder","packet");
    const exported = JSON.parse(packet.match(/```json\n([\s\S]+?)\n```/)[1]);
    assert.equal(exported.task,c.task);
    assert.deepEqual(exported.records.map(r => r.fields), [
      c.record,{...c.record,[c.field]:c.contrary},{...c.record,[c.field]:null}
    ]);
    for (const reason of Object.values(c.reason)) assert.ok(packet.includes(reason));
    for (const term of [c.field,c.record[c.field],c.contrary]) assert.ok(render(c,"analyst","matrix").includes(String(term)));
    assert.ok(render(c,"owner","timeline").includes(c.decision_boundary));
    assert.ok(render(c,"writer","lesson").includes("Text equivalent:"));
  }
});

test("every role and worksheet produces a reproducible, task-specific sheet", () => {
  const sheets = new Set();
  for (const c of cases) for (const role of Object.keys(roles)) for (const method of Object.keys(methods)) {
    const md = render(c,role,method);
    assert.ok(md.includes(c.task));
    assert.ok(md.includes(c.field));
    assert.ok(md.includes(c.reason.hold) || md.includes(c.verification));
    assert.ok(md.includes(roles[role]) && md.includes(methods[method]));
    assert.ok(!md.includes("undefined"));
    assert.equal(md,render(c,role,method));
    sheets.add(md);
  }
  assert.equal(sheets.size,1000);
  assert.throws(() => render(cases[0],"unknown","rubric"));
  assert.throws(() => render(cases[0],"builder","unknown"));
});


test("the weekend schedule and archived export preserve their time boundaries", () => {
  const schedule = cases.find(c => c.slug === "report-day");
  const instant = new Date(schedule.record.start_utc);
  const localDay = timeZone => new Intl.DateTimeFormat("en-US",{timeZone,day:"numeric"}).format(instant);
  assert.equal(localDay("America/New_York"),"5");
  assert.equal(localDay("Europe/Paris"),"6");
  assert.ok(schedule.record.local_schedule.includes("America/New_York, June 5"));
  assert.ok(schedule.record.local_schedule.includes("Europe/Paris, June 6"));
  const example = cases.find(c => c.slug === "export-scope");
  assert.ok(Date.parse(example.record.received_utc) < Date.parse(example.record.cutoff_utc));
  assert.equal(example.field,"market");
});
