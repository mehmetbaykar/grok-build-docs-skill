---
title: "Claude Opus 5.5"
source: https://docs.grok.com/build/agents-window/models/claude-opus-5-5
path: /build/agents-window/models/claude-opus-5-5
---

#### Models

# Claude Opus 5.5

* Model ID: claude-opus-5-5

* Context window: 300k

* Max context: 1M

* Provider: Anthropic

* Capabilities: agent, thinking, images

* Speed: medium

* Cost: high

* Intelligence: frontier

> [!NOTE]
>
> Grok Build recommends using [Claude Opus 5.6](https://docs.grok.com/build/agents-window/models/claude-opus-5-6). It's Anthropic's latest Opus model and costs the same. Claude Opus 5.5 remains available.

Claude Opus 5.5 is Anthropic's previous Opus model and replaces [Opus 5](https://docs.grok.com/build/agents-window/models/claude-opus-5). It sets a new high score on [CursorBench](https://cursor.com/cursorbench), ahead of Fable 5.1, and costs 20% less than Opus 5 per token. Grok Build recommends the high thinking variant for the best results.

## Strengths

* Highest CursorBench score of any model in Grok Build at launch, at standard Opus pricing rather than Fable pricing.
* Clearer communication than earlier Opus models. It explains what it did and why without over-elaborating, which makes long agent sessions easier to follow.
* Strong at front-end and UI work. Early testers used it to design and build complete interfaces from scratch.
* Works well as a coordinator for [subagents](https://docs.grok.com/build/agents-window/subagents). It delegates cleanly and keeps the parent task on track across long runs.
* Zero Data Retention compatible. Like earlier Opus models, and unlike Fable 5.1, Opus 5.5 has no data-retention requirements for general access. Teams using ZDR with Opus today can keep that setup with Opus 5.5.

## Limitations

* Still an Opus-tier price. It uses prepaid credit (or the Other Models pool on legacy plans) faster than [Sonnet 5.5](https://docs.grok.com/build/agents-window/models/claude-sonnet-5-5) or Composer.

## Tools

Opus 5.5 has access to all agent tools in the Agents Window including:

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

Opus 5.5 is a third-party model, so it isn't part of the usage included with your [plan](https://docs.grok.com/build/agents-window/models-and-pricing#third-party-models). On The X Subscription it's billed at the rates below from your prepaid credit. On legacy plans it draws from the **Other Models** pool. All prices are per million tokens.

* Claude Opus 5.5 (Anthropic): input $4/M, cache write $5/M, cache read $0.2/M, output $20/M

* Claude Opus 5.5 (Fast Mode) (Anthropic): input $8/M, cache write $10/M, cache read $0.4/M, output $40/M

Opus 5.5 bills at $4 per million input tokens and $20 per million output tokens, down from $5 and $25 for Opus 5. Prompt-cache reads are $0.20 per million tokens (0.05x the input rate), down from 0.10x on Opus 5.

A **Fast mode** tier (`claude-opus-5-5-fast`) is available at launch for higher-priority output. On legacy request-based plans, it requires Max Mode. It bills at $8/M input and $40/M output tokens. Use it selectively for time-sensitive or critical work.

Global endpoints use the rates above. Regional and US-only endpoints are priced 10% higher, at $4.40/M input and $22/M output tokens. See [Privacy and Data Governance](https://docs.grok.com/build/agents-window/enterprise/privacy-and-data-governance) for data residency details.

All Opus 5.5 prompts bill at the base per-token rates in the table above, including when context goes above 300k. There is no separate long-context multiplier for Opus 5.5. Context windows up to 1M tokens use the same rates.

Opus 5.5 supports a thinking variant for deeper reasoning. Grok Build recommends using the high thinking variant for the strongest results.
