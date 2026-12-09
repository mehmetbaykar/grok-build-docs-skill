---
title: "Gemini 4 Hydrogen"
source: https://docs.grok.com/build/agents-window/models/gemini-4-hydrogen
path: /build/agents-window/models/gemini-4-hydrogen
---

#### Models

# Gemini 4 Hydrogen

* Model ID: gemini-4-hydrogen

* Context window: 200k

* Max context: 1M

* Provider: Google

* Capabilities: agent, thinking, images

* Speed: fast

* Cost: medium

* Intelligence: high

Gemini 4 Hydrogen is Google's fast, cost-efficient Gemini model and the successor to [Gemini 3.8 Flash](https://docs.grok.com/build/agents-window/models/gemini-3-8-flash). Use it for everyday agentic coding and tool-heavy work. For the hardest tasks, use [Gemini 4 Carbon](https://docs.grok.com/build/agents-window/models/gemini-4-carbon).

## Effort levels

Gemini 4 Hydrogen supports four effort levels: xhigh, high (the default), medium, and low. Keep it on high for agentic coding. Quality drops noticeably at medium and low, so use those only for simple, latency-sensitive tasks. Raise it to xhigh for hard debugging and reasoning, at the cost of more thinking tokens and slower responses.

## Tools

Gemini 4 Hydrogen has access to all agent tools in the Agents Window including:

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

Gemini 4 Hydrogen is a third-party model, so it isn't part of the usage included with your [plan](https://docs.grok.com/build/agents-window/models-and-pricing#third-party-models). On The X Subscription it's billed at the rates below from your prepaid credit. On legacy plans it draws from the **Other Models** pool. All prices are per million tokens.

* Gemini 4 Hydrogen (Google): input $1.5/M, cache write -, cache read $0.075/M, output $7.5/M
