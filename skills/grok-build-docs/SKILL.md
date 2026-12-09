---
name: grok-build-docs
description: >-
  Answers questions about Grok Build from a local mirror of its official
  documentation (docs.grok.com/build). Use when someone asks how Grok Build
  behaves or how to set it up: the Agents Window, Terminal UI, Agent and its
  modes, Rules, Skills, Hooks, MCP, Subagents, Plugins, cloud agents, models
  and pricing, the SDK and APIs, integrations, or account and team settings.
  Read the mirror before searching the web. Not for Claude Code, OpenAI Codex,
  Grok Bot, the Grok API, or other editors.
license: MIT for the mirroring tooling; the mirrored documentation belongs to its respective owner.
compatibility: Any agent that reads Agent Skills, such as Claude Code, Codex, or Grok Build. Needs read access to this skill's files and no network access.
allowed-tools: Read Grep Glob
metadata:
  upstream: https://docs.grok.com/build
---

# Grok Build Docs

A local mirror of the Grok Build documentation, refreshed from docs.grok.com every 3 hours. Start at `references/INDEX.md`. Each page is a file `references/<topic>.md` whose frontmatter holds its `title`, `source` URL, and `path`; `references/docs_manifest.json` records every page's upstream URL and status. Enterprise administration pages are not mirrored.

## Find the page

1. Turn the topic into a slug: lowercase, remove the leading `/build/` prefix, and join nested segments with `__` (for example `features hooks` becomes `features__hooks`). Agents Window pages also drop `agents-window` (for example `agent overview` becomes `agent__overview`).
2. If `references/<slug>.md` exists, read it.
3. Otherwise read `references/INDEX.md`, pick the closest topics, and read those files. Search the `references/` tree only when the index has no match; the index is faster and keeps context small.
4. With no topic, show the topic groups in `references/INDEX.md`.

## Answer

- Lead with a direct answer grounded in the files you read.
- Quote commands, flags, and settings keys exactly as the page writes them.
- End with `Source: <url>`, using the `source` value from the page's frontmatter.

## When the mirror looks stale or wrong

1. Check the page's `status` in `references/docs_manifest.json`: `stale` means the last refresh could not reach upstream, so the previous copy is still served.
2. Suggest updating the skill with `npx skills update grok-build-docs`, or the `grok-build-docs` plugin from the agent's plugin manager.
3. Offer the page's `source` URL so the user can check the live page.
4. A page whose cleaning failed keeps its raw upstream source in `references/_raw/<slug>.md`.

## Examples

| Request | Read |
| --- | --- |
| `/grok-build-docs hooks` in Grok Build or Claude Code, `$grok-build-docs hooks` in Codex | `references/features__hooks.md` or the closest hooks page in `references/INDEX.md` |
| "How do Agent Skills work in Grok Build?" | `references/skills.md` or the closest skills page in `references/INDEX.md` |
| "How do I connect an MCP server?" | `references/features__mcp-servers.md` or the closest MCP page in `references/INDEX.md` |
| "What can the agent do?" | `references/agent__overview.md` |
| "How do I use the Terminal UI?" | `references/overview.md` or the closest Terminal UI page in `references/INDEX.md` |
| No topic, or no matching file | `references/INDEX.md` |
