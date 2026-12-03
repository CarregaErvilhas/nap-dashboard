# gh-dispatch

A Cloudflare Worker that starts the group's scheduled workflows with `workflow_dispatch`. GitHub's own scheduler delivers this organisation's crons hours late and folds the missed runs into one. The `schedule` in each workflow stays as a fallback.

The table is [`src/targets.js`](src/targets.js): hourly data, service health, the olh'o'posto station import, the four daily network refreshes and the weekly report. The `gate` job in `refresh.yml` makes a late cron exit when the dispatched run already did the work. To add a target, add an entry, put any new minute into the cron in `wrangler.jsonc`, update the expected slots and weekly counts in `test/schedule.test.js` and install the GitHub App on any new repository.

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

## GitHub App

The Worker signs in as a GitHub App owned by the organisation. Each slot with work buys one installation token (1 h) for just the repositories it dispatches to.

| App setting | Value |
| --- | --- |
| Webhook | off |
| Repository permissions | **Actions: Read and write** (Metadata read comes with it) |
| Where it can be installed | only on this account |
| Installed on | the repositories in the table, nothing else |

Under Settings → Variables and Secrets of the Worker:

| Name | Type | Value |
| --- | --- | --- |
| `DISPATCH_APP_CLIENT_ID` | Text | the App's Client ID |
| `DISPATCH_APP_PRIVATE_KEY` | Secret | the whole `.pem` GitHub downloads, `BEGIN` and `END` lines included |

`keep_vars` in `wrangler.jsonc` stops a deploy from deleting the variable. Never put the key in a file of the repository or a command line, and don't leave the download lying around.

The key doesn't expire. To rotate it, generate a new one in the App's settings, replace the secret, then delete the old one there. Deleting a key is also how a leaked one is revoked.

GitHub grants the Actions permission per repository, not per workflow. The table limits what this Worker does, not what the App can do: whoever holds the key, or can merge code into the Worker, can start any dispatchable workflow there (including the weekly report and `agents.yml`, which commit through their own credentials), cancel, re-run or disable workflows, and delete runs, artifacts and caches. The App can't push.

## Failures

Each dispatch logs one line with the HTTP status (Workers Logs). Any failure, in signing in or in a dispatch, fails the invocation, and so does a missing variable or secret. There are no retries. A `404` on `app installation` means the Client ID and key don't match an installation; a `422` on `installation token`, that the App isn't installed on that repository; a `404` on a dispatch, that the workflow file is not on `main`.
