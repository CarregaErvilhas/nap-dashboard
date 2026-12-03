import { OWNER, REF, TARGETS } from "./targets.js";
import { dueTargets } from "./schedule.js";

const API = "https://api.github.com";
const TIMEOUT_MS = 10_000;

export function describe(target) {
  const inputs = target.inputs ? ` ${JSON.stringify(target.inputs)}` : "";
  return `${target.repo}/${target.workflow}${inputs}`;
}

export function buildRequest(target, token) {
  const body = { ref: REF };
  if (target.inputs) body.inputs = target.inputs;
  return {
    url: `${API}/repos/${OWNER}/${target.repo}/actions/workflows/${target.workflow}/dispatches`,
    init: {
      method: "POST",
      headers: {
        Accept: "application/vnd.github+json",
        Authorization: `Bearer ${token}`,
        "Content-Type": "application/json",
        // GitHub refuses requests without one, and Workers send none.
        "User-Agent": "gh-dispatch",
        "X-GitHub-Api-Version": "2026-03-10",
      },
      body: JSON.stringify(body),
      // A redirect is a failure: the token goes to api.github.com only.
      redirect: "manual",
    },
  };
}

export async function dispatch(target, token, fetchFn = fetch) {
  const label = describe(target);
  let response;
  try {
    const { url, init } = buildRequest(target, token);
    response = await fetchFn(url, { ...init, signal: AbortSignal.timeout(TIMEOUT_MS) });
  } catch (error) {
    // Never the message: an invalid header value is quoted in it, token and all.
    console.error(`dispatch ${label}: no response (${error.name})`);
    throw new Error(`dispatch ${label} failed`);
  }
  // 204 without a body up to API version 2022-11-28, 200 with the run since.
  if (response.status === 200 || response.status === 204) {
    const run = response.status === 200 ? await response.json().catch(() => null) : null;
    console.log(`dispatch ${label}: HTTP ${response.status}${run?.html_url ? ` ${run.html_url}` : ""}`);
    return;
  }
  const detail = (await response.text().catch(() => "")).replace(/\s+/g, " ").slice(0, 300);
  console.error(`dispatch ${label}: HTTP ${response.status} ${detail}`);
  throw new Error(`dispatch ${label} failed`);
}

// Throws when any dispatch fails, so the invocation shows as failed in the
// Worker's logs. No retries: the next slot and GitHub's own cron cover a miss.
export async function run(scheduledTime, env, { targets = TARGETS, fetchFn = fetch } = {}) {
  const due = dueTargets(targets, scheduledTime);
  if (due.length === 0) return;
  const token = env.GH_DISPATCH_TOKEN?.trim();
  if (!token) throw new Error("GH_DISPATCH_TOKEN is not set: nothing dispatched");
  const results = await Promise.allSettled(due.map((target) => dispatch(target, token, fetchFn)));
  const failed = results.filter((result) => result.status === "rejected").length;
  if (failed) throw new Error(`${failed} of ${due.length} dispatches failed`);
}
