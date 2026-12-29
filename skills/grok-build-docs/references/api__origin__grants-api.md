---
title: "Origin Grants API"
source: https://docs.grok.com/build/agents-window/api/origin/grants-api
path: /build/agents-window/api/origin/grants-api
---

#### API

# Origin Grants API

> [!WARNING]
>
> Origin is in Early Beta and subject to change.

A grant binds one principal to one repository or namespace with one permission or one custom access policy. The grants API lists the grants held directly on a resource, upserts the grant a principal holds, and deletes it, so access changes can be scripted and reviewed as code. Writes reuse the access checks behind the Codebase permissions UI and record the same `repository.access_changed` and `namespace.access_changed` audit events.

The six endpoints live in the [Grants](https://docs.grok.com/build/agents-window/api/origin#grants) group of the Origin API reference: [List Repository Grants](https://docs.grok.com/build/agents-window/api/origin#list-repository-grants), [Upsert Repository Grant](https://docs.grok.com/build/agents-window/api/origin#upsert-repository-grant), [Delete Repository Grant](https://docs.grok.com/build/agents-window/api/origin#delete-repository-grant), [List Namespace Grants](https://docs.grok.com/build/agents-window/api/origin#list-namespace-grants), [Upsert Namespace Grant](https://docs.grok.com/build/agents-window/api/origin#upsert-namespace-grant), and [Delete Namespace Grant](https://docs.grok.com/build/agents-window/api/origin#delete-namespace-grant). They share the [Origin API](https://docs.grok.com/build/agents-window/api/origin) base URL, [authentication](https://docs.grok.com/build/agents-window/api/origin#authentication), [pagination](https://docs.grok.com/build/agents-window/api/origin#pagination), and [error model](https://docs.grok.com/build/agents-window/api/origin#errors). This page covers the concepts behind them.

## Principals

Each grant names exactly one principal.

| Principal | Field | Identifies |
| --- | --- | --- |
| `user` | `user.id` | A Grok Build user, by the encoded `user_…` id the organization API uses. |
| `group` | `group.id` | A Grok Build group, by its public `grp_…` id: either a group the owner's team owns, or a group in that team's organization, returned as `publicId` by the [Organization API](https://docs.grok.com/build/agents-window/account/organizations/organization-admin-api#organization-groups) group routes. The `g_…` `id` those routes take is a different identifier. |
| `teamGroup` | `teamGroup.kind` | One of the owning team's built-in groups: `members` (every team member) or `admins` (team admins). Admins of the team's organization belong to both, whether or not they're on the team. |

A team-group grant is the floor every member of that built-in group holds on the resource. On a namespace it is the team's namespace floor. On a repository it is the team's per-repository override, and deleting it returns the repository to the namespace floor.

A user must be an active member of the owner's team or of that team's organization. A group must be one the owner's team owns, or an active group in that team's organization; a team's own groups are grantable even when the team is not linked to an organization. The write endpoints answer a user or group that does not exist exactly like one outside the organization, so a response never confirms that a principal exists. List responses omit principals that no longer resolve to an active user, group, or the owning team.

## Permissions

Repository grants and namespace grants use different permission ladders. Both map to the presets the Codebase permissions UI offers.

| Resource | `permission` values |
| --- | --- |
| Repository | `read`, `write`, `admin` |
| Namespace | `PERMISSION_READ`, `PERMISSION_CONTRIBUTOR`, `PERMISSION_WRITE`, `PERMISSION_ADMIN` |

`PERMISSION_READ`, `PERMISSION_CONTRIBUTOR`, and `PERMISSION_WRITE` grant that level on the namespace's internal repositories. `PERMISSION_ADMIN` administers the namespace itself.

## Custom access policies

A custom access policy is a named set of scopes an owner defines, for access the presets don't cover. Its `appliesTo` kind, set at creation, says where it's granted: a `repository` policy on individual repositories, and a `namespace` policy on the owner. An owner holds at most 20 active policies of each kind, and personal owners hold none. The [Custom access policies](https://docs.grok.com/build/agents-window/api/origin#custom-access-policies) endpoints create, read, update, and delete them.

To grant a policy, pass its `accessPolicyId` to an upsert in place of a preset `permission`. Leave `permission` out, or send `custom` (repository) or `PERMISSION_CUSTOM` (namespace). Any principal can hold a `repository` policy, owning-team groups included. Only users and groups can hold a `namespace` policy.

A grant that holds a policy reports `custom` or `PERMISSION_CUSTOM` as its `permission`, and names the policy in `accessPolicy`, with its `id` and current `name`. Changing a policy's scopes changes what every grant that holds it allows. Deleting a policy that grants still hold takes a disposition for them: remove them, or rebind them to another policy of the same kind or to a preset.

## Grant targets

Every namespace grant reports a `grantTarget`, the repositories it covers:

| `grantTarget` | Covers |
| --- | --- |
| `namespace` | Every repository under the owner, Private repositories included. |
| `all_internal_repos` | Internal repositories only. |

A preset has a fixed target, so an upsert with a preset leaves `grantTarget` out or passes that target. A custom access policy lists the targets it allows in `allowedGrantTargets`; an upsert with a policy defaults to `all_internal_repos` when the policy allows it and to `namespace` when the policy requires it.

## Scopes

Four scopes cover the grants API, all of them listed in [Scopes](https://docs.grok.com/build/agents-window/api/origin#scopes): `repository:settings:read` and `repository:settings:write` for repository grants, `namespace:settings:read` and `namespace:settings:write` for namespace grants and custom access policies.

App installations can hold all four, so a robot calls the grants API with an installation access token. Grok Build user credentials work too, and creating, updating, and deleting a custom access policy takes one. Requesting a `:write` scope also grants the matching `:read` scope. List endpoints cost 1 point and writes cost 5 against the budget in [Rate limits](https://docs.grok.com/build/agents-window/api/origin#rate-limits).

## Upserts and deletes

Upsert is a `POST` that creates or replaces the grant a principal holds on the resource. Each principal holds one grant per resource, so repeating a request leaves the same grant in place and a different `permission` or `accessPolicyId` replaces the earlier one. Delete names the principal in the request body and returns `204 No Content`.

A namespace always keeps at least one admin. An upsert or delete that would leave the owner without one returns `FailedPrecondition` (HTTP 400).
