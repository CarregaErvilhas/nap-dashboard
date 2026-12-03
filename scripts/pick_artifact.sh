#!/usr/bin/env bash
# Prints the id of the newest artifact NAME uploaded by job JOB of a trusted
# run of WORKFLOW, or nothing when no run qualifies. Used by pages.yml for every
# artifact it publishes, and by hourly.yml to restore its state.
#
#   bash scripts/pick_artifact.sh <name> <workflow file> <job id>
#   bash scripts/pick_artifact.sh network refresh.yml refresh
#
# A trusted run is one of .github/workflows/<workflow file>, on main of this
# repo, triggered by schedule or workflow_dispatch, whose job JOB (latest
# attempt) finished with success. The artifact search is repo-wide, and a
# pull_request from a fork can upload an artifact with the same name: hence the
# filter. It checks the job, not the run: the run is often still going (the
# job that dispatches the deploy runs last) or a sibling job failed, and
# neither says anything about this artifact. JOB is the job's id in the
# workflow; the producing jobs have no "name:", so the API reports the id.
#
# Needs GH_TOKEN (actions: read), GITHUB_REPOSITORY and REPO_ID
# (github.repository_id) in the environment. NAME, WORKFLOW and JOB come from
# the workflow file, never from data.
set -euo pipefail

[ $# -eq 3 ] || { echo "pick_artifact: usage: <name> <workflow file> <job id>" >&2; exit 2; }
name="$1"
wf=".github/workflows/$2"
job="$3"
[[ "$name" =~ ^[a-z0-9-]+$ && "$2" =~ ^[a-z0-9-]+\.yml$ && "$job" =~ ^[a-z0-9_-]+$ ]] || { echo "pick_artifact: bad arguments" >&2; exit 2; }

cands=$(gh api "repos/$GITHUB_REPOSITORY/actions/artifacts?name=$name&per_page=50" \
  --jq "[.artifacts[] | select((.expired | not)
          and .workflow_run.head_branch == \"main\"
          and (.workflow_run.head_repository_id | tostring) == \"$REPO_ID\")]
        | sort_by(.created_at) | reverse | .[] | \"\(.id) \(.workflow_run.id)\"")
while read -r aid rid; do
  [ -n "$aid" ] || continue
  ok=$(gh api "repos/$GITHUB_REPOSITORY/actions/runs/$rid" --jq \
    "(.path == \"$wf\")
     and (.event == \"schedule\" or .event == \"workflow_dispatch\")
     and .head_branch == \"main\"
     and (.head_repository.id | tostring) == \"$REPO_ID\"")
  [ "$ok" = "true" ] || continue
  ok=$(gh api "repos/$GITHUB_REPOSITORY/actions/runs/$rid/jobs?per_page=100" --jq \
    "any(.jobs[]; .name == \"$job\" and .conclusion == \"success\")")
  if [ "$ok" = "true" ]; then
    echo "$name: artifact $aid of run $rid (job $job)" >&2
    echo "$aid"
    exit 0
  fi
done <<< "$cands"
echo "$name: no artifact from a successful $job job of a trusted $wf run" >&2
