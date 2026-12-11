---
title: "GPT-6.2 Astra"
source: https://docs.grok.com/build/agents-window/models/gpt-6-2-astra
path: /build/agents-window/models/gpt-6-2-astra
---

#### Models

# GPT-6.2 Astra

* Model ID: gpt-6.2-astra

* Context window: 272k

* Max context: 1M

* Provider: OpenAI

* Capabilities: agent, thinking, images

* Speed: medium

* Cost: high

* Intelligence: frontier

> [!NOTE]
>
> Grok Build recommends using [GPT-6.3 Astra](https://docs.grok.com/build/agents-window/models/gpt-6-3-astra). It's OpenAI's latest Astra model and costs the same. GPT-6.2 Astra remains available.

GPT-6.2 Astra is the previous flagship model in OpenAI's GPT-6 family, built for the hardest end-to-end engineering work. It supports a 272k standard context window, up to 1M tokens in long context, image inputs, and configurable reasoning effort.

## Reasoning effort

GPT-6.2 Astra supports five reasoning effort levels: `low`, `medium` (default), `high`, `xhigh`, and `max`.

## Tools

GPT-6.2 Astra has access to all agent tools in the Agents Window including:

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

GPT-6.2 Astra is a third-party model, so it isn't part of the usage included with your [plan](https://docs.grok.com/build/agents-window/models-and-pricing#third-party-models). On The X Subscription it's billed at the rates below from your prepaid credit. On legacy plans it draws from the **Other Models** pool. All prices are per million tokens.

* GPT-6.2 Astra (OpenAI): input $8/M, cache write $10/M, cache read $0.4/M, output $40/M

* GPT-6.2 Astra (Fast Mode, Long Context (>272k)) (OpenAI): input $32/M, cache write $40/M, cache read $1.6/M, output $120/M

* GPT-6.2 Astra (Fast Mode) (OpenAI): input $16/M, cache write $20/M, cache read $0.8/M, output $80/M

* GPT-6.2 Astra (Long Context (>272k)) (OpenAI): input $16/M, cache write $20/M, cache read $0.8/M, output $60/M

A **Fast mode** tier (`gpt-6.2-astra-fast`) is available for priority processing at 2x the standard rates in both 272k standard context and 1M long context.

Requests over 272k input tokens use long-context pricing (up to 1M tokens) at 2x standard input, cache-write, and cache-read rates and 1.5x output rates. The same multipliers apply in Fast mode: long-context requests bill at 2x the Fast input, cache-write, and cache-read rates, and 1.5x the Fast output rate. Cache writes are billed at 1.25x the uncached input rate. Global endpoints use the rates above; regional and US-only endpoints are priced 10% higher. See [Privacy and Data Governance](https://docs.grok.com/build/agents-window/enterprise/privacy-and-data-governance) for data residency details.
