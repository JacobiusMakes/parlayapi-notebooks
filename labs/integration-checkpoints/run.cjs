#!/usr/bin/env node
"use strict";

const fs = require("node:fs");
const core = require("../../docs/checkpoint-assets/checkpoints.js");
const cases = require("../../docs/checkpoint-assets/cases.json");
const [id,variant,file] = process.argv.slice(2);
if (id==="--list") {
  for (const item of cases) console.log(item.id+"  "+item.title);
} else {
  const item = cases.find(c=>c.id===id);
  if (!item || !["initial","corrected","missing","--file"].includes(variant) || (variant==="--file")!==Boolean(file) || process.argv.length>5) {
    console.error("Use --list, CASE initial|corrected|missing, or CASE --file synthetic-input.json");
    process.exitCode=2;
  } else {
    try {
      let input;
      if (variant==="--file") {
        if (fs.statSync(file).size>65536) throw new Error("fixture too large");
        input=JSON.parse(fs.readFileSync(file,"utf8"));
      } else {
        input=core.fixture(item,variant);
      }
      const decision=core.diagnose(item,input);
      console.log(JSON.stringify({scenario:item.id,...decision,limit:item.limit},null,2));
    } catch {
      console.error("Provide a readable JSON fixture no larger than 64 KiB.");
      process.exitCode=2;
    }
  }
}
