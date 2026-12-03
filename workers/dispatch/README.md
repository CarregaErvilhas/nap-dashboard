# gh-dispatch

A Cloudflare Worker that starts the group's scheduled workflows with `workflow_dispatch`. GitHub's own scheduler delivers this organisation's crons hours late and folds the missed runs into one. The `schedule` in each workflow stays as a fallback.

The table is [`src/targets.js`](src/targets.js): hourly data, service health, the olh'o'posto station import, the four daily network refreshes and the weekly report. The report entry is disabled, for the reason given next to it. To add a target, add an entry and put any new minute into the cron in `wrangler.jsonc`.

One Cron Trigger, no routes, no `workers.dev`, no `fetch` handler, no dependencies and no build.

## Test

```bash
npm test
```

## Deploy

By merge, through Workers Builds. Settings of the Worker (Settings → Builds):

| Field | Value |
| --- | --- |
| Production branch | `main` |
| Root directory | `/workers/dispatch` |
| Build command | empty |
| Deploy command | `npx wrangler@4.162.0 deploy` |
| Build watch paths | `*`: redeploying on an unrelated merge is harmless, and the docs don't say what a narrower path is relative to |
| Non-production branch builds | off |

The Cloudflare GitHub app needs access to this repository. The wrangler version is pinned in the deploy command, not in `package.json`: raise it there.

## Secret

`GH_DISPATCH_TOKEN`, a Worker secret: a fine-grained personal access token owned by the organisation, limited to the repositories in the table, with the repository permission **Actions: Read and write** and no other chosen permission. Set it in the dashboard (Settings → Variables and Secrets), never in a file or a command line.

GitHub grants that permission per repository, not per workflow. The table limits what this Worker does, not what the token can do: whoever holds it, or can merge code into the Worker, can start any dispatchable workflow there (including the weekly report and `agents.yml`, which commit through their own credentials), cancel, re-run or disable workflows, and delete runs, artifacts and caches.

The token expires. From then on every dispatch fails with HTTP 401 and only GitHub's late crons are left, so renew it before the date GitHub emails about.

## Failures

Each dispatch logs one line with the HTTP status (Workers Logs). Anything other than 200 or 204, or a missing secret, fails the invocation. There are no retries. A `404` means the workflow file is not on `main`, or the token cannot see the repository.
