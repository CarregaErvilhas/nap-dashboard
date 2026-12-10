import assert from "node:assert/strict";
import { generateKeyPairSync, verify } from "node:crypto";
import { beforeEach, mock, test } from "node:test";
import { appJwt } from "../src/auth.js";
import { dispatchRequest, run } from "../src/dispatch.js";
import worker from "../src/index.js";

// Generated on each run: no key is ever committed.
const pair = generateKeyPairSync("rsa", { modulusLength: 2048 });
const pkcs1 = pair.privateKey.export({ type: "pkcs1", format: "pem" });
const pkcs8 = pair.privateKey.export({ type: "pkcs8", format: "pem" });
const CLIENT_ID = "test-client-id";
const TOKEN = "test-installation-token";
const env = { DISPATCH_APP_CLIENT_ID: CLIENT_ID, DISPATCH_APP_PRIVATE_KEY: pkcs1 };
const slot = Date.UTC(2001, 0, 2, 5, 7); // two targets are due
const keyLine = pkcs1.split("\n")[1];
let lines;
let calls;

beforeEach(() => {
  mock.restoreAll();
  lines = [];
  calls = [];
  for (const level of ["log", "error"]) {
    mock.method(console, level, (...args) => lines.push(args.join(" ")));
  }
});

const reply = (status, body = null) => new Response(body === null ? null : JSON.stringify(body), { status });

// A GitHub that answers each of the three calls, unless a test overrides one.
function github({ installation, token, dispatch } = {}) {
  return async (url, init) => {
    calls.push({ url, init });
    if (url.endsWith("/installation")) return installation?.(url) ?? reply(200, { id: 42 });
    if (url.endsWith("/access_tokens")) return token?.(url) ?? reply(201, { token: TOKEN });
    if (url.endsWith("/installation/token")) return reply(204);
    return dispatch?.(url) ?? reply(204);
  };
}

const bearer = (call) => call.init.headers.Authorization.replace("Bearer ", "");

function decode(jwt) {
  const [header, payload, signature] = jwt.split(".");
  const signed = verify("RSA-SHA256", Buffer.from(`${header}.${payload}`), pair.publicKey, Buffer.from(signature, "base64url"));
  const json = (part) => JSON.parse(Buffer.from(part, "base64url"));
  return { signed, header: json(header), payload: json(payload) };
}

function noSecretInLogs() {
  const text = lines.join("\n");
  assert.ok(!text.includes(TOKEN));
  assert.ok(!text.includes(keyLine));
  for (const call of calls) assert.ok(!text.includes(bearer(call)));
}

for (const [name, pem] of [
  ["PKCS#1, as GitHub downloads it", pkcs1],
  ["PKCS#8", pkcs8],
  ["CRLF line breaks", pkcs1.replaceAll("\n", "\r\n")],
  ["line breaks turned into spaces", pkcs1.replaceAll("\n", " ")],
  ["literal \\n instead of line breaks", pkcs1.replaceAll("\n", "\\n")],
]) {
  test(`the App JWT is signed with a key in ${name}`, async () => {
    const jwt = decode(await appJwt(CLIENT_ID, pem, 1_000_000_000));
    assert.ok(jwt.signed);
    assert.deepEqual(jwt.header, { alg: "RS256", typ: "JWT" });
    assert.deepEqual(jwt.payload, { iat: 999_940, exp: 1_000_540, iss: CLIENT_ID });
  });
}

test("an unusable key fails without quoting it", async () => {
  const broken = `-----BEGIN RSA PRIVATE KEY-----\n${keyLine}\n-----END RSA PRIVATE KEY-----`;
  const unfinished = `-----BEGIN PRIVATE KEY-----\n${keyLine}`;
  for (const pem of ["not a key", broken, unfinished]) {
    await assert.rejects(appJwt(CLIENT_ID, pem), (error) => /not a usable RSA private key/.test(error.message) && !error.message.includes(keyLine));
  }
});

test("a slot buys one token, limited to its repositories and to Actions", async () => {
  await run(slot, env, { fetchFn: github() });
  const [installation, token, ...rest] = calls;
  const revoke = rest.pop();
  const dispatches = rest;
  // The token is revoked once the slot is done with it.
  assert.equal(revoke.url, "https://api.github.com/installation/token");
  assert.equal(revoke.init.method, "DELETE");
  assert.equal(bearer(revoke), TOKEN);
  assert.equal(installation.url, "https://api.github.com/orgs/CarregaErvilhas/installation");
  assert.equal(installation.init.method, "GET");
  assert.ok(decode(bearer(installation)).signed);
  assert.equal(token.url, "https://api.github.com/app/installations/42/access_tokens");
  assert.equal(token.init.method, "POST");
  assert.deepEqual(JSON.parse(token.init.body), { repositories: ["nap-dashboard"], permissions: { actions: "write" } });
  assert.equal(dispatches.length, 2);
  for (const call of dispatches) assert.equal(bearer(call), TOKEN);
  for (const call of calls) {
    assert.equal(call.init.redirect, "manual");
    assert.ok(call.init.headers["User-Agent"]);
    assert.ok(call.init.signal);
  }
});

