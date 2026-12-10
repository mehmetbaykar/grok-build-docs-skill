---
title: "Terminal UI"
source: https://docs.grok.com/build/overview
path: /build/overview
---

#### Getting started

# Terminal UI

**The Grok Build TUI runs Grok Build in your terminal as the `grok` command.** Use it interactively, headlessly in scripts or bots, or through the Agent Client Protocol (ACP) in other apps. For the desktop app, see the [Agents Window](https://docs.grok.com/build).

* [Install](#install)
* [CLI reference](https://docs.grok.com/build/cli/reference)

## Install

Run the command for your system. It downloads the latest stable release and adds `grok` to your `PATH`:

```bash customLanguage="bashMacLinux"
curl -fsSL https://x.ai/cli/unified/install.sh | bash
```

```bash customLanguage="powershell"
irm https://x.ai/cli/unified/install.ps1 | iex
```

## Run Grok

Start Grok in your project folder:

```bash customLanguage="bash"
cd your-project
grok
```

If your shell can't find `grok`, open a new terminal.

On first launch, Grok opens your browser to sign in, and keeps you signed in after that. If there is no browser, use another method:

| Where you're working | Sign in with | Command |
| -------------------- | ------------ | ------- |
| Your own machine | Browser | `grok` |
| SSH or a remote machine | Device code | `grok login --device-auth` |
| CI and scripts | API key | `export XAI_API_KEY="xai-..."` |

For every sign-in option, see [Authentication](https://docs.grok.com/build/enterprise#authentication).

## Ask your first question

At the prompt, start with a question that works in any repository:

```text
Explain this repo.
```

Grok reads the files it needs, shows each step as it runs, and answers with a summary of the codebase. Once you see that, the install, sign-in and project are all working.

Then point it at a file with `@`:

```text
@src/main.rs Walk me through this file.
```

In a session, `/usage` shows your credit usage.

## Features

* [Modes](https://docs.grok.com/build/modes-and-commands) — Shift+Tab cycles modes; in Plan, Grok edits only Markdown until you approve.
* [Agent Dashboard](https://docs.grok.com/build/features/dashboard) — Sessions grouped by state, with prompts answered inline from the number keys.
* [Plugins and MCP](https://docs.grok.com/build/features/skills-plugins-marketplaces) — Add an MCP server with one command, and its tools sit beside the built-in ones.

In depth: [CLI reference](https://docs.grok.com/build/cli/reference) · [Headless and scripting](https://docs.grok.com/build/cli/headless-scripting) · [MCP servers](https://docs.grok.com/build/features/mcp-servers) · [Custom models](https://docs.grok.com/build/settings/reference#modelid) · [Enterprise deployments](https://docs.grok.com/build/enterprise) · [Grok 4.7 on the API](https://docs.grok.com/developers/grok-4-7#using-the-api) · [Grok Bot](https://docs.grok.com/grok-bot/overview)

## Run headlessly

Headless mode is ideal for scripts, automations, or integration into other apps:

```bash customLanguage="bash"
grok -p "Explain this codebase"
grok -p "Explain the architecture" --output-format streaming-json
```

For its flags and output formats, see [Headless and Scripting](https://docs.grok.com/build/cli/headless-scripting).

## Update

One command updates Grok for both interactive and headless use:

```bash customLanguage="bash"
grok update
```

To see what each release changed, read the [Changelog](https://grok.com/product/build/changelog).

## Requirements

* macOS (Apple silicon or Intel) or Linux (x86\_64 or arm64) with glibc 2.28 or later. Alpine and other musl-based distributions aren't supported. On Windows, use PowerShell or WSL.
* A terminal, and a project folder to run Grok in.
* A SpaceXSI account to sign in with, or an API key.

## Explore the Terminal UI documentation

**Get started**

* [Getting started](https://docs.grok.com/build/overview)
* [What's new](https://docs.grok.com/build/whats-new)
* [Changelog](https://grok.com/product/build/changelog)

**Use the Terminal UI**

* [Modes and commands](https://docs.grok.com/build/modes-and-commands)
* [Keyboard shortcuts](https://docs.grok.com/build/keyboard-shortcuts)
* [Plan mode](https://docs.grok.com/build/features/plan-mode)
* [Sessions](https://docs.grok.com/build/features/sessions)
* [Background tasks](https://docs.grok.com/build/features/background-tasks)
* [Agent dashboard](https://docs.grok.com/build/features/dashboard)
* [Remote control](https://docs.grok.com/build/features/remote-control)

**Agents and automation**

* [Subagents](https://docs.grok.com/build/features/subagents)
* [Agent messaging](https://docs.grok.com/build/features/agent-messaging)
* [Workflows](https://docs.grok.com/build/features/workflows)
* [Worktrees](https://docs.grok.com/build/features/worktrees)
* [Cloud send](https://docs.grok.com/build/features/cloud-send)
* [Headless and scripting](https://docs.grok.com/build/cli/headless-scripting)

**Customize**

* [AGENTS.md](https://docs.grok.com/build/features/project-rules)
* [Skills, plugins, and marketplaces](https://docs.grok.com/build/features/skills-plugins-marketplaces)
* [MCP servers](https://docs.grok.com/build/features/mcp-servers)
* [Hooks](https://docs.grok.com/build/features/hooks)
* [Status line](https://docs.grok.com/build/features/status-line)
* [Theming](https://docs.grok.com/build/features/theming)

**Security**

* [Permissions](https://docs.grok.com/build/features/permissions)
* [Sandbox](https://docs.grok.com/build/features/sandbox)

**Reference**

* [Terminal UI settings](https://docs.grok.com/build/settings)
* [Terminal UI settings reference](https://docs.grok.com/build/settings/reference)
* [CLI reference](https://docs.grok.com/build/cli/reference)
* [Terminal support](https://docs.grok.com/build/cli/terminal-support)

**Enterprise**

* [Enterprise deployments](https://docs.grok.com/build/enterprise)
* [ZDR video storage](https://docs.grok.com/build/settings/zdr-video-storage)
