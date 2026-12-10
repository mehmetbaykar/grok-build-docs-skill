---
title: "Cloud environment setup"
source: https://docs.grok.com/build/agents-window/cloud-agent/setup
path: /build/agents-window/cloud-agent/setup
---

#### Cloud Agents

# Cloud environment setup

Cloud agents run in isolated Ubuntu or [Windows](https://docs.grok.com/build/agents-window/cloud-agent/windows) environments. Configure the environment so the agent has the same repos, tools, dependencies, secrets, and network access a developer would use.

Create a new environment in your [Cloud Agents dashboard](https://grok.com/dashboard/cloud-agents).

## What is a cloud agent environment?

The development environment for a cloud agent is similar to the setup on your laptop: cloned repos, installed dependencies, secrets, startup commands, and network access.

Effective development environments give agents full context on your codebase and organization, so they can test and verify their work.

\[Figure: A cloud agent's development environment: an isolated VM with repos, a browser, a terminal, secrets, and dependencies, under admin controls for networking, versioning, and audit logs. It lets agents run tests, verify their work, produce demos, and access services.]

## Why does environment configuration matter?

Agents are only as capable as the environments they run in. An agent that can write code but can't run tests, query services, or reach APIs cannot close the loop on its work.

To take engineering tasks from start to finish, cloud agents need a configured development environment with all the repositories, tools, dependencies, and context to stay autonomous and productive.

Development environments also make agent sessions faster. [Builds](https://docs.grok.com/build/agents-window/cloud-agent/builds) prepare repositories, tools, and dependencies in the background so agents start from a ready environment.

Environment setup is the most important step to improve the effectiveness of your cloud agents.

## Environment setup options

[]()

[]()

You can set up an environment in two ways:

1. **[Agent-driven setup](#agent-driven-setup-recommended)** (recommended): the setup agent proposes a base image and scripts and checks that they work. You add any secrets the install needs, then review and save.
2. **Set it up yourself**: choose a [base image](#set-up-your-base-image) or your own [Dockerfile](https://docs.grok.com/build/agents-window/cloud-agent/docker-image), add [environment scripts](#set-up-your-environment-scripts), and add [environment variables and secrets](https://docs.grok.com/build/agents-window/cloud-agent/security-network#environment-variables-and-secrets).

[]()

[]()

[]()

[]()

[]()

[]()

[]()

To keep the environment's configuration in your repository, see [Configuration in code](https://docs.grok.com/build/agents-window/cloud-agent/configuration-in-code). To share setup across a team or organization, see [Base configuration](https://docs.grok.com/build/agents-window/cloud-agent/base-configuration).

For multi-repo environments, repository dependencies, resource limits, Docker inside the environment, private networks, and Cloud-only `AGENTS.md` instructions, see [More setup options](#more-setup-options).

## Agent-driven setup (recommended)

Grok Build can set up your dev environment in the cloud in less than 10 minutes. The agent proposes the base image and scripts described in the sections below, plus a [`.cursor/environment.json`](https://docs.grok.com/build/agents-window/cloud-agent/configuration-in-code) that holds them, and you review and save them.

1. Start agent-driven setup from the [Cloud Agents dashboard](https://grok.com/dashboard/cloud-agents) (**New environment**, then **Start agent**) or from the [Agents Window](https://docs.grok.com/build/agents-window/agent/agents-window) (**Set up Environment** on the New Agent page).
2. Connect your repositories and add any secrets the install needs.
3. Review the `baseInstall` and `install` scripts the setup agent proposes (see [Set up your environment scripts](#set-up-your-environment-scripts)), then save.
4. Open **Builds** and confirm the [Build](https://docs.grok.com/build/agents-window/cloud-agent/builds) succeeded. New agents start from the active Build.

> [!NOTE]
>
> Saving starts a Build; setup is incomplete until you save. When **Base install script** is available for your team, the setup agent prefers `baseInstall` and uses a snapshot only if you ask for one. Without it, saving may set a snapshot. For an existing environment, it keeps the snapshot, Dockerfile, or image already in use.

As the agent works, you can watch its progress in a shared terminal session while it handles setup tasks like installing dependencies. Grok Build saves the environment after it verifies the code and completes a successful Build.

\[Figure: An agent setting up a cloud environment: it reads package.json, installs and runs the tests in a shared terminal, then saves the environment so future Cloud Agents start from it.]

Future Cloud Agents start from the active Build and can test changes by running your software. Commit the configuration to `.cursor/environment.json` so your whole team benefits. See [Example configurations](https://docs.grok.com/build/agents-window/cloud-agent/configuration-in-code#example-configurations) for the shape of the file the agent proposes.

## Set up your base image

This is how declarative environments work: you choose a base image, then scripts prepare tools and dependencies on top of it. On Ubuntu, set the base image one of these ways:

| Base image | Where you set it | Use it when |
| :-- | :-- | :-- |
| Default image + `baseInstall` | Set **Base install script** in the [Cloud Agents dashboard](#edit-scripts-in-the-dashboard), or add `baseInstall` to [`.cursor/environment.json`](https://docs.grok.com/build/agents-window/cloud-agent/configuration-in-code) | Recommended for most setups. Your setup stays in scripts you can read and review, and it works with [team and organization base configuration](https://docs.grok.com/build/agents-window/cloud-agent/base-configuration). |
| Dockerfile (`build`) | Add `build` to `.cursor/environment.json` ([Docker image](https://docs.grok.com/build/agents-window/cloud-agent/docker-image#set-up-with-a-dockerfile)) | You need a custom OS or pinned toolchain versions. |
| Custom image (`image`) | Add `image` to [`.cursor/environment.json`](https://docs.grok.com/build/agents-window/cloud-agent/configuration-in-code#example-configurations) | You already maintain a prebuilt image. |
| Snapshot (`snapshot`) | Set a snapshot in the environment settings or `.cursor/environment.json`, or ask the setup agent for one | You want a saved disk image as the base, including on a new environment |

To build on the default image with `baseInstall`, don't set `snapshot`, `build`, or `image`. Each of those replaces the default image with your own base.

Whichever base image you choose, Builds follow the same [lifecycle](https://docs.grok.com/build/agents-window/cloud-agent/builds#how-builds-work).

> [!WARNING]
> Base configuration replaces a custom base
>
> If the environment uses a snapshot, Dockerfile, or custom image, [team or organization base configuration](https://docs.grok.com/build/agents-window/cloud-agent/base-configuration) that adds a `baseInstall` drops that base and warns that the environment uses the default image instead.

[]()

[]()

[]()

To build the environment from a Dockerfile, or have Grok Build configure one, see [Docker image](https://docs.grok.com/build/agents-window/cloud-agent/docker-image).

## Set up your environment scripts

These scripts install tools and prepare your repository for every Build. They apply whether the setup agent proposes them or you edit them yourself. You can set them in the [Cloud Agents dashboard](#script-editing) or in [`.cursor/environment.json`](https://docs.grok.com/build/agents-window/cloud-agent/configuration-in-code); both hold the same settings.

### Script fields

[]()

Each environment can set these scripts, listed in the order they run:

| Dashboard field | `environment.json` key | What it does | When it runs | Required |
| :-- | :-- | :-- | :-- | :-- |
| **Base install script** (beta) | `baseInstall` | Long-lived system packages and toolchains | During each full Build, before `install` | No |
| **Install script** | `install` | Idempotent repository bootstrap: dependency installs, codegen, artifact builds | During each Build, after the clone | No |
| **Start script** | `start` | Services that should be up when the agent starts (for example Docker) | Each time an agent starts | No |
| — | `terminals` | App processes the agent should share with you | After `start`, when an agent starts | No |

For the full order, including team and organization base configuration and the clone, see [What runs during a build and an agent start](https://docs.grok.com/build/agents-window/cloud-agent/builds#what-runs-during-a-build-and-an-agent-start).

### Base install script

Use the **Base install script** (`baseInstall`) for long-lived system packages and toolchains that change rarely, such as compilers, language runtimes, and system libraries. It runs from the workspace root during each full Build, after any [team and organization base configuration](https://docs.grok.com/build/agents-window/cloud-agent/base-configuration) and the clone, and before `install`. With [Incremental Builds](https://docs.grok.com/build/agents-window/cloud-agent/builds/incremental), it runs only when a full Build runs; see [When a full build runs](https://docs.grok.com/build/agents-window/cloud-agent/builds/incremental#when-a-full-build-runs).

> [!NOTE]
>
> **Base install script** is rolling out. If you don't see **Base install script** in an environment's settings, your team doesn't have it yet. To request access, contact your Grok Build account representative or email [support@x.ai](mailto:support@x.ai).

[]()

[]()

### Install script

Use the **Install script** (`install`) for every repeatable step that prepares your repository, such as installing dependencies, generating code, compiling artifacts, and warming disk caches. It was previously called the update script.

Grok Build runs it during each Build, after the clone, so the work finishes in the background instead of delaying each agent start. Make it complete: expensive setup belongs here rather than in startup. Commands such as `pnpm install` reuse prepared state and only update changed dependencies.

Install scripts can read [agent metadata](https://docs.grok.com/build/agents-window/cloud-agent/metadata) and mint [OIDC tokens](https://docs.grok.com/build/agents-window/cloud-agent/identity) from the same local socket the agent uses.

> [!WARNING]
> Install script idempotency
>
> Both `baseInstall` and `install` must be idempotent. They may run on previously prepared disk state.

[]()

### Start script and terminals

Use the **Start script** (`start`) and `terminals` for processes that should stay alive while the agent runs, such as Docker, databases, tunnels, and dev servers. Keep them out of `install`: Builds keep disk state only, so running processes, exported shell variables, and in-memory caches don't carry over into an agent run.

Each time an agent starts from a Build, Grok Build runs `start` and then any configured `terminals`. You can skip `start` in many repos. If your environment depends on Docker, add `sudo service docker start` to it. `terminals` are for app code processes, and they run in a `tmux` session shared by you and the agent.

For services an agent only needs for specific tasks, you can [add Cloud-only instructions in `AGENTS.md`](#add-cloud-specific-instructions-to-agentsmd) instead.

[]()

### Script editing

[]()

[]()

Team admins and any member with Cloud Agents access can edit an environment's scripts. If an admin turns on [**Restrict team environment editing to admins**](https://grok.com/dashboard/cloud-agents/security), only admins can edit team environments, and members can still edit their personal environments. Edit the **Base install script**, **Install script**, and **Start script** in the Cloud Agents dashboard. Saving starts a new Build with your changes.

1. Open the environment in the [Cloud Agents dashboard](https://grok.com/dashboard/cloud-agents).
2. Find **Base install script**, **Install script**, or **Start script**.
3. Edit the script, then save.

If a single-repository environment reads its configuration from `.cursor/environment.json`, its dashboard settings are read-only, so you change the scripts by committing the file. See [Configuration in code](https://docs.grok.com/build/agents-window/cloud-agent/configuration-in-code).

[]()

### Build failures

If a Build fails or an agent can't start cleanly, agents keep starting from the last successful Build until a new one succeeds. Open the environment's **Builds** tab to inspect logs, start an agent from the failed Build, or select another successful Build. See [Debug a build](https://docs.grok.com/build/agents-window/cloud-agent/builds#debug-a-build).

## Environment variables and secrets

[]()

[]()

[]()

[]()

[]()

Add API keys, database credentials, and other values the install and agent need in the [Cloud Agents dashboard](https://grok.com/dashboard/cloud-agents/secrets). See [Environment variables and secrets](https://docs.grok.com/build/agents-window/cloud-agent/security-network#environment-variables-and-secrets) for secret types, environment-scoped secrets, sign-in credentials, and AWS IAM roles.

## More setup options

These options apply whichever way you set up the environment.

### Multi-repo environments

Use a multi-repo environment when an agent needs to work across more than one repository. Select multiple repositories when you create the environment. Grok Build clones each selected repo into the environment and reuses it for future agent runs and automations that use the same repo group.

Multi-repo environments are useful when your frontend, backend, infrastructure, or shared libraries live in separate repos. The agent can inspect the full workspace, make coordinated changes, run tests across repos, and open pull requests in the repos it changes.

To see how agents get access to other repos and environments as they work, see [Access Other Repositories](https://docs.grok.com/build/agents-window/cloud-agent/repo-access).

### Repository dependencies

To give agents git access to extra repos without cloning them, list them in `repositoryDependencies` in `.cursor/environment.json`. Grok Build adds them to the agent's git credentials. Your install script or the agent clones the ones it needs.

```json
{
  "repositoryDependencies": ["github.com/acme/design-tokens"],
  "install": "[ -d ../design-tokens ] || git clone https://github.com/acme/design-tokens.git ../design-tokens; pnpm install"
}
```

Grok Build adds an entry only when:

* It's on the same host as the environment's main repo, such as `github.com`.
* On GitHub, it has the same owner as that repo, and you can push to it.

Other entries are skipped without an error, so cloning them later fails. Anyone who can edit the file can add repos to every agent's git credentials, so review changes to it like CI configuration.

### Resource limits

Each cloud agent runs on a default VM profile with limited memory and CPU. If you are on an Enterprise plan and your repo needs more resources, contact support to increase limits for your workspace.

Self-serve custom resource configuration is coming soon.

### Running Docker

Cloud agents support Docker workflows, which suit full-stack repos that run many services. To build the environment itself from a Dockerfile, see [Docker image](https://docs.grok.com/build/agents-window/cloud-agent/docker-image).

For simple setups, installing Docker is often enough. Commands like `docker run hello-world` usually work once Docker is installed and the daemon is running. Start the daemon in the environment's `start` script, for example `sudo service docker start`, so it's up each time an agent starts.

Docker has edge cases in Cloud Agents because it runs inside another container layer. For more complex setups, use `fuse-overlayfs`, `iptables-legacy`, and make sure your cloud agent user can run Docker.

**Recommended Dockerfile for complex Docker setups**

```text
########################################################
# DOCKER INSTALLATION
########################################################

# Install Docker
RUN install -m 0755 -d /etc/apt/keyrings && \
    curl --retry 3 --retry-delay 5 -fsSL https://download.docker.com/linux/ubuntu/gpg | gpg --dearmor -o /etc/apt/keyrings/docker.gpg && \
    chmod a+r /etc/apt/keyrings/docker.gpg && \
    echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu \
    $(. /etc/os-release && echo "$VERSION_CODENAME") stable" | tee /etc/apt/sources.list.d/docker.list > /dev/null && \
    apt-get update && \
    apt-get install -y \
    docker-ce=5:28.5.2-1~ubuntu.24.04~noble \
    docker-ce-cli=5:28.5.2-1~ubuntu.24.04~noble \
    containerd.io \
    docker-buildx-plugin \
    docker-compose-plugin \
    && rm -rf /var/lib/apt/lists/*

RUN apt-get update && apt-get install -y fuse-overlayfs && rm -rf /var/lib/apt/lists/*
RUN mkdir -p /etc/docker && \
    printf '%s\n' '{' \
    '  "storage-driver": "fuse-overlayfs"' \
    '}' > /etc/docker/daemon.json
RUN apt-get update && apt-get install -y iptables && rm -rf /var/lib/apt/lists/*
RUN update-alternatives --set iptables /usr/sbin/iptables-legacy && \
    update-alternatives --set ip6tables /usr/sbin/ip6tables-legacy

########################################################
# CONFIG UBUNTU USER
########################################################

# ensure no password authentication
RUN echo 'PasswordAuthentication no\nChallengeResponseAuthentication no\nUsePAM no' > /etc/ssh/sshd_config.d/disable_password_auth.conf

# Create non-root user (only if it doesn't exist)
RUN id -u ubuntu &>/dev/null || useradd -m -s /bin/bash ubuntu
# Create docker group if it doesn't exist and add ubuntu user to it
RUN groupadd -f docker && usermod -aG docker ubuntu
RUN usermod -aG sudo ubuntu
# Configure passwordless sudo for ubuntu user
RUN echo "ubuntu ALL=(ALL) NOPASSWD:ALL" > /etc/sudoers.d/ubuntu
# Set a password for ubuntu user
RUN echo "ubuntu:ubuntu" | chpasswd
```

### Private networks

[]()

[]()

To reach services in a VPC or intranet through Tailscale or Cloudflare Tunnel, see [VPN configuration](https://docs.grok.com/build/agents-window/cloud-agent/vpn).

### Add cloud-specific instructions to `AGENTS.md`

Cloud agents read `AGENTS.md` files. Add a dedicated section for Cloud-only setup and testing instructions, with a title such as `Cursor Cloud specific instructions`.

If this section gets large, reference other files that can contain detailed instructions for specific tasks.

See the [AGENTS.md docs](https://docs.grok.com/build/agents-window/rules#agentsmd) for more information.

## Start from scratch

You can start a cloud agent without a repository or a connected source control provider. Select **Start from scratch** in the repository picker in [the Grok Build web app](https://cursor.com/agents) or in the [Agents Window](https://docs.grok.com/build/agents-window/agent/agents-window), then send your prompt. Grok Build creates a draft [Origin](https://docs.grok.com/build/agents-window/origin) repository for the agent in the background, and the agent works in it from the first turn.

> [!NOTE]
>
> Start from scratch needs a plan that includes Cloud Agents and Origin (not Free or Plus). If your team hasn't set up Origin yet, Grok Build points you to [Origin setup](https://docs.grok.com/build/agents-window/origin#enable-origin) first. If an admin has turned Origin off for your team, the agent starts without a repository.

### Save the work to a repository

When the agent's work is where you want it, select **Create repo** above the agent input. Pick one of the suggested names, or choose **Other** and type your own. Names can use letters, digits, hyphens, and underscores, up to 100 characters. On a team, choose who can see the code: **Private** (only you) or **Internal** (anyone on your team can view and edit). Then select **Create Origin repo**.

Grok Build publishes the draft repository under that name, so the agent's work comes with it. The repository appears in [Origin on the web](https://cursor.com/codebase), where you can [browse it](https://docs.grok.com/build/agents-window/origin/browse), [clone it](https://docs.grok.com/build/agents-window/origin/git), and change its [visibility](https://docs.grok.com/build/agents-window/origin/settings#access).

### Preview the running app

Grok Build forwards ports from the agent's environment to your machine, so you can open the app the agent is building while it runs. In the [Agents Window](https://docs.grok.com/build/agents-window/agent/agents-window), open the **Forwarded Ports** menu in the editor panel. Ports that processes in the agent's environment listen on appear under **Detected**. Turn on **Auto-Forward Ports** to forward them automatically, or enter a port number to forward one yourself. Select **Open in internal browser** on a forwarded port to preview the app, and use [Design Mode](https://docs.grok.com/build/agents-window/agent/design-mode) to point at elements and direct the agent from the page.

### Publish to a live URL

Once the repository exists, connect a Vercel account and, in the [Agents Window](https://docs.grok.com/build/agents-window/agent/agents-window), select **Publish** above the agent input. If you haven't added the Vercel plugin yet, Grok Build offers **Add Vercel** first. The agent links the repository to a Vercel project, deploys the default branch, and replies with the deployment URL. Later commits to the default branch deploy on their own.

> [!NOTE]
>
> Publishing requires a Vercel account. If you're on a Grok Build team, deploy to a Vercel team on a plan above Hobby.
