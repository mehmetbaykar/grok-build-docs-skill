---
title: "Windows Cloud Agents"
source: https://docs.grok.com/build/agents-window/cloud-agent/windows
path: /build/agents-window/cloud-agent/windows
---

#### Cloud Agents

# Windows Cloud Agents

Cloud Agents can also run on Windows, each on its own isolated Windows virtual machine. Use them to build and test Windows apps, reproduce Windows-only bugs, and drive Windows desktop software with [computer use](https://docs.grok.com/build/agents-window/cloud-agent/capabilities#computer-use).

They use the same [environments](https://docs.grok.com/build/agents-window/cloud-agent/setup), [Builds](https://docs.grok.com/build/agents-window/cloud-agent/builds), and secrets as Linux Cloud Agents; the environment's platform decides which one an agent runs.

> [!NOTE]
>
> Windows Cloud Agents are in beta. Behavior and limits may change.
>
> Windows Cloud Agents are available to a limited set of accounts. If the **Platform** setting is missing or **Windows** shows "Not enabled for you", you don't have access yet.
>
> To request access or ask about Windows Cloud Agents, email [support@x.ai](mailto:support@x.ai).

## Create a Windows environment

Set the platform in the dashboard or in a committed `.cursor/environment.json`. Either way, the environment needs a successful Build before agents get your setup.

### In the Cloud Agents dashboard

1. **Create the environment**

   In the [Cloud Agents dashboard](https://grok.com/dashboard/cloud-agents), select **New environment**. Pick your repositories, name the environment, choose a scope, and select **Skip & save**. You choose Windows in the next step.

2. **Switch to Windows**

   Open the environment and set **Platform** to **Windows**. This removes any Dockerfile, image, or snapshot.

3. **Configure it**

   Edit the scripts and add the credentials your scripts and tests need under **Secrets**; see [Scripts on Windows](#scripts-on-windows).

4. **Run a Build**

   Saving a change starts a Build. Follow it under **Builds**.

### In code with environment.json

Commit a `.cursor/environment.json` that sets `"platform": "windows"`, then create an environment from that repository and set its **environment.json location** to the file:

```json
{
  "platform": "windows",
  "install": "pnpm install --frozen-lockfile",
  "terminals": [{ "name": "Web app", "command": "pnpm dev" }]
}
```

How `platform` works:

* **Values**: `"ubuntu"` or `"windows"`. Without `platform`, the environment runs Ubuntu.
* **Not allowed on Windows**: `build`, `image`, and `snapshot`. Put your setup in `baseInstall` and `install` instead; see [How Windows builds work](#how-windows-builds-work).
* **`shell`** (Windows only): `"powershell"`, the default, or `"bash"` to run your commands in Git Bash.
* **`baseInstall`**: the base layer of a Windows environment, in place of a Dockerfile, image, or snapshot.
* **Which setting wins**: when an environment reads a committed file, the file decides the platform, not the dashboard.

## The Windows machine

Every Windows agent runs on its own virtual machine. The table shows what's installed on it and which shell runs your environment's commands. To adapt Linux scripts, see [Scripts on Windows](#scripts-on-windows).

| Area | Windows Cloud Agents |
| :-- | :-- |
| Operating system | Windows Server 2022 Datacenter |
| Installed tools | Git for Windows and winget, plus Node.js (with pnpm and Yarn), Python 3, GNU make, and FFmpeg once a [Build](#how-windows-builds-work) succeeds |
| `baseInstall`, `install`, `start`, and `terminals` | Windows PowerShell 5.1 by default; Git Bash with `"shell": "bash"` |
| Agent's shell | Windows PowerShell 5.1 |
| Repositories | `C:\agent\repos\<repo>` |

## Scripts on Windows

Your `baseInstall`, `install`, `start`, and `terminals` commands run in Windows PowerShell 5.1 by default. Set `"shell": "bash"` to run them in Git Bash instead.

### Choose a shell

Cross-platform tools such as `npm`, `pnpm`, `pip`, and `go` work in either shell. Linux-only commands such as `apt-get` don't; install Windows tools with winget or the vendor's installer instead.

### Catch failed steps

PowerShell keeps going after a program fails, and only the last program's exit code reaches the Build, so a failed step can look like a successful Build. Check the exit code after each program:

```powershell
pnpm install --frozen-lockfile
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
pnpm build
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
```

### Run installers as administrator

Installers that ask for administrator rights elevate without a prompt. Windows Server 2022 has no `sudo`; to elevate your own step, start it with `Start-Process -Verb RunAs -Wait -PassThru` and check the exit code. For MSI installers, `3010` also means success:

```powershell
$p = Start-Process msiexec.exe -ArgumentList '/i', 'build-tools.msi', '/qn' -Verb RunAs -Wait -PassThru
if ($p.ExitCode -ne 0 -and $p.ExitCode -ne 3010) { exit $p.ExitCode }
```

### Allow download hosts

If the environment uses a network allowlist, add your installers' download hosts to it. winget downloads from `cdn.winget.microsoft.com`. See [Secrets and network](#secrets-and-network).

## How Windows builds work

Windows Builds work as they do on Linux; see [Cloud Agent builds](https://docs.grok.com/build/agents-window/cloud-agent/builds). Each Windows Build:

1. Starts from Grok Build's Windows image.
2. Clones your repositories.
3. Runs `baseInstall`.
4. Runs `install`.
5. Saves the disk.

Considerations:

* **Before the first successful Build:** Windows agents start from the plain image. They skip your `install` command and can't use computer use.
* **Incremental builds:** [incremental builds](https://docs.grok.com/build/agents-window/cloud-agent/builds/incremental) work on Windows too, with one difference; see [Windows environments](https://docs.grok.com/build/agents-window/cloud-agent/builds/incremental#windows-environments).
* **Secrets:** `install` gets the same secrets as on Linux; see [Secrets and network](#secrets-and-network).

## Secrets and network

Secrets reach your scripts and the agent as environment variables, and `install` gets the same secrets as on Linux; see [How secrets work with builds](https://docs.grok.com/build/agents-window/cloud-agent/builds#how-secrets-work-with-builds). [Network access](https://docs.grok.com/build/agents-window/cloud-agent/security-network#network-access) modes and allowlists apply as they do on Linux. On Windows, the agent's git token is stored inside the VM. HTTP secrets don't apply; see [Feature support](#feature-support).

## Feature support

The table shows which Cloud Agent features work on Windows. For shells, scripts, Builds, and secrets, see the sections above.

| Feature | Windows | Notes |
| :-- | :-- | :-- |
| [Computer use](https://docs.grok.com/build/agents-window/cloud-agent/capabilities#computer-use) and screen recording | Supported | |
| [Remote desktop control](https://docs.grok.com/build/agents-window/cloud-agent/capabilities#remote-desktop-control) | Supported | |
| Shared terminal sessions | Supported | PowerShell and Git Bash |
| Forks | Supported | Processes your `start` command started keep running |
| Hooks in `.cursor/hooks.json` | Supported | Run in PowerShell; team hooks marked only for Linux are skipped |
| Rules and skills | Supported | |
| Snapshots, Dockerfiles, and custom images | Not yet | Use `baseInstall` and `install` |
| Docker | Not yet | Use a Linux environment |
| WSL 2 and Hyper-V | Supported | Turn on [nested virtualization](https://docs.grok.com/build/agents-window/cloud-agent/nested-virtualization) |
| HTTP secrets, team header rules, and extra trusted CA certificates | Not yet | Use ordinary secrets |
| AWS IAM roles | Not yet | The agent doesn't start when a role applies |

## Troubleshooting

**Why do I see "Windows cloud agents are not enabled for this account"?**

Your account doesn't have access to Windows Cloud Agents yet. Switch the environment's **Platform** back to **Ubuntu**, or remove `"platform": "windows"` from `.cursor/environment.json`.

**Why do I see "Windows environments boot a golden disk and cannot set build, image, or snapshot"?**

Remove `build`, `image`, and `snapshot` from the environment's configuration or from `.cursor/environment.json`.

**Why do I see "Windows environments cannot be set up by an agent yet"?**

The setup agent doesn't set up Windows environments yet. Configure the environment yourself; see [Create a Windows environment](#create-a-windows-environment).

**Why is the agent running Linux?**

Check that the environment's **Platform** is **Windows**, or that `.cursor/environment.json` on the branch the agent used sets `"platform": "windows"`. Agents started without a chosen environment use the [environment resolution order](https://docs.grok.com/build/agents-window/cloud-agent/configuration-in-code#environment-resolution-order).

**Why is an agent running on Windows?**

Agents started from Slack, GitHub, Linear, or automations use the [environment resolution order](https://docs.grok.com/build/agents-window/cloud-agent/configuration-in-code#environment-resolution-order). A personal Windows environment for a repository can make those agents run on Windows.

**Why can't the agent use computer use?**

The computer use helper comes from a Build. Run a successful Build, then start a new agent.

## Related

* [Cloud environment setup](https://docs.grok.com/build/agents-window/cloud-agent/setup)
* [Cloud Agent builds](https://docs.grok.com/build/agents-window/cloud-agent/builds)
* [Incremental builds](https://docs.grok.com/build/agents-window/cloud-agent/builds/incremental)
* [Secrets & network](https://docs.grok.com/build/agents-window/cloud-agent/security-network)
* [Nested virtualization](https://docs.grok.com/build/agents-window/cloud-agent/nested-virtualization)
