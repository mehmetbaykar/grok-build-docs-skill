---
title: "Gemini 3 Flash"
source: https://docs.grok.com/build/agents-window/models/gemini-3-flash
path: /build/agents-window/models/gemini-3-flash
---

#### Models

# Gemini 3 Flash

* Model ID: gemini-3-flash

* Context window: 200k

* Max context: 1M

* Provider: Google

* Capabilities: agent, thinking, images

* Speed: fast

* Cost: low

* Intelligence: moderate

Gemini 3 Flash is Google's speed-optimized model. At $0.50 per million input tokens, it's one of the cheapest options available. Use it for simple coding tasks, quick edits, and executing plans written by a more capable model.

## Strengths

* One of the fastest models. Optimized for low-latency responses. Good for simple edits, quick tasks, and subagent work where speed is critical.
* $0.50/1M input tokens. One of the most affordable options. Strong for cost-constrained workflows.
* Supports reasoning mode for tasks that need it, while keeping costs low.

## Tools

Gemini 3 Flash has access to all agent tools in the Agents Window including:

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

Gemini 3 Flash is a third-party model, so it isn't part of the usage included with your [plan](https://docs.grok.com/build/agents-window/models-and-pricing#third-party-models). On The X Subscription it's billed at the rates below from your prepaid credit. On legacy plans it draws from the **Other Models** pool. All prices are per million tokens.

* Gemini 3 Flash (Google): input $0.5/M, cache write -, cache read $0.05/M, output $3/M
