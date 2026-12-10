import { appJwt, installationToken } from "./auth.js";
import { buildRequest, send } from "./github.js";
import { dueTargets } from "./schedule.js";
import { OWNER, REF, TARGETS } from "./targets.js";

export function describe(target) {
  const inputs = target.inputs ? ` ${JSON.stringify(target.inputs)}` : "";
  return `${target.repo}/${target.workflow}${inputs}`;
}

// A repository and a workflow file name, nothing that could add a path
// segment: a later edit of the table cannot send the request elsewhere
// within the token's scope.
const NAME = /^[A-Za-z0-9._-]+$/;
const WORKFLOW = /^[A-Za-z0-9._-]+\.ya?ml$/;

export function dispatchRequest(target, token) {
  if (!NAME.test(target.repo) || target.repo.startsWith(".") || !WORKFLOW.test(target.workflow)) {
    throw new Error(`dispatch ${describe(target)}: not a repository and workflow name`);
  }
  const body = { ref: REF };
  if (target.inputs) body.inputs = target.inputs;
  const path = `/repos/${OWNER}/${encodeURIComponent(target.repo)}/actions/workflows/${encodeURIComponent(target.workflow)}/dispatches`;
  return buildRequest(path, token, {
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
  // The token is good for an hour; this run needs it no longer. Best effort:
  // a failed revoke is logged and changes nothing else.
  await send("revoke installation token", buildRequest("/installation/token", token, { method: "DELETE" }), [204], fetchFn)
    .catch(() => {});
  const failed = results.filter((result) => result.status === "rejected").length;
  if (failed) throw new Error(`${failed} of ${due.length} dispatches failed`);
}
