---
title: "CI optimizer"
source: https://docs.grok.com/build/agents-window/origin/ci-optimizer
path: /build/agents-window/origin/ci-optimizer
---

#### Origin

# CI optimizer

CI optimizer skips redundant CI runs on pull requests in the middle of a stack. When you stack pull requests, each branch includes every commit below it; running full CI on every intermediate pull request duplicates checks that the bottom and top of the stack already cover.

You configure CI optimizer per repository in [Grok Dashboard > Origin > CI optimizer](https://grok.com/dashboard/origin/ci-optimizer). Origin CI applies repository settings automatically, and external CI systems such as GitHub Actions and Buildkite query an Origin HTTP endpoint before running build jobs.

## How it works

For each pull request run, CI optimizer places the pull request in its stack and decides whether CI can skip (`skip: true`) or must run (`skip: false`). Both Origin-hosted repositories and mirrored GitHub repositories follow the same rules:

* When CI optimizer is off for a repository, every pull request runs CI.
* CI always runs on the bottom `N` open pull requests in each stack (`1` to `10`, default `1`), starting from the pull request targeting the default branch or whose parent merged or closed.
* When **Always run on the top pull request** is on (default), CI runs on the top non-draft pull request so the combined stack is tested before merging.
* Draft children don't cause the pull request below them to lose top-of-stack status, and a draft pull request at the top of a stack skips CI unless it falls within the bottom `N` pull requests.
* CI always runs if the pull request's stack isn't known yet, if its placement is ambiguous or cyclic, if an Origin-hosted stack exceeds 500 changes, if a mirrored pull request's stack position can't be confirmed, or if any lookup error occurs.

Non-pull-request events—branch pushes, scheduled runs, and merge queue runs—are never skipped.

## Supported repositories

CI optimizer is available on team codebases once Origin is enabled. Personal codebases don't support CI optimizer.

| Source | Supported repositories | How CI checks decisions |
| --- | --- | --- |
| Origin | Standard repositories hosted on Origin, detached from GitHub, or mirrored outbound to GitHub | Automatic in Origin CI; Bearer token on the Origin decision endpoint for external CI |
| GitHub | Live inbound [GitHub mirrors](https://docs.grok.com/build/agents-window/origin/mirror-github) | Organization token on the mirrored GitHub endpoint from GitHub Actions or Buildkite |

Repositories that are still completing an initial sync or switching mirror direction aren't served until syncing finishes.

> [!NOTE]
>
> Turning CI optimizer on for a mirrored GitHub repository, or creating a token for mirrored GitHub repositories, requires a plan that supports GitHub mirroring. Viewing the page requires namespace and repository settings read access; changing settings or managing tokens requires write access.

## Configure repository settings

Each eligible repository in your codebase starts with CI optimizer turned off (**Every pull request**). Settings apply per repository and take effect immediately.

1. **Open CI optimizer settings**

   Go to [Grok Dashboard > Origin > CI optimizer](https://grok.com/dashboard/origin/ci-optimizer). Under **Repositories**, each row shows the repository name, **Source** (**Origin** or **GitHub**), **Status** (**On** or **Off**), and **Runs CI on**.

2. **Edit a repository**

   Select **Edit** on the repository row.

3. **Choose which pull requests run CI**

   Set **Run CI on the bottom** from `1 pull request` to `10 pull requests`, toggle **Always run on the top pull request** on or off, and turn the setting on. When off, CI runs on every pull request.

4. **Save the setting**

   Select **Save**. The **Runs CI on** column updates to reflect the rule: **Every pull request**, **Bottom pull request**, **Bottom N pull requests**, **Bottom and top pull requests**, or **Bottom N and top pull requests**.

## Manage tokens

External CI systems authenticate with a CI optimizer token created under **Tokens** on [Grok Dashboard > Origin > CI optimizer](https://grok.com/dashboard/origin/ci-optimizer). Origin CI on Origin-hosted repositories reads settings directly and doesn't need a token.

### Token scopes

Tokens carry only `repository:ci_optimizer:read` and are scoped to one of two targets:

| Scope (**For**) | Covers | Secret name | Network and rate limits |
| --- | --- | --- | --- |
| **Origin repositories** | All Origin-hosted repositories in your codebase (one token per codebase; survives codebase renames) | `ORIGIN_CI_OPTIMIZER_TOKEN` | Enforces your team's [inbound IP allowlist](https://docs.grok.com/build/agents-window/security/network-controls); 600 decisions per minute |
| **Mirrored GitHub repositories** | Mirrored GitHub repositories owned by that GitHub organization in your codebase (up to 1,000 organizations per codebase) | `CI_OPTIMIZER_TOKEN` | Exempt from inbound IP allowlists so GitHub-hosted runners can reach it |

Each token works only on its matching endpoint. Sending an Origin-hosted token to the mirrored GitHub endpoint, or a GitHub-scoped token to the Origin decision endpoint, returns HTTP `401`.

### Create a token

1. **Open the New token dialog**

   Under **Tokens** on [Grok Dashboard > Origin > CI optimizer](https://grok.com/dashboard/origin/ci-optimizer), select **New token**.

2. **Choose the token scope**

   In **For**, select **Origin repositories** or **Mirrored GitHub repositories**. For mirrored GitHub repositories, enter the **GitHub organization** (or user) login as it appears on GitHub, such as `acme`.

3. **Create and store the secret**

   Select **Create** and copy the token (prefixed with `gco_`). Origin stores only its SHA-256 hash and shows the value once. Store it as a secret in your CI provider.

Creating a token for a scope that already has one replaces the existing token immediately.

### Rotate or revoke a token

In the **Tokens** table, open the action menu on a token row and select **Rotate** or **Revoke**.

Rotating mints a new token (shown once) and invalidates the previous token immediately. Pipelines still sending the old token receive HTTP `401` and fall back to running CI on every pull request until you update the secret.

Revoking deletes the token immediately. Pipelines sending it fall back to running CI on every pull request without failing builds. Revocation works even if CI optimizer isn't active on the codebase.

## Add the CI step

How you connect CI depends on where the repository is hosted and which CI system runs your builds.

### Origin CI

Origin CI requires no workflow changes or tokens. Turn CI optimizer on for the repository in [Grok Dashboard > Origin > CI optimizer](https://grok.com/dashboard/origin/ci-optimizer).

Before each pull request run, Origin CI compiles the workflow configuration and checks the optimizer decision:

* On a skip, Origin CI plans no jobs and posts every job's check and the `Origin CI` rollup as `skipped`, with the reason in the rollup summary. Branch rules and the merge queue treat `skipped` checks as passing.
* When a pull request's place in the stack changes—for example, when a draft is published, when the pull request above it merges or closes, or when its base branch changes—Origin CI re-evaluates the pull request and reruns it if CI is now required.
* Branch pushes, scheduled runs, and merge queue runs are never skipped.

### External CI on Origin repositories

External CI on an Origin-hosted repository—such as a Buildkite pipeline triggered by Origin webhooks—queries the Origin decision endpoint with your `ORIGIN_CI_OPTIMIZER_TOKEN` as a Bearer token:

```text
POST https://api.cursor.com/v1/origin/ci-optimizer/api/v1/origin/decision
```

Send `owner_slug`, `name`, and `pull_number` as JSON:

```json
{
  "owner_slug": "acme",
  "name": "api-server",
  "pull_number": 42
}
```

A pull request's author controls the files checked out by its build, so keep `ORIGIN_CI_OPTIMIZER_TOKEN` out of any build that checks out pull request code. Define the decision step below in a separate decision pipeline's settings in Buildkite (not in the repository), skip checkout so `.buildkite/hooks` never runs, and grant `ORIGIN_CI_OPTIMIZER_TOKEN` only to that pipeline. When the optimizer answers `skip: true`, the step exits `0` and Origin sees a passing check. On any other response or failure, it triggers `<YOUR_PIPELINE_SLUG>` as a separate build on the same commit without exposing the token:

```yaml
steps:
  - label: ":fast_forward: CI optimizer"
    checkout:
      skip: true
    env:
      ORIGIN_OWNER_SLUG: "<NAMESPACE>"
      ORIGIN_REPO_NAME: "<REPOSITORY>"
    command: |
      skip=false
      if [[ "$${BUILDKITE_PULL_REQUEST:-false}" =~ ^[0-9]+$$ ]]; then
        token="$$(buildkite-agent secret get ORIGIN_CI_OPTIMIZER_TOKEN)" || token=""
        body="$$(jq -n --arg owner "$$ORIGIN_OWNER_SLUG" --arg name "$$ORIGIN_REPO_NAME" \
          --argjson pr "$$BUILDKITE_PULL_REQUEST" \
          '{owner_slug: $$owner, name: $$name, pull_number: $$pr}')" || body=""
        if [[ -n "$$token" && -n "$$body" ]]; then
          answer="$$(printf 'header = "Authorization: Bearer %s"\n' "$$token" |
            curl -sS --fail-with-body --max-time 10 --config - \
              -H 'Content-Type: application/json' -d "$$body" \
              https://api.cursor.com/v1/origin/ci-optimizer/api/v1/origin/decision)" || true
          echo "$$answer"
          skip="$$(jq -r '.skip == true' <<<"$$answer" 2>/dev/null)" || skip=false
        fi
      fi
      if [[ "$$skip" == "true" ]]; then
        exit 0
      fi
      jq -n --arg commit "$$BUILDKITE_COMMIT" --arg branch "$$BUILDKITE_BRANCH" \
        --arg message "$$BUILDKITE_MESSAGE" \
        '{steps: [{trigger: "<YOUR_PIPELINE_SLUG>", build: {commit: $$commit, branch: $$branch, message: $$message}}]}' |
        buildkite-agent pipeline upload --no-interpolation
```

The step passes the Bearer header to `curl` over stdin so the token stays off the process table, and uploads the trigger JSON with `--no-interpolation` so commit messages and branch names can't inject steps.

### Mirrored GitHub repositories

CI on a mirrored GitHub repository queries the mirrored GitHub endpoint with your organization's `CI_OPTIMIZER_TOKEN` in the JSON body:

```text
POST https://api.cursor.com/v1/origin/ci-optimizer/api/v1/ci/optimizer
```

Store your organization's token as `CI_OPTIMIZER_TOKEN` in your CI secret store, then add a decision step before your build jobs. Both examples fail open (running CI on any network error, missing secret, or non-`true` response) and keep the token out of process arguments; in Buildkite, placing the decision step in a separate out-of-repository pipeline also keeps the token isolated from pull request authors.

**GitHub actions**

Add an `optimize_ci` job that outputs `skip`, and gate downstream jobs with `needs: optimize_ci` and `if: ${{ !cancelled() && needs.optimize_ci.outputs.skip != 'true' }}`. GitHub counts skipped jobs as passing for required status checks.

```yaml
name: ci

on:
  push:
    branches: [main]
  pull_request:

jobs:
  optimize_ci:
    runs-on: ubuntu-latest
    outputs:
      skip: ${{ steps.check_skip.outputs.skip }}
    steps:
      - name: Check CI optimizer
        id: check_skip
        env:
          CI_OPTIMIZER_TOKEN: ${{ secrets.CI_OPTIMIZER_TOKEN }}
          REPO_OWNER: ${{ github.repository_owner }}
          REPO_NAME: ${{ github.event.repository.name }}
          PR_NUMBER: ${{ github.event.pull_request.number }}
          HEAD_SHA: ${{ github.event.pull_request.head.sha }}
          SERVER_URL: ${{ github.server_url }}
        run: |
          skip=false
          if [[ -n "$CI_OPTIMIZER_TOKEN" && "$PR_NUMBER" =~ ^[0-9]+$ ]]; then
            answer=$(jq -n \
              --arg owner "$REPO_OWNER" \
              --arg name "$REPO_NAME" \
              --argjson pr "$PR_NUMBER" \
              --arg sha "$HEAD_SHA" \
              --arg server_url "$SERVER_URL" \
              '{token: $ENV.CI_OPTIMIZER_TOKEN, context: {kind: "GITHUB_ACTIONS", repository: {owner: $owner, name: $name}, pr: $pr, sha: $sha, server_url: $server_url}}' |
              curl -sS --fail-with-body --max-time 10 \
                -H 'Content-Type: application/json' \
                --data-binary @- \
                https://api.cursor.com/v1/origin/ci-optimizer/api/v1/ci/optimizer) || true
            echo "$answer"
            skip=$(jq -r '.skip == true' <<<"$answer" 2>/dev/null) || skip=false
          fi
          echo "skip=$skip" >> "$GITHUB_OUTPUT"

  build:
    needs: optimize_ci
    if: ${{ !cancelled() && needs.optimize_ci.outputs.skip != 'true' }}
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Run tests
        run: npm test
```

`server_url` is optional and defaults to `github.com`. Passing `${{ github.server_url }}` also covers GitHub Enterprise Server mirrors.

Because GitHub runs `pull_request` workflows from the pull request branch (withholding secrets from forks, but exposing them to collaborators who can push branches), restrict `CI_OPTIMIZER_TOKEN` to trusted repositories in GitHub Actions secret access settings; the token grants only read-only CI optimizer decisions (`repository:ci_optimizer:read`).

**Buildkite**

Define this decision step in a separate Buildkite decision pipeline's settings (not in the repository), skip checkout, and grant `CI_OPTIMIZER_TOKEN` only to that pipeline. The endpoint accepts HTTPS, SSH, or SCP-style GitHub repository URLs in `context.repository`.

```yaml
steps:
  - label: ":fast_forward: CI optimizer"
    checkout:
      skip: true
    command: |
      skip=false
      if [[ "$${BUILDKITE_PULL_REQUEST:-false}" =~ ^[0-9]+$$ ]]; then
        token="$$(buildkite-agent secret get CI_OPTIMIZER_TOKEN)" || token=""
        if [[ -n "$$token" ]]; then
          answer="$$(CI_OPTIMIZER_TOKEN="$$token" jq -n \
            --arg repo "$$BUILDKITE_REPO" \
            --arg pr "$$BUILDKITE_PULL_REQUEST" \
            --arg commit "$$BUILDKITE_COMMIT" \
            '{token: $$ENV.CI_OPTIMIZER_TOKEN, context: {kind: "BUILDKITE", repository: $$repo, pr: $$pr, commit: $$commit}}' |
            curl -sS --fail-with-body --max-time 10 \
              -H 'Content-Type: application/json' \
              --data-binary @- \
              https://api.cursor.com/v1/origin/ci-optimizer/api/v1/ci/optimizer)" || true
          echo "$$answer"
          skip="$$(jq -r '.skip == true' <<<"$$answer" 2>/dev/null)" || skip=false
        fi
      fi
      if [[ "$$skip" == "true" ]]; then
        exit 0
      fi
      jq -n --arg commit "$$BUILDKITE_COMMIT" --arg branch "$$BUILDKITE_BRANCH" \
        --arg message "$$BUILDKITE_MESSAGE" \
        '{steps: [{trigger: "<YOUR_PIPELINE_SLUG>", build: {commit: $$commit, branch: $$branch, message: $$message}}]}' |
        buildkite-agent pipeline upload --no-interpolation
```

## Response codes

Both endpoints accept JSON bodies up to 16 KiB and return `{"skip": <boolean>, "reason": "<text>"}` on HTTP `200`, or `{"error": "<text>"}` on errors.

| Status | Meaning |
| --- | --- |
| `200` | Decision returned in `skip` and `reason`. Unknown repositories, disabled settings, and unplaced pull requests return `skip: false`. |
| `400` | Request body isn't valid JSON for the endpoint, or the run has no pull request number. |
| `401` | Token is missing, unknown, revoked, scoped to the wrong endpoint, or bound to a different codebase or GitHub organization. |
| `403` | Origin decision endpoint only: the caller's IP address isn't permitted by your team's inbound IP allowlist. |
| `429` | Origin decision endpoint only: the token exceeded 600 decisions per minute. Read the `Retry-After` header before retrying. |
| `503` | Origin decision endpoint only: temporary authorization lookup failure. |

## Troubleshooting

**CI runs on every pull request even though CI optimizer is on**

Check the `reason` field returned by the endpoint or the `Origin CI` check summary. Common causes are the repository being set to **Off**, a pull request sitting within the bottom `N` or at the top with **Always run on the top pull request** enabled, a repository that isn't a live inbound GitHub mirror or Origin-hosted repository in the token's codebase, or a stack that hasn't settled yet.

**The endpoint returns 401**

Confirm that the secret matches the latest token minted under **Tokens**, that the token wasn't rotated or revoked, and that you're calling the endpoint matching the token's scope: `ORIGIN_CI_OPTIMIZER_TOKEN` goes to `/api/v1/origin/decision` as a Bearer token, and `CI_OPTIMIZER_TOKEN` goes to `/api/v1/ci/optimizer` in the JSON body for repositories owned by that GitHub organization.

**The Origin decision endpoint returns 403**

Your team has an [inbound IP allowlist](https://docs.grok.com/build/agents-window/security/network-controls) enabled, and the CI runner's egress IP isn't on it. Add the runner's egress IP range to your team's allowlist.

**A skipped pull request needs CI after its parent merges**

On Origin-hosted repositories using Origin CI, Origin automatically re-evaluates and reruns the pull request when its stack position changes. On external CI systems, updating or restacking the branch against its new base triggers a fresh CI run, which re-queries the optimizer and runs CI once the pull request is at the bottom of the stack.

## Next steps

* [Set up CloneKit in CI](https://docs.grok.com/build/agents-window/origin/clonekit-ci)
* [Mirror a GitHub repository](https://docs.grok.com/build/agents-window/origin/mirror-github)
* [Pull requests](https://docs.grok.com/build/agents-window/origin/pull-requests)
* [Stack commands](https://docs.grok.com/build/agents-window/origin/cli/reference/stacks)
