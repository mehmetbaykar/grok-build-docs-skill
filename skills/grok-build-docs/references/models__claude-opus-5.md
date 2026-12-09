---
title: "Claude Opus 5"
source: https://docs.grok.com/build/agents-window/models/claude-opus-5
path: /build/agents-window/models/claude-opus-5
---

#### Models

# Claude Opus 5

* Model ID: claude-opus-5

* Context window: 300k

* Max context: 1M

* Provider: Anthropic

* Capabilities: agent, thinking, images

* Speed: medium

* Cost: high

* Intelligence: frontier

> [!NOTE]
>
> Grok Build recommends using [Claude Opus 5.5](https://docs.grok.com/build/agents-window/models/claude-opus-5-5). It replaces Opus 5 with a higher CursorBench score at 20% lower input and output rates.

Claude Opus 5 is Anthropic's previous Opus model and replaces Opus 4.8. It is a step-change over Opus 4.8 on agentic coding, professional knowledge work, and long-horizon reasoning, and it lands on par with Fable 5 on [CursorBench](https://cursor.com/cursorbench) at Opus pricing. Grok Build recommends the high thinking variant for the best results.

## Strengths

* Stronger than Opus 4.8 on thoroughness, carefulness, and intent understanding. It holds the goal across long sessions and finishes multi-step work with less hand-holding.
* Competitive with Fable 5 on hard coding work, often finishing tasks faster end-to-end while charging standard Opus rates.
* Strong at planning and tool use. It maps work before executing, chains tool results into follow-up actions, and adapts when tool output surprises it.
* Zero Data Retention compatible. Unlike Fable 5 and Fable 5.1, Opus 5 does not require Anthropic data-retention opt-in.

## Limitations

* Costs more than [Opus 5.5](https://docs.grok.com/build/agents-window/models/claude-opus-5-5) per token ($5/$25 vs $4/$20) while scoring lower on CursorBench.
* Same per-token price as Opus 4.8, so it still uses prepaid credit (or the Other Models pool on legacy plans) faster than Sonnet or Composer.
* Can over-elaborate in long sessions where brevity matters more than depth.

## Tools

Opus 5 has access to all agent tools in the Agents Window including:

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

Opus 5 is a third-party model, so it isn't part of the usage included with your [plan](https://docs.grok.com/build/agents-window/models-and-pricing#third-party-models). On The X Subscription it's billed at the rates below from your prepaid credit. On legacy plans it draws from the **Other Models** pool. All prices are per million tokens.

* Claude Opus 5 (Anthropic): input $5/M, cache write $6.25/M, cache read $0.5/M, output $25/M

* Claude Opus 5 (Fast Mode) (Anthropic): input $10/M, cache write $12.5/M, cache read $1/M, output $50/M

A **Fast mode** tier (`claude-opus-5-fast`) is available at launch for higher-priority output. On legacy request-based plans, it requires Max Mode. It bills at $10/M input and $50/M output tokens. Use it selectively for time-sensitive or critical work.

All Opus 5 prompts bill at the base per-token rates in the table above, including when context goes above 300k. There is no separate long-context multiplier for Opus 5. Context windows up to 1M tokens use the same rates.

Opus 5 supports a thinking variant for deeper reasoning. Grok Build recommends using the high thinking variant for the strongest results.
