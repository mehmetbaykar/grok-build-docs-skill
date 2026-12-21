---
title: "Amazon Ergo"
source: https://docs.grok.com/build/agents-window/models/aws-bedrock-ergo-1-0
path: /build/agents-window/models/aws-bedrock-ergo-1-0
---

#### Models

# Amazon Ergo

* Model ID: aws-bedrock-ergo-1-0

* Context window: 300k

* Max context: 1M

* Provider: Amazon

* Capabilities: agent, thinking

* Speed: medium

* Cost: low

* Intelligence: high

Amazon Ergo is Amazon's open-weight coding model, served on AWS Bedrock. It supports a 300k token standard context window, or 1M tokens in Max Mode at the same per-token rates, and uses a single fixed reasoning effort (`medium`) with no effort picker. It doesn't accept image inputs. Add it to the model picker from **Grok Build Settings > Models**.

## Tools

Amazon Ergo has access to all agent tools in the Agents Window including:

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

Amazon Ergo is an open-weight model from Amazon, served on AWS Bedrock (`us.amazon.ergo-1.0`). Learn more about [where models are hosted](https://docs.grok.com/build/agents-window/models-and-pricing#faq) or see the full list of [sub-processors](https://trust.cursor.com/subprocessors).

## Pricing

Amazon Ergo is a third-party model, so it isn't part of the usage included with your [plan](https://docs.grok.com/build/agents-window/models-and-pricing#third-party-models). On The X Subscription it's billed at the rates below from your prepaid credit. On legacy plans it draws from the **Other Models** pool. All prices are per million tokens.

* Amazon Ergo (Amazon): input $1.1/M, cache write -, cache read $0.033/M, output $3.3/M

Prompts bill at the base per-token rates above across the full 1M context window, with no long-context surcharge. Cached input is applied automatically at $0.033 per million tokens, with no separate cache-write charge.
