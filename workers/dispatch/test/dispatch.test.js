import assert from "node:assert/strict";
import { beforeEach, mock, test } from "node:test";
import { buildRequest, run } from "../src/dispatch.js";
import worker from "../src/index.js";

const TOKEN = "test-token-value";
const env = { GH_DISPATCH_TOKEN: TOKEN };
const slot = Date.UTC(2001, 0, 2, 5, 7); // two targets are due
let lines;

beforeEach(() => {
  mock.restoreAll();
  lines = [];
  for (const level of ["log", "error"]) {
    mock.method(console, level, (...args) => lines.push(args.join(" ")));
  }
});

const reply = (status, body = null) => async () => new Response(body, { status });

test("the request is a workflow_dispatch on main", () => {
  const { url, init } = buildRequest({ repo: "nap-dashboard", workflow: "hourly.yml" }, TOKEN);
  assert.equal(url, "https://api.github.com/repos/CarregaErvilhas/nap-dashboard/actions/workflows/hourly.yml/dispatches");
  assert.equal(init.method, "POST");
  assert.equal(init.redirect, "manual");
  assert.equal(init.headers.Authorization, `Bearer ${TOKEN}`);
  assert.equal(init.headers.Accept, "application/vnd.github+json");
  assert.ok(init.headers["User-Agent"]);
  assert.ok(init.headers["X-GitHub-Api-Version"]);
  assert.deepEqual(JSON.parse(init.body), { ref: "main" });
});

test("inputs go in the body when the target has them", () => {
  const { init } = buildRequest({ repo: "r", workflow: "w.yml", inputs: { report: "true" } }, TOKEN);
  assert.deepEqual(JSON.parse(init.body), { ref: "main", inputs: { report: "true" } });
});

test("204 and 200 are logged as dispatched, without the token", async () => {
  await run(slot, env, { fetchFn: reply(204) });
  await run(slot, env, { fetchFn: reply(200, JSON.stringify({ html_url: "https://example.test/run" })) });
  assert.equal(lines.length, 4);
  assert.match(lines[0], /hourly\.yml: HTTP 204$/);
  assert.match(lines[3], /HTTP 200 https:\/\/example\.test\/run$/);
  assert.ok(!lines.join("\n").includes(TOKEN));
});

test("a failure is an error, and the other targets are still dispatched", async () => {
  const urls = [];
  const fetchFn = async (url) => {
    urls.push(url);
    return url.includes("hourly") ? new Response('{"message":"Not Found"}', { status: 404 }) : new Response(null, { status: 204 });
  };
  await assert.rejects(run(slot, env, { fetchFn }), /1 of 2 dispatches failed/);
  assert.equal(urls.length, 2);
  assert.ok(lines.some((line) => /hourly\.yml: HTTP 404 .*Not Found/.test(line)));
  assert.ok(!lines.join("\n").includes(TOKEN));
});

test("a redirect counts as a failure", async () => {
  await assert.rejects(run(slot, env, { fetchFn: reply(307) }), /2 of 2/);
});

test("a thrown fetch error never reaches the log with its message", async () => {
  const fetchFn = async () => {
    throw new TypeError(`"Bearer ${TOKEN}" is an invalid header value`);
  };
  await assert.rejects(run(slot, env, { fetchFn }), /2 of 2/);
  assert.ok(lines.every((line) => line.includes("no response (TypeError)")));
  assert.ok(!lines.join("\n").includes(TOKEN));
});

test("without the secret nothing is sent", async () => {
  const fetchFn = mock.fn(reply(204));
  await assert.rejects(run(slot, {}, { fetchFn }), /GH_DISPATCH_TOKEN is not set/);
  assert.equal(fetchFn.mock.callCount(), 0);
});

test("a slot with nothing due does nothing, even without the secret", async () => {
  await run(Date.UTC(2001, 0, 2, 5, 49), {});
});

test("a pasted trailing newline is trimmed from the token", async () => {
  let sent;
  await run(slot, { GH_DISPATCH_TOKEN: `${TOKEN}\n` }, {
    fetchFn: async (url, init) => {
      sent = init.headers.Authorization;
      return new Response(null, { status: 204 });
    },
  });
  assert.equal(sent, `Bearer ${TOKEN}`);
});

test("the Worker only handles the cron", () => {
  assert.deepEqual(Object.keys(worker), ["scheduled"]);
});
