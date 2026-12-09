---
title: "Changelog"
source: https://docs.grok.com/build/agents-window/agent-sdk/changelog
path: /build/agents-window/agent-sdk/changelog
---

#### Agent SDK

# Changelog

## 0.7.7 (2026-12-03)

### Minimum versions

* `@grok/agent-sdk` requires `@cursor/sdk` 1.5.4. Turns reuse built-in tool results on automatic resume, cap repeated server-failure retries, and keep host Grok Build credentials out of sandboxed stdio MCP servers.

### New

* `getClient()` from `@grok/agent-sdk` (`CursorClient` and `CursorClientOptions`) creates an authenticated Grok Build API client with `fetch()` and `token()`. On Grok Build hosting, `getClient()` and built-in host features use the bound Grok Build API key, or exchange the deployment OIDC token for a short-lived bearer token when no key is bound or pod tokens are enabled for the deployment. Locally, `getClient()` reads `options.apiKey`, `CURSOR_API_KEY`, `CURSOR_API_KEY_FILE` (including symlinks), `CURSOR_SERVICE_ACCOUNT_KEY`, or `agent-sdk login` credentials. See [Workload identity](https://docs.grok.com/build/agents-window/agent-sdk/guides/workload-identity).
* `@grok/agent-sdk/extensions/cursor-cloud-agents` exports `cancelCloudAgent(ctx, agentId)` to cancel a running cloud agent from tool, hook, or channel code.

### Fixes

* On Grok Build hosting, Slack `@mentions` from other bots now reach agents that configure `engagement.botMentions.allowFrom`. Allowed bots start or continue a session, while unlisted bots skip the turn and log `bot mention dropped`.
* In `slackChannel()`, automatic thread titles and `thread.setTitle()` now run only in the app's direct messages. Public and private channel threads skip the call instead of logging a `no_permission` error from Slack.
* Credentialed shallow clones in `@grok/agent-sdk/scm` pass git configuration in `GIT_CONFIG_PARAMETERS`. Hosts running Git older than 2.31 now send authentication headers instead of failing with `401`.
* The `prompt` template tag trims trailing blank lines in linear time instead of backtracking on long runs of blank lines.
* `agent-sdk serve` loads only the serve command at startup, cutting local cold startup time by 8 to 10 percent.

## 0.7.6 (2026-12-01)

### New

* The package ships an `agent-sdk-audit` skill. It reviews an existing agent without changing it and writes a ranked report with no secret values.

### Fixes

* On Grok Build hosting, `receive()` from a channel route handler now starts or continues the target channel's session, as it does locally and from a schedule. For example, a route can hand a question to a Slack thread, and later replies in that thread continue the same session.
* On Grok Build hosting, a delivery whose handed-off turn fails, is cancelled, or hits a usage limit now reports that failure instead of a success.

## 0.7.5 (2026-11-30)

### Minimum versions

* `@grok/agent-sdk` requires `@cursor/sdk` 1.5.3.

### Behavior changes

* Non-text MCP tool blocks with base64 `data` (such as audio) now pass a short summary line to the model instead of raw base64 data.

### New

* Session event streams emit `summary` events for automatic context compaction. The root package exports `SummaryEventData` and adds `summary` to `SessionEventPayload`.
* `teamsChannel()` supports Microsoft Teams Adaptive Card `Action.Execute` clicks alongside `Action.Submit`, with `verb` and `label` on `TeamsCardAction`.
* Cloud Agent skill improvements.

### Fixes

* Gracefully handle dropped agent connections during long runs.
* Scope multi-project `cursorAccount` GitLab requests on Grok Build hosting to the target project to prevent mixed-credentials errors.
* Bug fixes and improvements.

## 0.7.4 (2026-11-27)

### Minimum versions

* `@grok/agent-sdk` requires `@cursor/sdk` 1.5.2, so local runs enforce team MCP allowlists on inline MCP servers.

### Behavior changes

* A `cursorAccount` GitLab or Bitbucket channel no longer publishes a direct webhook URL when its webhook secret is set, which matches GitHub. Its events arrive through your Grok Build account connection. After you redeploy, requests to the old direct URL return 404.
* When a built-in Teams reply splits a long fenced code block across messages, each message closes the fence and the next one reopens it, so every part renders as code. Plain text splits at the same places as before.
* The MCP OAuth callback route (`/v1/mcp-oauth/callback`) now requires the agent's HTTP auth. On hosted deployments and on servers that require auth (such as `--auth-token` or channel auth), interactive turns ask you to run `agent-sdk mcp oauth <connection>` from a terminal (with `--store` on hosted deployments) instead of posting a browser Authorize link that cannot finish there. Connections with `credentials: "individual"` send no Connect link there, and the turn answers without them.

### New

* `ctx.host.teams` gives tools, hooks, schedules, and channel handlers a Teams client. Use it to send proactive messages, edit or delete messages, and add or remove reactions outside a reply. It uses your Teams channel's credentials, or the default `TEAMS_*` variables when the project has no Teams channel.
* `@grok/agent-sdk/channels/teams` exports `createTeamsConnector`, `TEAMS_REACTION_IDS` with 16 Teams reaction ids, and `splitTeamsMarkdown`, which splits Markdown to fit a Teams message without breaking code blocks.
* `TeamsConversation.aadGroupId` holds the Microsoft Entra group id of a channel conversation, so you can build a Teams link to a thread without extra configuration. It's unset outside channels.
* `agent-sdk channels teams package --outline-icon <file>` and the `outlineIcon` option of `buildTeamsAppPackage` set a custom 32x32 PNG outline icon. Without them, the package keeps the default icon.
* `agent-sdk channels teams doctor --skip-azure` skips the three Azure Bot Service checks for a bot registered in the Teams Developer Portal. It still checks your credentials, token issuance, and messaging endpoint.
* MCP URL-mode elicitation now covers local process MCP servers, hosted `cursorAccount` connections with `credentials: "individual"`, and the CLI. When a tool asks the user to sign in during an interactive turn, the user sees the destination host and a sign-in link, and the tool call resumes after sign-in. A turn without a signed-in user fails with a "needs a signed-in user" error and doesn't fall back to a service account. `agent-sdk chat` prints the link in the terminal, and `agent-sdk run --json` lists pending sign-in requests in `parkedAuths`.

### Fixes

* On Grok Build hosting, turns that launch a cloud agent work again for agents that don't set `cloud.envVars`. Since 0.7.0, each such turn failed after about 20 seconds with `Bad Request: Invalid bcId format` and created no cloud agent. A retried delivery still continues on the cloud agent that its first attempt created.
* On Grok Build hosting, when a retried turn reattaches to an existing cloud-agent run, replayed tool results keep their output and mark failed, rejected, or permission-denied calls as errors instead of arriving empty as successes.
* Teams app packages from `agent-sdk channels teams package` set `"supportsChannelFeatures": "tier1"` in `manifest.json`, so commercial Teams tenants and org catalogs accept the upload without edits. `TeamsAppManifest` now requires that field.
* Teams activity ids that start with `0:` are normalized. Reactions, edits, and deletes on those messages work, and a channel post and its replies stay in one session.
* In Teams, handlers receive message text without the comma or colon that follows a leading bot mention, so `@Bot, hello` and `@Bot: hello` both arrive as `hello`.
* On Grok Build hosting, a healthy Teams agent's session run logs no longer start with a false `idle: set TEAMS_APP_ID, TEAMS_APP_PASSWORD, and TEAMS_TENANT_ID` warning. An activity that arrives without credentials still gets HTTP 503 and a warning.
* Long conversations no longer slow down the end of each turn. The SDK lists a conversation's saved checkpoints in one call instead of 50 at a time.
* The [Deployment](https://docs.grok.com/build/agents-window/agent-sdk/deployment#how-egress-works) page now says the team egress allowlist applies to the three Microsoft Teams hosts, as the [Teams](https://docs.grok.com/build/agents-window/agent-sdk/guides/teams#deploy) guide does. A team that restricts egress must add all three.

## 0.7.3 (2026-11-24)

### Behavior changes

* Unfiltered `reminders.list()` calls and `GET /v1/dev/reminders` return only live reminders; lists filtered by `purpose` or `continuationToken` keep finished reminders.
* Runtime and CLI log tags use the `sdk` prefix (`[sdk]`, `[sdk:otel]`, `[sdk/slack]`) instead of `bdk`.

### New

* Bitbucket Cloud and Data Center support landed (breaking change: Bitbucket and GitLab clients and handles now require `transport`).
* `AGENT_SDK_OTEL_SEMCONV` adds OpenTelemetry GenAI semantic convention trace formats, with opt-in message capture via `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` (see [OpenTelemetry](https://docs.grok.com/build/agents-window/agent-sdk/guides/opentelemetry#trace-format)).
* Direct HTTP MCP servers support URL-mode elicitation in Slack and the playground, showing a private sign-in link and retrying after sign-in.
* `SlackMessage.actionToken` exposes Slack's `action_token` on inbound `app_mention` and `message` events.

### Fixes

* On Grok Build hosting, scoped-package agents (`@scope/name`) store session records, events, continuations, and logs in framework file storage so history and event views populate.
* In the playground, the run-history table includes all of its compiled styles.

## 0.7.2 (2026-11-20)

### Behavior changes

* `cursorAccount` channel configurations now accept up to 50 repositories or projects (up from 20) across GitHub, Origin, GitLab, and Bitbucket, and reject GitHub and Origin repository names longer than 140 characters.
* `channels` is now a reserved agent slug (alongside `v1`, `playground`, and `docs`) so multi-agent slugs do not collide with hosted channel routes.

### New

* The [Per-user MCP connections](https://docs.grok.com/build/agents-window/agent-sdk/guides/per-user-connections) guide explains how to run hosted `cursorAccount` MCP connectors as the signed-in user. It covers `credentials: "individual"` declarations, user sign-in, and turns without a signed-in user.

### Fixes

* `agent-sdk channels teams doctor` now accepts the public hosted Teams endpoint URL (`https://api.cursor.com/v1/agent-sdk/<applicationId>/channels/<channelId>`, and `/<slug>/channels/<channelId>` for multi-agent deployments) alongside the legacy `/engine` path.
* When a direct tool call on an individual `cursorAccount` MCP connection fails because the user has not connected that server, the runtime shows the Connect prompt in the playground and Slack instead of returning only an authentication error.
* In the playground, a tooltip opened by hover or focus now closes when the part of the screen it is on is hidden.

## 0.7.1 (2026-11-20)

### Fixes

* On Grok Build hosting, scheduled runs record trace events under the platform session id so they appear in the Trace tab. Before, scheduled runs wrote traces under a local id and the Trace tab stayed empty.
* GitHub and Origin `cursorAccount` connections ignore GitLab and Bitbucket repository entries in the shared event list instead of failing startup.
* `cursorAccount` MCP server name matching trims surrounding whitespace on server names and identifiers and rejects blank names.

## 0.7.0 (2026-11-19)

### Minimum versions

* `@grok/agent-sdk` requires `@cursor/sdk` 1.4.2, so each model call's usage arrives as a `model_call.completed` event.

### Behavior changes

* The `[cloud agent stopped]` wake message now holds only the agent id and its status, and tells the model to call `cloud__get` to read the agent's `result`. It no longer holds the agent's details.
* On Grok Build hosting, a cloud agent that a `cursor-cloud-agents` conversation launched wakes that conversation once when its run stops. This includes a run that someone else cancelled. Nothing polls the agent. If no wake comes, ask the bot to check the agent. A stop in the middle of a turn does not wake the conversation yet.
* Launches off Grok Build hosting, from a mount that sets its own `apiKey`, or with `envVars` are not watched, and return `watching: false`. A launch that Grok Build hosting cannot watch also returns `watching: false`. Before, the stop watch polled the agent every minute.
* A wake that reached no session, such as a failed session restore or a busy session, is sent again every minute, up to 10 times.
* With a `skills` callback, the skills index lists only the discovered skills available in the mounted tree, rechecked each turn. Skills whose availability check fails are left out.

### New

* `teamsChannel()` from `@grok/agent-sdk/channels/teams` connects an Azure Bot that you own to Microsoft Teams personal chats, group chats, and channel posts. It runs under `agent-sdk dev` and `agent-sdk serve`. The `agent-sdk channels teams` commands store the bot's credentials, build the Teams app package, and check the setup.
* `teamsChannel()` reacts with the eyes emoji (`1f440_eyes`) to each accepted inbound message when its turn starts. Set `reply.ack` to another Teams reaction id to change the reaction, or to `false` to turn it off for the channel. Return `quiet: true` from an `onAppMention`, `onDirectMessage`, or `onChannelPost` handler to start that message's turn without the reaction.
* `ctx.steer(message, { deliveryId })` on channel event and hook contexts (`SessionContext`) and on tool contexts (`ToolContext`) adds a message to the agent's own running turn through `Run.steer`. It never starts a turn, opens a session, or queues the message: it resolves to `steered`, `no_turn`, or `not_delivered`.
* `getCloudAgent` from `@grok/agent-sdk/extensions/cursor-cloud-agents` and the `cloud__get` tool return `result`, the final answer of the agent's latest run, once the agent has stopped and that run finished. An errored or expired run has no `result`. Use it to read a cloud agent's report or JSON from your own code. For a stopped agent, they also read the latest run from the Cloud Agents API, and fail if that read fails.
* `ReminderHostApi.fireNow(id)` fires an armed reminder as soon as the platform can, through its normal claim.
* `Extension.namespace` is the namespace an agent mounted the extension under, for a tree that names its own `<ns>__<name>` contributions.
* `ReminderHostApi.createRequest(input)` returns the request that `create` would send, validated the same way, without creating the reminder.
* `launchCloudAgent` takes an optional `agentId`. Pass the same id again to retry a launch that timed out or failed: when the first launch created the agent, you get that agent and no second agent starts. A launch with `cloud.envVars` cannot take an `agentId`.

### Fixes

* On Grok Build hosting, a retried delivery continues on the cloud agent that its first attempt created, even when that attempt stopped before it recorded the agent. Before, the retry launched a second cloud agent that did the same work. A retry of a cancelled cloud run stays cancelled. An agent that sets `cloud.envVars` can still start a second cloud agent on a retry.
* On Grok Build hosting, `host.reminders.dispatch()` runs the reminder's handler once. Before, it failed with HTTP 405, and the handler ran again at the reminder's fire time.
* The CLI writes stored credentials, MCP OAuth tokens, and `.env.local` so that only your user can read them. It narrows files that earlier versions wrote the next time it reads them.
* In Slack, images in a reply that arrives while a turn runs reach the follow-up turn. Before, only the reply's text did.
* In Slack, a file that the agent can't attach is named in the prompt with the reason, instead of dropped without a word. Files shared from another workspace now download, and a video sends its poster frame as an image.
* In Slack, channel, user, and user group mentions that arrive without a label reach the model as names. Before, an unlabeled channel mention read as `#channel`. Private channels and DMs show their id.
* On an HTTP 403, `agent-sdk deploy` prints the server's reason instead of guessing a cause.

## 0.6.0 (2026-11-03)

### Minimum versions

* `@grok/agent-sdk` requires `@cursor/sdk` 1.3.0.

### Behavior changes

* On Grok Build-managed hosting, when the team turns on its Cloud Agent Allowlist, a turn checks the `url:` and `command:` connections it opens against that list. It also checks their network hosts against the team's network allowlist for Cloud Agents. Before, it used the team's MCP Allowlist. Agents that you run with `agent-sdk serve` keep the MCP Allowlist.
* On Grok Build-managed hosting, when the team turns on its Cloud Agent Allowlist, the Grok Build backend checks each `cursorAccount` connection against that list. The turn's local MCP checks no longer refuse these connections.
* An agent with `cursorAccount` connections starts its shared workspace after those connections resolve. Other agents still start it when the server starts.

## 0.5.0 (2026-10-28)

### Breaking changes

* No change to which file tools an `fs` agent has or what they do. Their results now use Grok Build's native tool-call shape instead of Agent SDK's earlier MCP-style text, in `tool_call` events, transcripts, and direct tool calls. The same holds without `fs`. Update code that parses these results. For example, a direct `read` call returns `{ status: "success", value: { content } }` instead of numbered lines.
* With `fs`, a `tools` list gets only the file tools it names. Add `"read"`, `"ls"`, `"glob"`, `"grep"`, `"edit"`, and `"delete"` to keep them.
* `@grok/agent-sdk/executors` is removed. Remove that import. The npm package has no replacement.
* `synthesizeFileSystemTools` is removed. Pass your tree as `fs`.
* `nearestNeighborMissHint` is removed. Read suggests nearby names when a file is missing.
* `RunnerTurnRequest` carries `fs`, `reportedWorkspacePath`, and `settingSources` instead of `root` and `subagentInherit`.

### Minimum versions

* `@grok/agent-sdk` requires `@cursor/sdk` 1.2.0.

### Behavior changes

* With `fs`, `AGENTS.md` and `.cursor/rules/` in the workspace load as project rules, as they do on the host. Don't make a checkout you don't trust the workspace.
* With `fs`, omitting `tools` gives every tool the tree can back, including subagents, web search, web fetch, todos, and MCP.
* With `fs`, a `tools` list that names a tool the tree can't run, such as `readLints`, leaves it out with a warning. Before, `readLints` with `fs` failed validation.
* With `fs`, LS, Grep, and Glob search the workspace when a call names no path.
* With `fs`, each turn gets an empty `/tmp`. Large web results are written there.
* With `fs`, subagents work on the agent's tree, and their writes land in it as the agent's own do. Before, each subagent wrote to its own copy.
* `local.sandbox` works with `fs`. A tool call that needs approval, such as an external MCP call, fails closed. File access doesn't change.
* With `local.sandbox` and no `fs`, an agent with shell in `tools`, or with `tools` omitted, can read outside the session workspace with the file tools, as its shell already could. Writes and deletes outside it are still refused.
* With `local.sandbox` and no `fs`, an agent whose `tools` list file tools and no shell runs on its session workspace, mounted at `/workspace`, and its reads stay inside it. Agents Window hooks don't run for it, so a Slack follow-up waits for the turn to end. `.cursor/mcp.json` from its working directory isn't loaded, host git status doesn't reach the model, and its skills are at `/agent/skills`.
* An agent tool can be named `Read`, `Grep`, or another file tool's name.

### New

* `workspace` sets the folder inside `fs` that the agent works in. For a sandboxed agent without shell, it sets where the session workspace is mounted.

### Fixes

* An agent that exports OpenTelemetry traces no longer logs a duplicate propagator registration error on its first HTTP request.

## 0.4.0 (2026-10-27)

### Breaking changes

* The `FileSystem` type, its helpers, and its errors match the file tools, and the package root exports `readOnlyFs`.

### Fixes

* A reply in a Slack thread that a schedule started continues that session.
* A hosted Slack agent with `botMentions.allowFrom` starts a session when an allowed bot mentions it.

## 0.3.0 (2026-10-25)

* GA Release
* `persistent` option is removed from `defineAgent`

## 0.2.29 (2026-10-23)

* Bug Fixes
