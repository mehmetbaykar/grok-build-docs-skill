---
title: "Gemini Helium"
source: https://docs.grok.com/build/agents-window/models/gemini-helium
path: /build/agents-window/models/gemini-helium
---

#### Models

# Gemini Helium

* Model ID: gemini-helium

* Context window: 300k

* Max context: 1M

* Provider: Google

* Capabilities: agent, thinking, images

* Speed: fast

* Cost: medium

* Intelligence: high

Gemini Helium is Google's fast, cost-efficient Gemini model for agentic coding, at the same rates as [Gemini 4 Hydrogen](https://docs.grok.com/build/agents-window/models/gemini-4-hydrogen). Use it for everyday agentic coding and tool-heavy work. For the hardest tasks, use [Gemini 4 Carbon](https://docs.grok.com/build/agents-window/models/gemini-4-carbon).

* 300k token context window, or 1M in Max Mode at the same per-token rates, with up to 65,536 output tokens per response.

## Effort levels

Gemini Helium supports five effort levels: xhigh, high (the default), medium, low, and minimal. Keep it on high for agentic coding. Use medium, low, or minimal only for simple, latency-sensitive tasks. Raise it to xhigh for hard debugging and reasoning, at the cost of more thinking tokens and slower responses.

## Tools

Gemini Helium has access to all agent tools in the Agents Window including:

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

Gemini Helium is a third-party model, so it isn't part of the usage included with your [plan](https://docs.grok.com/build/agents-window/models-and-pricing#third-party-models). On The X Subscription it's billed at the rates below from your prepaid credit. On legacy plans it draws from the **Other Models** pool. All prices are per million tokens.

* Gemini Helium (Google): input $1.5/M, cache write -, cache read $0.075/M, output $7.5/M

Prompts bill at the base per-token rates above across the full 1M context window, with no long-context multiplier. Cached input is applied automatically at $0.075 per million tokens, with no cache-write charge. Output pricing includes thinking tokens.
