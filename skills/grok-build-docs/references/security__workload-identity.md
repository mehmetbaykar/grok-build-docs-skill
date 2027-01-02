---
title: "Workload identity"
source: https://docs.grok.com/build/agents-window/security/workload-identity
path: /build/agents-window/security/workload-identity
---

#### Security

# Workload identity

Workload identity lets a machine prove who it is with a short-lived, signed OIDC token in place of a stored secret. The verifier checks the token's signature, issuer, subject, and audience, then grants access for a limited time. Your workload doesn't store a long-lived Grok Build key, but your identity provider still uses its own signing key.

Grok Build supports workload identity in two directions:

| Direction | Who presents the token | Who verifies it | Use it to |
| :--- | :--- | :--- | :--- |
| **Grok Build to your systems** | A Cloud Agent | Your cloud or service | Give agents access to AWS, GCP, Azure, Vault, or an internal API without storing cloud keys in Secrets. |
| **Your systems to Grok Build** | Your workload | Grok Build | Run a self-hosted pool controller without a service account API key. |

## Cloud Agents to your systems

A Cloud Agent can mint an OIDC token from the machine it runs on. Grok Build signs the token with claims about the agent's owner, team, and run. Your cloud verifies it against Grok Build's OIDC discovery document and exchanges it for a temporary role or credential.

