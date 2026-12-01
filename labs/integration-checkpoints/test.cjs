"use strict";

const assert = require("node:assert/strict");
const {spawnSync} = require("node:child_process");
const path = require("node:path");
const core = require("../../docs/checkpoint-assets/checkpoints.js");
const cases = require("../../docs/checkpoint-assets/cases.json");
const unique = new Set();
assert.equal(cases.length,25);
assert.equal(new Set(cases.map(c=>c.id)).size,25);
for (const item of cases) {
  for (const [variant,state] of [["initial","blocked"],["corrected","passed"],["missing","unverified"]]) {
    const input = core.fixture(item,variant);
    const original = JSON.stringify(input);
    assert.equal(core.diagnose(item,input).state,state,item.id+" "+variant);
    assert.equal(JSON.stringify(input),original);
  }
  const malformed = {...core.fixture(item,"corrected"),[item.field]:{}};
  assert.equal(core.diagnose(item,malformed).state,"unverified");
  for (const role of core.roles) {
    for (const [format] of core.formats) {
      const text=core.markdown(core.sheet(item,role,format));
      assert(text.includes(item.limit) && text.includes(role.action));
      unique.add(text);
    }
  }
}
assert.equal(unique.size,1000);
const c=id=>cases.find(item=>item.id===id);
function changed(id,extra) {
  const item=c(id);
  return core.diagnose(item,{...core.fixture(item,"corrected"),...extra}).state;
}
assert.equal(changed("market-scope",{brief_market:"totals"}),"blocked");
assert.equal(changed("write-timeout",{receipt_operation_id:"another-operation"}),"blocked");
assert.equal(changed("rate-limit",{attempts_left:0}),"blocked");
assert.equal(changed("date-boundary",{observed_at:"2026-03-08T23:30:00"}),"blocked");
assert.equal(changed("stream-gap",{received:[]}),"blocked");
assert.equal(changed("callback-verdict",{verifier_result:"unreadable"}),"blocked");
assert.equal(changed("initial-snapshot",{frame_types:[]}),"blocked");
assert.equal(changed("environment-diff",{teammate_settings:{mode:"sandbox"}}),"unverified");
assert.equal(changed("serving-evidence",{served_version:"demo-1"}),"blocked");
const cli=path.join(__dirname,"run.cjs");
const result=spawnSync(process.execPath,[cli,"market-scope","corrected"],{encoding:"utf8"});
assert.equal(result.status,0);
assert.equal(JSON.parse(result.stdout).state,"passed");
assert.equal(spawnSync(process.execPath,[cli,"unknown","initial"]).status,2);
console.log("25 original, corrected and missing-field triplets; 1,000 distinct role worksheets; CLI and regression checks passed.");
