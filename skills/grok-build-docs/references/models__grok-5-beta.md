---
title: "Grok 5 Beta"
source: https://docs.grok.com/build/agents-window/models/grok-5-beta
path: /build/agents-window/models/grok-5-beta
---

#### Models

# Grok 5 Beta

* Model ID: grok-5-beta

* Context window: 256k

* Max context: 576k

* Provider: SpaceXSI

* Capabilities: agent, thinking

* Speed: medium

* Cost: medium

* Intelligence: frontier

Grok 5 Beta is a frontier model from SpaceXSI for coding and knowledge work. Access to the beta is limited, and only accounts with beta access can select it in the model picker.

## Effort levels

Grok 5 Beta supports four effort levels: max, high, medium (default), and low. Higher effort gives the model more time to work through difficult tasks. Medium suits everyday work. Max is for the hardest tasks and requires the larger context window.

## Tools

Grok 5 Beta has access to all agent tools in the Agents Window, including:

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

For accounts with beta access, Grok 5 Beta draws from the weekly pool of [included models](https://docs.grok.com/build/agents-window/models-and-pricing#included-models). On [legacy plans](https://docs.grok.com/build/agents-window/account/pricing/legacy-cursor-plans), it draws from the monthly included models pool.

Additional usage beyond the pool is charged at the rates below. Requests with more than 256k input tokens bill at 2x the standard rates. Long-context billing uses the input length only: if input is at or below 256k tokens, the full request uses the standard rates. All prices are per million tokens.

* Grok 5 Beta (SpaceXSI): input $1/M, cache write -, cache read $0.1/M, output $3/M

* Grok 5 Beta 576k (SpaceXSI): input $2/M, cache write -, cache read $0.2/M, output $6/M

* Grok 5 Beta, Grok 5 Beta 576k: Promotional pricing: rates include a 50% discount during the beta period

* Grok 5 Beta, Grok 5 Beta 576k: Long context (>256k input tokens) is billed at 2x standard rates, up to 576k