test("the station import asks for its own repository", async () => {
  await run(Date.UTC(2001, 0, 2, 5, 23), env, { fetchFn: github() });
  assert.deepEqual(JSON.parse(calls[1].init.body).repositories, ["OlhaOPosto"]);
});

test("a repository or workflow that could add a path segment is refused", () => {
  for (const target of [{ repo: "../x", workflow: "w.yml" }, { repo: "r", workflow: "a/b.yml" }, { repo: "r", workflow: "w.yml?x" }, { repo: ".github", workflow: "w.yml" }]) {
    assert.throws(() => dispatchRequest(target, TOKEN), /not a repository and workflow name/);
  }
});

test("the dispatch is a workflow_dispatch on main, with inputs only when set", () => {
  const plain = dispatchRequest({ repo: "nap-dashboard", workflow: "hourly.yml" }, TOKEN);
  assert.equal(plain.url, "https://api.github.com/repos/CarregaErvilhas/nap-dashboard/actions/workflows/hourly.yml/dispatches");
  assert.equal(plain.init.method, "POST");
  assert.deepEqual(JSON.parse(plain.init.body), { ref: "main" });
  const report = dispatchRequest({ repo: "r", workflow: "w.yml", inputs: { report: "true" } }, TOKEN);
  assert.deepEqual(JSON.parse(report.init.body), { ref: "main", inputs: { report: "true" } });
});

test("204 and 200 are logged as dispatched, without any credential", async () => {
  await run(slot, env, { fetchFn: github() });
  await run(slot, env, { fetchFn: github({ dispatch: () => reply(200, { html_url: "https://example.test/run" }) }) });
  assert.equal(lines.length, 4);
  assert.match(lines[0], /hourly\.yml: HTTP 204$/);
  assert.match(lines[3], /HTTP 200 https:\/\/example\.test\/run$/);
  noSecretInLogs();
});

test("a failure is an error, and the other targets are still dispatched", async () => {
  const dispatch = (url) => (url.includes("hourly") ? reply(404, { message: "Not Found" }) : reply(204));
  await assert.rejects(run(slot, env, { fetchFn: github({ dispatch }) }), /1 of 2 dispatches failed/);
  assert.equal(calls.length, 5);   // installation, token, two dispatches, revoke
  assert.ok(lines.some((line) => /hourly\.yml: HTTP 404 .*Not Found/.test(line)));
  noSecretInLogs();
});

test("a redirect counts as a failure", async () => {
  await assert.rejects(run(slot, env, { fetchFn: github({ dispatch: () => reply(307) }) }), /2 of 2/);
});

test("without an installation or a token nothing is dispatched", async () => {
  await assert.rejects(run(slot, env, { fetchFn: github({ installation: () => reply(404, { message: "Not Found" }) }) }), /app installation failed/);
  assert.equal(calls.length, 1);
  calls = [];
  await assert.rejects(run(slot, env, { fetchFn: github({ token: () => reply(422, { message: "no access" }) }) }), /installation token failed/);
  assert.equal(calls.length, 2);
  noSecretInLogs();
});

test("a successful token answer is never logged, even when unexpected", async () => {
  await assert.rejects(run(slot, env, { fetchFn: github({ token: () => reply(200, { token: TOKEN }) }) }), /installation token failed/);
  const garbled = () => new Response(`${TOKEN} is not JSON`, { status: 201 });
  await assert.rejects(run(slot, env, { fetchFn: github({ token: garbled }) }), (error) => /no token/.test(error.message) && !error.message.includes(TOKEN));
  noSecretInLogs();
});

test("a thrown fetch error never reaches the log with its message", async () => {
  const dispatch = () => {
    throw new TypeError(`"Bearer ${TOKEN}" is an invalid header value`);
  };
  await assert.rejects(run(slot, env, { fetchFn: github({ dispatch }) }), /2 of 2/);
  assert.ok(lines.every((line) => line.includes("no response (TypeError)")));
  noSecretInLogs();
});

test("without the variable or the secret nothing is sent", async () => {
  for (const [name, partial] of [
    ["DISPATCH_APP_CLIENT_ID", { DISPATCH_APP_PRIVATE_KEY: pkcs1 }],
    ["DISPATCH_APP_PRIVATE_KEY", { DISPATCH_APP_CLIENT_ID: CLIENT_ID }],
  ]) {
    await assert.rejects(run(slot, partial, { fetchFn: github() }), new RegExp(`^Error: ${name} not set`));
  }
  assert.equal(calls.length, 0);
});

test("a slot with nothing due does nothing, even without credentials", async () => {
  await run(Date.UTC(2001, 0, 2, 5, 49), {}, { fetchFn: github() });
  assert.equal(calls.length, 0);
});

test("the Worker only handles the cron", () => {
  assert.deepEqual(Object.keys(worker), ["scheduled"]);
});