This is the same model as OIDC federation in CI systems. If your policy is meant for a running Cloud Agent, require the `cloud_agent_id` claim. To limit repositories, match the full `repo_urls` set rather than `repo_url` alone. See [OIDC tokens](https://docs.grok.com/build/agents-window/cloud-agent/identity) for every claim, when it's present, verification steps, and setup for each cloud.

## Your systems to Grok Build

With [Pools](https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/pool), a pool of self-hosted machines runs a controller that claims work and starts workers. By default, the controller authenticates with a [service account](https://docs.grok.com/build/agents-window/account/enterprise/service-accounts) API key. With a trusted identity, it authenticates with an OIDC token from your own platform, such as a Kubernetes service account token or a cloud workload identity.

A trusted identity belongs to the team that adds it. It lets a pool controller pick up waiting runs and start machines for them, acting as one of that team's agent service accounts. It can't create or delete pools. Choose what it can work on, and pick the narrowest option that fits:

* **One pool, specific repositories.** Runs waiting in one named pool, for the repositories you list. Use it for a repo-backed pool.
* **One pool, any repository.** Runs waiting in one named pool, for any repository. Use it for an [any-repo pool](https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/pool#any-repo-pools).
* **All pools, any repository.** Runs waiting in any pool on the team, whatever its kind, including the `default` pool, pools added later and [restricted pools](https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/pool#pool-access). Use it when one controller serves every pool.

On Kubernetes, create a service account only for the controller. Pods that don't name one share the namespace's `default` service account, so trusting it could let other Pods act as your controller. An **All pools, any repository** identity refuses it.

The agent service account must belong to that team and be active. The token the controller gets works only for controller requests on the pools the identity covers, not for Grok Build's other APIs.

A trusted identity is not a [trusted issuer](https://docs.grok.com/build/agents-window/security/trusted-issuers). A trusted identity lets one pool controller sign in to Grok Build as a service account. A trusted issuer lets a backend you run mint short-lived tokens for your own team and its members, for example to sign them in to the CLI.

### Trust an identity

Admins with permission to manage team Cloud Agent settings add trusted identities from a signed-in browser session in the self-hosted pool settings of the [Grok Dashboard](https://grok.com/dashboard/cloud-agents/machines/pools).

Before you start, you need a Grok Build [Enterprise plan](https://docs.grok.com/build/agents-window/enterprise), an agent [service account](https://docs.grok.com/build/agents-window/account/enterprise/service-accounts), and agent CLI `2026.12.23` or later on the controller's machine. Check with `cursor-agent --version`. For the two any-repository options, [create each pool](https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints#register-a-pool) before you start runs on it: use `"scope": "team"` and leave out the repository fields. Runs on a pool that doesn't exist can fail. An any-repo pool can't take a **One pool, specific repositories** identity.

1. **Add the identity**

   Under **Trusted identities**, select **Add identity**.

2. **Choose what it can work on**

   Under **What it can work on**, pick one of the three options. For a one-pool option, choose the pool. The `default` pool can't be used. Then choose the **Service account** the controller acts as.

3. **Name the issuer and subject**

   Enter the **Issuer**, the URL of the system that signs your tokens, and the **Subject**, the name inside the token, such as the service account it belongs to. Grok Build matches both exactly, with no wildcards. Copy the issuer exactly, including a final `/`: AKS issuer URLs end in one. On Kubernetes, `kubectl get --raw /.well-known/openid-configuration` shows the issuer, and the subject is `system:serviceaccount:NAMESPACE:SERVICE_ACCOUNT_NAME`.

   The issuer must be an `https` URL on a public DNS name, with a lowercase host and no port, credentials, query, or fragment. Grok Build reads the issuer's signing keys through its OpenID discovery document at `/.well-known/openid-configuration`. That document must name the same issuer, and its `jwks_uri` must be an `https` URL on the issuer's host. Grok Build must be able to reach both URLs from the internet, without redirects.

   Saving checks only the issuer's form. Grok Build reads the discovery document when the controller signs in, so a mistyped issuer saves without an error and sign-in is refused. An **All pools, any repository** identity can't be edited, so to fix its issuer, delete the identity and add it again.

   On a self-managed Kubernetes cluster, set a public issuer URL. The default, `https://kubernetes.default.svc.cluster.local`, is refused.

4. **List the repositories and save**

   For **One pool, specific repositories**, enter the **Repositories** the identity covers, one URL per line. It covers none until you list them. Select **Add identity** to save.

To change a trusted identity, edit it. Saving a change to a trusted identity, or deleting it, disconnects every machine running under it within about a minute. Agents running on those machines fail a few minutes later and need a follow-up to continue, so make changes when no runs are in progress. An **All pools, any repository** identity can't be edited, and no other identity can become one: delete the identity and add a new one. If an identity shows **Pool takes any repository**, change it to **One pool, any repository**.

[Audit logs](https://docs.grok.com/build/agents-window/enterprise/compliance-and-monitoring#audit-logs) record each trusted identity you add, edit, or delete as a `self_hosted_pool_trust` event.

### Token requirements

The identity token your workload presents must meet these rules:

| Property | Requirement |
| :--- | :--- |
| Format | A JWT signed with `RS256` by the issuer named in the trusted identity. |
| `iss` and `sub` | Exactly match the issuer and subject of a trusted identity that covers the pool. |
| `aud` | `https://cursor.com/private-workers`, as the only audience. |
| Lifetime | `exp` minus `iat` is 1 hour at most. Both claims are required. |
| Reuse | Each token is exchanged once. Mint a new one for each exchange. |

### Operational notes

* Use a dedicated issuer or subject for each controller. Anyone who controls the issuer's signing key can mint a token for any subject.
* A pool-controller token expires at the earlier of the identity token's `exp` and 1 hour.
* Each worker gets a [session token](https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/pool#session-tokens) that lasts for its claim, even after the controller's token expires.
* Archiving or suspending the service account revokes access.

### Run the controller

Point the controller at a file that holds the identity token. It exchanges the token for a pool-controller token, renews before expiry, and reads the file again each time.

> [!WARNING]
>
> Run the controller in its own Pod or on its own machine, never on one that runs agents. An agent that can read the identity token file can sign in as the controller. On Kubernetes, give the controller a service account that no worker Pod uses, and mount the token only in the controller's Pod.

```bash
cursor-agent worker controller \
  --spawn ./spawn.sh \
  --identity-token-file /var/run/secrets/tokens/cursor \
  --team-id YOUR_TEAM_ID \
  --pool my-pool
```

With an **All pools, any repository** identity, pass `--all-pools` in place of `--pool`:

```bash
cursor-agent worker controller \
  --spawn ./spawn.sh \
  --identity-token-file /var/run/secrets/tokens/cursor \
  --team-id YOUR_TEAM_ID \
  --all-pools
```

`--team-id` is the **Team ID** row under **Team profile** in [Team settings](https://grok.com/dashboard/workspace-settings), not **Grok team ID**. Pass the flags that match the identity:

* **One pool, specific repositories.** `--pool` and `--repository`. A controller takes one repository, so run one controller for each.
* **One pool, any repository.** `--pool`.
* **All pools, any repository.** `--all-pools`. A sign-in with `--pool` names a pool, so it doesn't match this identity and fails with `401`.

A trusted identity can't be combined with `--api-key` or `--warm-idle`.

The spawn hook gets `CURSOR_AUTH_TOKEN` for each claim and no `CURSOR_API_KEY`. Start each worker the way the [spawn hook example](https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/pool#worker-controller) does: in its own container, with only that token.

Your platform must write a new token to the file before each renewal. On Kubernetes, a projected service account token does this for you:

```yaml
spec:
  serviceAccountName: cursor-controller
  containers:
    - name: controller
      image: YOUR_CONTROLLER_IMAGE
      volumeMounts:
        - name: cursor-token
          mountPath: /var/run/secrets/tokens
          readOnly: true
  volumes:
    - name: cursor-token
      projected:
        sources:
          - serviceAccountToken:
              audience: https://cursor.com/private-workers
              expirationSeconds: 3600
              path: cursor
```

With this Pod, the subject is `system:serviceaccount:NAMESPACE:cursor-controller`.

Each token signs in once. If the controller's container restarts in the same Pod, sign-in fails with `401` until Kubernetes writes a new token. Delete the Pod to get one at once.

If the file still holds the token the controller signed in with, the controller stops serving the pool when its pool-controller token expires, at most 1 hour after sign-in. The process can keep running, and a restart on the same file is refused. A token you copy to the file by hand or create with one run of `kubectl create token` is never replaced, and neither is a token mounted with `subPath`, so use a projected volume as in the example.

### Exchange a token yourself

A custom controller can call the exchange endpoint directly:

```bash
curl -X POST https://api.cursor.com/v0/private-workers/federated-token \
  -H "Content-Type: application/json" \
  -d '{
    "identityToken": "YOUR_OIDC_TOKEN",
    "teamId": 12345,
    "poolName": "my-pool"
  }'
```

```json
{
  "token": "POOL_CONTROLLER_TOKEN",
  "expiresAt": "2026-06-01T12:00:00.000Z"
}
```

The returned token works only for the pools the identity covers. For an **All pools, any repository** identity, leave out `poolName`. The token expires at the time in `expiresAt`. The endpoint is rate limited. A `429` response carries a `Retry-After` header.

A refused identity token returns `401` with the same message for every cause, so check the token against the requirements above.

### Revoke an identity

To revoke, delete the identity under **Trusted identities**. Its controllers can't sign in again, machines and agents stop as they do after [a change](#trust-an-identity), and nothing runs on its pools until another identity or key serves them.

### Require trusted identities

To stop pool workers and controllers from signing in with a stored key, turn on **Require trusted identities** under **Pool credentials**.

Once it's on, Grok Build refuses pool workers and controllers that sign in with a service account API key, or with a token made from one. Scripts that call the `/v0/private-workers` endpoints with a service account key are refused too, including the calls that create and delete pools. Create and delete pools with a team admin's user API key instead. Every API key is refused on the Admin API's [pool access routes](https://docs.grok.com/build/agents-window/account/teams/admin-api#self-hosted-pool-access); manage pool access in the dashboard instead. My Machines workers aren't affected unless they sign in with a token made from a team service account key.

Move every controller to a trusted identity first. Controllers that use `--warm-idle` can't use a trusted identity, so they stop working once it's on.

## Choose the right credential

| You need | Use |
| :--- | :--- |
| A script or service to call Grok Build's APIs | An [API key](https://docs.grok.com/build/agents-window/security/api-keys) with only the permissions it needs |
| Shared automation that isn't tied to a person | A [service account](https://docs.grok.com/build/agents-window/account/enterprise/service-accounts) |
| Your application to act for users who approve it, including users outside your team | An [OAuth application](https://docs.grok.com/build/agents-window/security/oauth-applications) |
| Your own backend to mint short-lived tokens for your team and its members, such as CLI sign-in on machines you run | A [trusted issuer](https://docs.grok.com/build/agents-window/security/trusted-issuers) |
| Agents to reach your cloud | [OIDC tokens](https://docs.grok.com/build/agents-window/cloud-agent/identity) |
| A pool controller with no stored key | A [trusted identity](#trust-an-identity) |

## Related

* [OIDC tokens](https://docs.grok.com/build/agents-window/cloud-agent/identity)
* [Pools](https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/pool)
* [Trusted issuers](https://docs.grok.com/build/agents-window/security/trusted-issuers)
* [Security overview](https://docs.grok.com/build/agents-window/security)
