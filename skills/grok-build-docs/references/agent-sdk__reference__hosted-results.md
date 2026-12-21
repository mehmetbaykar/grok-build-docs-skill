---
title: "Hosted route results"
source: https://docs.grok.com/build/agents-window/agent-sdk/reference/hosted-results
path: /build/agents-window/agent-sdk/reference/hosted-results
---

#### Agent SDK

# Hosted route results

On Grok Build hosting, a custom channel route answers `202 Accepted` before the
agent runs. When the request carries the alias token, that response names the
session the request runs in, and one route returns the session's events to the
same token. Your server can send work, then read the reply, the status, and the
token usage with no other credential.

The examples use the alias URL that `agent-sdk deploy` prints as
`$AGENT_ALIAS_URL`, and the alias token as `$AGENT_ALIAS_TOKEN`.

## Accepted response

```bash
curl -sS -i -X POST "$AGENT_ALIAS_URL/channels/tickets/ticket" \
  -H "X-Agent-Alias-Token: $AGENT_ALIAS_TOKEN" \
  -H 'content-type: application/json' \
  -d '{"ticketId":"ENG-142","message":"CSV export returns 500"}'
# HTTP/2 202
# location: /v1/agent-sdk/<applicationId>/sessions/ses_…/events
#
# {"sessionId":"ses_…","followUrl":"/v1/agent-sdk/<applicationId>/sessions/ses_…/events",…}
```

| Field | Contract |
| - | - |
| `sessionId` | The session the request runs in |
| `followUrl` | Path of that session's [events route](#read-session-events), on the alias URL's host |
| `Location` header | The same path as `followUrl` |

The session exists as soon as the `202` returns, so a read works before the
agent starts. The `202` only says that hosting accepted the request. When the
handler returns without calling `send`, no turn runs and the session's status
becomes `failed`.

## Read session events

`GET /v1/agent-sdk/:applicationId/sessions/:sessionId/events` returns the
session's events after a cursor. Send the alias token in `X-Agent-Alias-Token`.

```bash
curl -sS "$AGENT_ALIAS_URL/sessions/$SESSION_ID/events?afterEventIndex=-1&waitMs=10000" \
  -H "X-Agent-Alias-Token: $AGENT_ALIAS_TOKEN"
# {"sessionId":"ses_…","status":"running","events":[{"index":0,…},{"index":1,…}],…}
```

| Query parameter | Contract |
| - | - |
| `afterEventIndex` | Return events with a greater `index`. Defaults to `-1`, which reads from the first event |
| `waitMs` | From `0` to `25000`. Hold the request until an event arrives after the cursor or this many milliseconds pass. Without it, the read answers at once |

