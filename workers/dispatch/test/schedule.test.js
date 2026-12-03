import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";
import { describe } from "../src/dispatch.js";
import { dueTargets } from "../src/schedule.js";
import { TARGETS } from "../src/targets.js";

// 2001-01-01 is a Monday.
const at = (day, hour, minute) => Date.UTC(2001, 0, day, hour, minute);
const due = (time, targets = TARGETS) => dueTargets(targets, time).map(describe);
const withReport = TARGETS.map((target) => ({ ...target, enabled: true }));
const REPORT = 'nap-dashboard/refresh.yml {"report":"true"}';

test("each slot dispatches its targets", () => {
  assert.deepEqual(due(at(2, 5, 7)), ["nap-dashboard/hourly.yml", "nap-dashboard/healthz.yml"]);
  for (const minute of [22, 37, 52]) {
    assert.deepEqual(due(at(2, 5, minute)), ["nap-dashboard/healthz.yml"]);
  }
  assert.deepEqual(due(at(2, 5, 23)), ["OlhaOPosto/import-stations.yml"]);
  assert.deepEqual(due(at(2, 8, 49)), ["nap-dashboard/refresh.yml"]);
  assert.deepEqual(due(at(2, 9, 49)), []);
  assert.deepEqual(due(at(2, 5, 8)), []);
});

test("the weekly report is Monday 06:00 only", () => {
  assert.deepEqual(due(at(1, 6, 0), withReport), [REPORT]);
  assert.deepEqual(due(at(2, 6, 0), withReport), []);
  assert.deepEqual(due(at(1, 7, 0), withReport), []);
});

test("the weekly report is off", () => {
  assert.deepEqual(due(at(1, 6, 0)), []);
});

test("a late start inside the slot's minute still matches", () => {
  assert.deepEqual(due(at(2, 5, 23) + 59_999), ["OlhaOPosto/import-stations.yml"]);
});

function cron() {
  const text = readFileSync(new URL("../wrangler.jsonc", import.meta.url), "utf8");
  return JSON.parse(text.replace(/^\s*\/\/.*$/gm, "")).triggers.crons;
}

test("one cron trigger, with exactly the minutes of the table", () => {
  const crons = cron();
  assert.equal(crons.length, 1);
  const [minutes, ...rest] = crons[0].split(" ");
  assert.deepEqual(rest, ["*", "*", "*", "*"]);
  const wanted = [...new Set(TARGETS.flatMap((target) => target.minutes))].sort((a, b) => a - b);
  assert.deepEqual(minutes.split(",").map(Number), wanted);
});

test("a week of cron slots gives the expected number of runs", () => {
  const minutes = cron()[0].split(" ")[0].split(",").map(Number);
  const count = {};
  for (let day = 1; day <= 7; day++) {
    for (let hour = 0; hour < 24; hour++) {
      for (const minute of minutes) {
        for (const name of due(at(day, hour, minute), withReport)) count[name] = (count[name] ?? 0) + 1;
      }
    }
  }
  assert.deepEqual(count, {
    "nap-dashboard/hourly.yml": 168,
    "nap-dashboard/healthz.yml": 672,
    "OlhaOPosto/import-stations.yml": 168,
    "nap-dashboard/refresh.yml": 28,
    [REPORT]: 1,
  });
});
