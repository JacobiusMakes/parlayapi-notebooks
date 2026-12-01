"use strict";

const core = require("../../docs/checkpoint-assets/checkpoints.js");
const cases = require("../../docs/checkpoint-assets/cases.json");
const entries = {};
for (const item of cases) {
  for (const variant of ["initial","corrected","missing"]) {
    entries["fixtures/"+item.id+"/"+variant+".json"] = JSON.stringify(core.fixture(item,variant),null,2)+"\n";
  }
  for (const role of core.roles) {
    for (const [format] of core.formats) {
      entries["worksheets/"+item.id+"/"+role.id+"/"+format+".md"] = core.markdown(core.sheet(item,role,format));
    }
  }
}
process.stdout.write(JSON.stringify(entries));