| Response field | Contract |
| - | - |
| `sessionId` | The session that was read |
| `status` | The [session status](#session-status) |
| `events` | Up to 500 events in `index` order, each in the [stream event](https://docs.grok.com/build/agents-window/agent-sdk/reference/sessions#stream-events) envelope. Read again from the last `index` for the rest |
| `next` | Present only on a [session that gave up its key](#follow-a-session-that-gave-up-its-key) |

## Wait for a turn to finish

A turn ends with `turn.completed` or `turn.failed`. The session's `status`
stays `running` between turns, so watch the events to learn when a turn is
done. This loop reads from the last event it saw until the turn ends, then
returns the reply and the turn's token usage.

```typescript
type SessionEvent = {
  index: number;
  type: string;
  data: {
    result?: string;
    message?: string;
    usage?: {
      inputTokens: number;
      outputTokens: number;
      cacheReadTokens: number;
      cacheWriteTokens: number;
    };
  };
};

type SessionRead = { status: string; events: SessionEvent[] };

const origin = new URL(process.env.AGENT_ALIAS_URL ?? "").origin;
const headers = { "X-Agent-Alias-Token": process.env.AGENT_ALIAS_TOKEN ?? "" };

function sleep(ms: number): Promise<void> {
  return new Promise(resolve => setTimeout(resolve, ms));
}

export async function waitForTurn(followUrl: string) {
  let after = -1;
  for (;;) {
    const response = await fetch(
      `${origin}${followUrl}?afterEventIndex=${after}&waitMs=20000`,
      { headers }
    );
    if (response.status === 429) {
      await sleep(Number(response.headers.get("retry-after") ?? "1") * 1000);
      continue;
    }
    if (!response.ok) {
      throw new Error(`Session read failed with ${response.status}`);
    }
    const read = (await response.json()) as SessionRead;
    for (const event of read.events) {
      after = event.index;
      if (event.type === "turn.completed") {
        return { reply: event.data.result, usage: event.data.usage };
      }
      if (event.type === "turn.failed") {
        throw new Error(event.data.message);
      }
    }
    if (read.status === "failed") {
      throw new Error("The session failed before it finished a turn");
    }
    if (read.events.length === 0) {
      await sleep(1000);
    }
  }
}
```

Pass it the `followUrl` from the `202`. For each model call's usage as the turn
runs, read the `model_call.completed` events.

## Session status

| Status | Meaning |
| - | - |
| `allocated` | Hosting accepted the request and the deployment hasn't started on it |
| `starting` | The session's compute is starting |
| `running` | The session is live. It can be in a turn or waiting for the next request |
| `ended` | The session stopped running. Its events stay readable |
| `failed` | The session failed, or its first request never started a turn |

## Share one session between requests

Requests with the same
[`X-BDK-Session-Key`](https://docs.grok.com/build/agents-window/agent-sdk/reference/channels#hosted-session-keys) run in one session,
so each `202` returns the same `sessionId` and `followUrl`.

```bash
for message in "CSV export returns 500" "PDF export fails too"; do
  curl -sS -X POST "$AGENT_ALIAS_URL/channels/tickets/ticket" \
    -H "X-Agent-Alias-Token: $AGENT_ALIAS_TOKEN" \
    -H "X-BDK-Session-Key: ticket:ENG-142" \
    -H 'content-type: application/json' \
    -d "{\"ticketId\":\"ENG-142\",\"message\":\"$message\"}" | jq -r .sessionId
done
# ses_8369be7d56f04e3a75ac1bf1
# ses_8369be7d56f04e3a75ac1bf1
```

A read of that session returns every sender's turns in the order they ran, and
each turn's events share a `turnId`. Anyone who holds the alias token and the
session ID can read all of them, so use one key only for requests whose results
may be read together. A request with no key gets a session of its own.

To tell which request a turn answers, pass a `deliveryId` to `send` in the
handler. The turn's `message.received` event lists it. See
[Track which follow-up reached the agent](https://docs.grok.com/build/agents-window/agent-sdk/reference/sessions#track-which-follow-up-reached-the-agent).

## Follow a session that gave up its key

An agent's code can end the conversation behind a session key, and the key's
next request then starts a new session. A request that hosting accepted while
the old session was still busy got the old session's ID in its `202`, but its
turn runs in the new session. Reads of the old session then carry `next`, which
names the new one.

```bash
curl -sS "$AGENT_ALIAS_URL/sessions/$SESSION_ID/events?afterEventIndex=5" \
  -H "X-Agent-Alias-Token: $AGENT_ALIAS_TOKEN" | jq .next
# {
#   "sessionId": "ses_…",
#   "followUrl": "/v1/agent-sdk/<applicationId>/sessions/ses_…/events"
# }
```

When a read has `next` and your request's turn isn't among the session's
events, read `next.followUrl` from `afterEventIndex=-1`. A request sent after
the key was given up gets the new session in its `202`.

## Status codes

| Code | Route | Meaning |
| - | - | - |
| `202` | Send | Hosting accepted the request |
| `400` | Read | `afterEventIndex` or `waitMs` is out of range |
| `401` | Send | The alias token is wrong, or the route's own auth check failed |
| `404` | Read | The alias token is missing or wrong, no session with this ID belongs to this deployment, or another kind of channel started it |
| `429` | Both | Too many requests. Wait the number of seconds in `Retry-After` |
| `503` | Send | Hosting couldn't accept the request. Send it again |

## Limits

| Limit | What happens |
| - | - |
| The request doesn't carry the alias token | The `202` has no `sessionId` or `followUrl`. That includes routes admitted by `sharedSecretAuth()`, `hmacSignatureAuth()`, or `publicEndpoint()` |
| The deployment still runs with the removed [`persistent`](https://docs.grok.com/build/agents-window/agent-sdk/reference/agent-config) setting | The `202` has no `sessionId` or `followUrl`. Delete the setting and deploy again |
| The session came from a prebuilt channel, the HTTP API, or a schedule | The read answers `404`. It covers sessions that custom channel routes started |

## Related

* [Channels](https://docs.grok.com/build/agents-window/agent-sdk/reference/channels)
* [Sessions](https://docs.grok.com/build/agents-window/agent-sdk/reference/sessions)
* [Deployment](https://docs.grok.com/build/agents-window/agent-sdk/deployment)
