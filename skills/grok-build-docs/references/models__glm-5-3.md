---
title: "GLM 5.3"
source: https://docs.grok.com/build/agents-window/models/glm-5-3
path: /build/agents-window/models/glm-5-3
---

#### Models

# GLM 5.3

* Model ID: glm-5.3

* Context window: 1M

* Max context: -

* Provider: Z.ai

* Capabilities: agent, thinking

* Speed: medium

* Cost: low

* Intelligence: high

GLM 5.3 is Z.ai's latest open-weight coding model and the successor to [GLM 5.2](https://docs.grok.com/build/agents-window/models-and-pricing#older-models). It supports a 1M-token context window and three reasoning levels (Low, High, and Max), with High as the default. Add it to the model picker from **Grok Build Settings > Models**. For a faster, lower-cost option from the same family, see [GLM 5.3 Flash](https://docs.grok.com/build/agents-window/models/glm-5-3-flash).

## Tools

GLM 5.3 has access to all agent tools in the Agents Window including:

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

## Hosting

GLM 5.3 is an open-weight model from Z.ai. Grok Build serves it through its inference partners. Learn more about [where models are hosted](https://docs.grok.com/build/agents-window/models-and-pricing#faq) or see the full list of [sub-processors](https://trust.cursor.com/subprocessors).

## Pricing

GLM 5.3 is a third-party model, so it isn't part of the usage included with your [plan](https://docs.grok.com/build/agents-window/models-and-pricing#third-party-models). On The X Subscription it's billed at the rates below from your prepaid credit. On legacy plans it draws from the **Other Models** pool. All prices are per million tokens.

* GLM 5.3 (Z.ai): input $1.4/M, cache write -, cache read $0.26/M, output $4.4/M

GLM 5.3 bills at the same per-token rates as GLM 5.2. Pricing is flat across the full context window, with no long-context surcharge and no separate cache-write fee.
