---
title: "Claude Haiku 5.5"
source: https://docs.grok.com/build/agents-window/models/claude-haiku-5-5
path: /build/agents-window/models/claude-haiku-5-5
---

#### Models

# Claude Haiku 5.5

* Model ID: claude-haiku-5-5

* Context window: 300k

* Max context: 1M

* Provider: Anthropic

* Capabilities: agent, thinking, images

* Speed: fast

* Cost: low

* Intelligence: high

Claude Haiku 5.5 is the fastest model in Anthropic's Claude 5.5 family and the successor to [Claude 4.5 Haiku](https://docs.grok.com/build/agents-window/models/claude-4-5-haiku). It scores 48.4% on [CursorBench](https://cursor.com/cursorbench) at max effort, on the same cost-performance curve as [Sonnet 5.5](https://docs.grok.com/build/agents-window/models/claude-sonnet-5-5) and [Opus 5.5](https://docs.grok.com/build/agents-window/models/claude-opus-5-5), at a tenth of Haiku 4.5's per-token price for requests up to 100k input tokens. Add it to the model picker from **Grok Build Settings > Models**.

## Strengths

* Low cost for high-volume work. Requests up to 100k input tokens bill at $0.10/M input and $0.50/M output.
* The first Haiku with effort levels. With thinking on, its CursorBench score climbs from 30.9% at low effort to 48.4% at max.
* Thinking can be turned off at low, medium, and high effort for faster, cheaper responses.
* Supports context windows up to 1M tokens.

## Limitations

* Requests above 100k input tokens bill at 5x the standard rates. Long agent sessions with large contexts cost more per token once they cross that line.
* [Sonnet 5.5](https://docs.grok.com/build/agents-window/models/claude-sonnet-5-5) and [Opus 5.5](https://docs.grok.com/build/agents-window/models/claude-opus-5-5) score higher on CursorBench for harder tasks.
* Turning thinking off lowers quality. On CursorBench it scores 22.1% to 26.2% with thinking off, compared with 30.9% to 42.3% with thinking on at the same effort levels.

## Tools

Haiku 5.5 has access to all agent tools in the Agents Window including:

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

Haiku 5.5 is a third-party model, so it isn't part of the usage included with your [plan](https://docs.grok.com/build/agents-window/models-and-pricing#third-party-models). On The X Subscription it's billed at the rates below from your prepaid credit. On legacy plans it draws from the **Other Models** pool. All prices are per million tokens.

* Claude Haiku 5.5 (Anthropic): input $0.1/M, cache write $0.125/M, cache read $0.01/M, output $0.5/M

* Claude Haiku 5.5 (Long Context (>100k)) (Anthropic): input $0.5/M, cache write $0.625/M, cache read $0.05/M, output $2.5/M

Requests up to 100k input tokens bill at $0.10/M input and $0.50/M output. Prompt-cache writes are $0.125/M and cache reads are $0.01/M.

Requests above 100k input tokens (long context) bill at 5x those rates: $0.50/M input, $0.625/M cache write, $0.05/M cache read, and $2.50/M output.

A thinking variant is available for deeper reasoning.
