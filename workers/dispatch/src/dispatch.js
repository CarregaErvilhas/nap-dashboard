import { appJwt, installationToken } from "./auth.js";
import { buildRequest, send } from "./github.js";
import { dueTargets } from "./schedule.js";
import { OWNER, REF, TARGETS } from "./targets.js";

export function describe(target) {
  const inputs = target.inputs ? ` ${JSON.stringify(target.inputs)}` : "";
  return `${target.repo}/${target.workflow}${inputs}`;
}

export function dispatchRequest(target, token) {
  const body = { ref: REF };
  if (target.inputs) body.inputs = target.inputs;
  return buildRequest(`/repos/${OWNER}/${target.repo}/actions/workflows/${target.workflow}/dispatches`, token, {
    method: "POST",
    body,
  });
}

export async function dispatch(target, token, fetchFn = fetch) {
  const label = `dispatch ${describe(target)}`;
  // 204 without a body up to API version 2022-11-28, 200 with the run since.
  const response = await send(label, dispatchRequest(target, token), [200, 204], fetchFn);
  const run = response.status === 200 ? await response.json().catch(() => null) : null;
  console.log(`${label}: HTTP ${response.status}${run?.html_url ? ` ${run.html_url}` : ""}`);
}

function credentials(env) {
  const found = {
    DISPATCH_APP_CLIENT_ID: env.DISPATCH_APP_CLIENT_ID?.trim(),
    DISPATCH_APP_PRIVATE_KEY: env.DISPATCH_APP_PRIVATE_KEY?.trim(),
  };
  const missing = Object.keys(found).filter((name) => !found[name]);
  if (missing.length) throw new Error(`${missing.join(" and ")} not set: nothing dispatched`);
  return found;
}

// Throws when anything fails, so the invocation shows as failed in the Worker's
// logs. No retries: the next slot and GitHub's own cron cover a miss.
export async function run(scheduledTime, env, { targets = TARGETS, fetchFn = fetch } = {}) {
  const due = dueTargets(targets, scheduledTime);
  if (due.length === 0) return;
  const app = credentials(env);
  const jwt = await appJwt(app.DISPATCH_APP_CLIENT_ID, app.DISPATCH_APP_PRIVATE_KEY);
  const token = await installationToken([...new Set(due.map((target) => target.repo))], jwt, fetchFn);
  const results = await Promise.allSettled(due.map((target) => dispatch(target, token, fetchFn)));
  const failed = results.filter((result) => result.status === "rejected").length;
  if (failed) throw new Error(`${failed} of ${due.length} dispatches failed`);
}
