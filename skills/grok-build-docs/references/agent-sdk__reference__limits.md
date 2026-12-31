---
title: "Limits"
source: https://docs.grok.com/build/agents-window/agent-sdk/reference/limits
path: /build/agents-window/agent-sdk/reference/limits
---

#### Agent SDK

# Limits

## Deployments

Grok Build caps deployments for every team. These are the default values.

| Limit | Default | What counts |
| - | - | - |
| `owner.deployments` | 20 | Each installed slug, including a stopped slug. An uninstalled slug counts when a build from the last 2 hours is still in progress or has finished successfully. |
| `owner.deploysPerDay` | 100 | Each accepted deploy in a rolling 24-hour window, including a redeploy. |

The error looks like this:

```json
{
  "error": "Your team has 20 of 20 deployments. Delete one with `agent-sdk deployment delete <slug>`, or contact support to raise the limit. Redeploying an existing slug doesn't count.",
  "code": "limit_exceeded",
  "limit": "owner.deployments",
  "max": 20,
  "current": 20,
  "docsUrl": "https://cursor.com/docs/agent-sdk/reference/limits"
}
```

To free a slot, run `agent-sdk deployment delete <slug>`, or wait until the
oldest counted deploy is 24 hours old. A deploy can also answer `503` with a
`Retry-After` header, and you can retry it after that many seconds.

## Concurrent sessions

One deployment starts at most 8 sessions at a time by default. Contact support
to raise the limit for a deployment.
[`concurrency.maxRunningTurns`](https://docs.grok.com/build/agents-window/agent-sdk/reference/agent-config#concurrency) leaves this
limit unchanged.

The limit covers work that needs new compute, such as the first request of a
session or any fire of a schedule. That work holds a slot until its delivery
finishes. A later request or event for a session that still has its
compute skips the limit.

When every slot is taken, work that needs new compute waits in one queue in
the order it arrived. Custom route requests,
[schedules](https://docs.grok.com/build/agents-window/agent-sdk/reference/schedules#schedules-on-grok-build-hosting),
`agent-sdk session create`, and events from
[prebuilt channels](https://docs.grok.com/build/agents-window/agent-sdk/reference/channels#prebuilt-channels) share that queue, so a
burst of requests can delay a schedule.

Work waits in the queue for up to 30 minutes. If no slot frees in that time,
hosting drops it with the reason `queue_timeout` before your agent's handlers
run. Send a dropped request again later, because hosting doesn't retry it.

| Dropped work | Where it shows up |
| - | - |
| A schedule, a custom route request, or `agent-sdk session create` | As a failed session in `agent-sdk session list --prod` and `agent-sdk session get <sessionId> --prod`. Open the agent's playground from [Deployed Agents](https://grok.com/dashboard/cloud-agents/deployed-agents) to see it as **Timed out in queue** under **Runs** |
| A custom route request whose `202` has a `followUrl` | In the same places, and as `failure.code` on the session's [events route](https://docs.grok.com/build/agents-window/agent-sdk/reference/hosted-results#failure-reasons) |
| An event from a prebuilt channel for a session that is already listed but has no compute yet | As a failed session in `agent-sdk session list --prod`, `agent-sdk session get <sessionId> --prod`, and the playground's **Runs**. A session that had already failed keeps its earlier failure |
| Any other event from a prebuilt channel, such as one that would start a new session | Nowhere |

Hosting sends no callback for dropped work. To react from your own server, poll
the request's `followUrl`.

The reason describes the session. When requests
[share one session](https://docs.grok.com/build/agents-window/agent-sdk/reference/hosted-results#share-one-session-between-requests)
through `X-BDK-Session-Key`, `queue_timeout` can come from an earlier request
while yours still waits, and a later request that runs clears it. A session
that had already failed keeps its earlier failure. Before you resend a request
with a session key, make sure running it twice is safe.

The queue holds up to 500 waiting items. Hosting drops work past that at once,
without a `queue_timeout` reason. A request whose `202` has a `followUrl` then
shows as a `failed` session with no `failure`, and so can a session start.
A schedule or any other custom route request dropped this way adds no session
to the list.
