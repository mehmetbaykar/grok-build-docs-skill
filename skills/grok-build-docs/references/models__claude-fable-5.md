---
title: "Claude Fable 5"
source: https://docs.grok.com/build/agents-window/models/claude-fable-5
path: /build/agents-window/models/claude-fable-5
---

#### Models

# Claude Fable 5

* Model ID: claude-fable-5

* Context window: 300k

* Max context: 1M

* Provider: Anthropic

* Capabilities: agent, thinking, images

* Speed: medium

* Cost: high

* Intelligence: frontier

> [!NOTE]
>
> Grok Build recommends using [Claude Fable 5.2](https://docs.grok.com/build/agents-window/models/claude-fable-5-2). It is Anthropic's latest Mythos-class model, with lower rates than Fable 5. Fable 5 remains available.

Claude Fable 5 is Anthropic's most capable generally available model for autonomous knowledge work and coding. It is a Mythos-class model with strong safeguards, built to handle long-running, complex, and asynchronous tasks where earlier models needed more frequent check-ins.

Fable 5 sits at the top of [CursorBench](https://cursor.com/cursorbench), Grok Build's benchmark for real-world coding work, alongside Opus 5. It costs about twice as much as Claude Opus 5, so it's a strong fit for your team's most complex agentic work when you can opt in to Anthropic data retention.

## Enabling Fable 5

Fable 5 has new privacy considerations because of how Anthropic handles data retention for these models. If Privacy Mode is enabled for your account, team, or organization, you will need to approve Fable 5's Data Retention Policy in the Grok Dashboard before you can use the model. You can view the policy in the [Grok Dashboard](https://grok.com/dashboard/?settings=privacy\&openModelConsent=claude-fable-5).

For Teams accounts, approving the model policy applies to the entire Team.

For Enterprise accounts, model availability is approved at the Organization level but continues to be controlled at the team and group level in the [Model Access controls](https://docs.grok.com/build/agents-window/enterprise/model-and-integration-management#model-access-control).

To enable Fable 5, approve it in [My settings](https://grok.com/dashboard/?settings=privacy\&openModelConsent=claude-fable-5) for your account, [Workspace settings](https://grok.com/dashboard/workspace-settings?openModelConsent=claude-fable-5) for a team, or [Organization settings](https://grok.com/dashboard/organization/settings?openModelConsent=claude-fable-5) for an organization.

## Strengths

* Highest capability in Grok Build. Fable 5 tops CursorBench and handles the most complex, multi-step problems.
* Built for long-running, asynchronous work. It holds intent across long sessions and drives tasks to completion with fewer check-ins.
* Deep reasoning. A thinking variant is available for problems that reward extra deliberation.

## Data retention

Anthropic's policy for Fable models is described in detail [here](https://privacy.claude.com/en/articles/15425996-data-retention-practices-for-covered-models) and as follows:

* Retained customer data is being deleted after 30 days, automatically and permanently, unless subject to a safety investigation or legal hold
* Retained customer data is not readable by any person by default
* Retained enterprise data is not being used to train Claude
* Retained customer data is not being shared with other customers

Enabling and using Fable 5 does not change your Privacy Mode settings or Grok Build's own retention of your data.

Because of how Fable 5 handles data, it is off by default in every Team that has Grok Build [Privacy Mode](https://docs.grok.com/build/agents-window/enterprise/privacy-and-data-governance) enabled and for every Enterprise customer, regardless of Privacy Mode settings.

Fable 5 is on by default for every individual customer or Team account for which Privacy Mode is disabled.

For customers on the Enterprise plan or with Privacy Mode enabled, it requires explicit opt-in and the model won't be available until an admin explicitly enables it. Here's what to know before enabling it:

* **Data retention.** When Fable 5 is used, regardless of your Grok Build [Privacy Mode](https://docs.grok.com/build/agents-window/enterprise/privacy-and-data-governance) settings, Anthropic stores agent input and output data to support automated and human harm-prevention processes. This data is not used to train or improve Anthropic's models or products.
* **Opt-in is team-wide.** Enabling Fable 5 requires opting in to Anthropic's data retention terms, and this applies to your entire team. Enterprise admins can restrict which user groups are able to use the model with [model access control](https://docs.grok.com/build/agents-window/enterprise/model-and-integration-management#model-access-control).

## Automatic fallback to Opus

Fable 5 runs with tight security guardrails. When a request trips one of those guardrails, Grok Build routes it to Claude Opus automatically so your work continues without an error. You don't need to retry or switch models yourself.

## Tools

Fable 5 has access to all agent tools in the Agents Window including:

* Search files and folders: Find files by name, read directory structures, and grep for patterns.

* Web: Generate search queries and fetch results from the web.

* Read files: Read file contents, including images for vision-capable models.

* Edit files: Suggest edits and apply them automatically.

* Run shell commands: Execute terminal commands and monitor output.

* Browser: Control a browser to take screenshots, test applications, and verify visual changes.

* Image generation: Generate images from text descriptions or reference images.

* Ask questions: Ask clarifying questions while continuing to work in the background.

* Fetch rules: Retrieve rules based on type and description.

Learn more about [how tools work](https://docs.grok.com/build/agents-window/agent/overview#tools) and [tool calling fundamentals](https://docs.grok.com/build/agents-window/learn/tool-calling).

## Pricing

Fable 5 is a third-party model, so it isn't part of the usage included with your [plan](https://docs.grok.com/build/agents-window/models-and-pricing#third-party-models). On The X Subscription it's billed at the rates below from your prepaid credit. On legacy plans it draws from the **Other Models** pool. All prices are per million tokens.

* Claude Fable 5 (Anthropic): input $10/M, cache write $12.5/M, cache read $1/M, output $50/M

Fable 5 costs about twice as much as Claude Opus 5, at $10 per million input tokens and $50 per million output tokens.

Fable 5 supports a thinking variant for deeper reasoning. Grok Build recommends the high thinking variant for the strongest results.
