---
title: "Claude Sonnet 5.5"
source: https://docs.grok.com/build/agents-window/models/claude-sonnet-5-5
path: /build/agents-window/models/claude-sonnet-5-5
---

#### Models

# Claude Sonnet 5.5

* Model ID: claude-sonnet-5-5

* Context window: 200k

* Max context: 1M

* Provider: Anthropic

* Capabilities: agent, thinking, images

* Speed: medium

* Cost: medium

* Intelligence: frontier

> [!NOTE]
>
> Grok Build recommends using [Claude Sonnet 5.6](https://docs.grok.com/build/agents-window/models/claude-sonnet-5-6). It's Anthropic's latest Sonnet model and costs the same. Claude Sonnet 5.5 remains available.

Claude Sonnet 5.5 is Anthropic's previous medium-tier model and the successor to [Sonnet 5](https://docs.grok.com/build/agents-window/models/claude-sonnet-5). It scores 55.5% on [CursorBench](https://cursor.com/cursorbench) at max effort, second only to [Opus 5.5](https://docs.grok.com/build/agents-window/models/claude-opus-5-5). It keeps Sonnet 5's input and output rates and halves the cache-read rate. Add it to the model picker from **Grok Build Settings > Models**.

## Strengths

* Frontier-level CursorBench results at Sonnet pricing. It sits on the same cost-performance frontier as Opus 5.5.
* Scales with effort. Its score climbs from 35.8% at low effort to 55.5% at max, so you can trade tokens for quality on harder tasks.
* Supports thinking mode and context windows up to 1M tokens.

## Limitations

* For peak quality on the hardest tasks, [Opus 5.5](https://docs.grok.com/build/agents-window/models/claude-opus-5-5) remains the stronger choice.
* Higher effort levels use many more tokens. On CursorBench, max effort costs about 6x more per task than the default high effort.

## Tools

Sonnet 5.5 has access to all agent tools in the Agents Window including:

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

Sonnet 5.5 is a third-party model, so it isn't part of the usage included with your [plan](https://docs.grok.com/build/agents-window/models-and-pricing#third-party-models). On The X Subscription it's billed at the rates below from your prepaid credit. On legacy plans it draws from the **Other Models** pool. All prices are per million tokens.

* Claude Sonnet 5.5 (Anthropic): input $2/M, cache write $2.5/M, cache read $0.1/M, output $10/M

Sonnet 5.5 bills at $2 per million input tokens and $10 per million output tokens, the same as Sonnet 5. Prompt-cache reads are $0.10 per million tokens, half of Sonnet 5's $0.20.

Global endpoints use the rates above. US-only endpoints are priced 10% higher, at $2.20/M input and $11/M output tokens. See [Privacy and Data Governance](https://docs.grok.com/build/agents-window/enterprise/privacy-and-data-governance) for data residency details.

All Sonnet 5.5 prompts bill at the base per-token rates in the table above, including when context goes above 200k. There is no separate long-context multiplier for Sonnet 5.5.

A thinking variant is available for deeper reasoning.
