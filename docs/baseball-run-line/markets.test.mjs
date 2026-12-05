import assert from "node:assert/strict";
import test from "node:test";
import { createHash } from "node:crypto";
import { readFileSync } from "node:fs";
import { VERSION } from "./parlay-api-0.5.0.js";
import { chicagoShare, scenarios, winningSides } from "./markets.js";

test("the example uses the unmodified ES module from SDK 0.5.0", () => {
  const bytes = readFileSync(new URL("./parlay-api-0.5.0.js", import.meta.url));
  assert.equal(createHash("sha256").update(bytes).digest("hex"), "1bc251518e37c31c41798a56c9e5f479f1df41d1a29c4d753205761989d31dfc");
  assert.equal(VERSION, "0.5.0");
});

test("the real score and alternate finals grade the moneyline and run line separately", () => {
  assert.deepEqual(scenarios.map(s => winningSides(s.chicago, s.cleveland)), [
    { moneyline: "Chicago", runline: "Cleveland +1.5" },
    { moneyline: "Chicago", runline: "Chicago −1.5" },
    { moneyline: "Cleveland", runline: "Cleveland +1.5" }
  ]);
  assert.deepEqual(winningSides(1, 0), winningSides(8, 7));
  for (const runs of [[0, 0], [1.5, 0], [-1, 2], [NaN, 3]]) {
    assert.throws(() => winningSides(...runs));
  }
});

test("each complete market normalizes its own two example prices", () => {
  assert.ok(Math.abs(chicagoShare("-150", "+130") - 69 / 119) < 1e-12);
  assert.ok(Math.abs(chicagoShare("+135", "-155") - (100 / 235) / (100 / 235 + 155 / 255)) < 1e-12);
  assert.equal(chicagoShare("−110", " -110 "), 0.5);
  assert.equal(chicagoShare("+100", "-100"), 0.5);
});

test("missing and malformed prices cannot leave a plausible normalized pair", () => {
  for (const value of ["", " ", "99", "-99", "−0", "1e3", "1.5", "Infinity", null, true, "9007199254740992"]) {
    assert.equal(chicagoShare(value, "-110"), null);
    assert.equal(chicagoShare("-110", value), null);
  }
});
