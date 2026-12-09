---
title: "Terminal UI"
source: https://docs.grok.com/build/overview
path: /build/overview
---

#### Getting started

# Terminal UI

The Grok Build TUI runs Grok Build in your terminal as the `grok` command. Use it interactively, headlessly in scripts or bots, or through the Agent Client Protocol (ACP) in other apps. For the desktop app, see the [Agents Window](https://docs.grok.com/build).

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

## Features

* [Plugins, skills](https://docs.grok.com/build/features/skills-plugins-marketplaces) and [MCP servers](https://docs.grok.com/build/features/mcp-servers). Extend what Grok can do.
* [Agent Dashboard](https://docs.grok.com/build/features/dashboard). Every session at a glance, and which agents need input.
* [Modes and Commands](https://docs.grok.com/build/modes-and-commands). Switch modes with Shift+Tab and use slash commands.
* [CLI Reference](https://docs.grok.com/build/cli/reference). The `grok` subcommands and common flags.

## Next

* [Custom Models](https://docs.grok.com/build/settings/reference#modelid). Use any model through `~/.grok/config.toml`.
* [Grok 4.7 on the API](https://docs.grok.com/developers/grok-4-7#using-the-api). Call the model from your own agent or tool.
* [Enterprise Deployments](https://docs.grok.com/build/enterprise)
* [Grok Bot](https://docs.grok.com/grok-bot/overview): AI teammates on a cloud computer
