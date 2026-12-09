# Grok Build Docs Skill

An unofficial mirror of the [Grok Build documentation](https://docs.grok.com/build), packaged as an [Agent Skill](https://agentskills.io) so coding agents read the docs locally instead of searching the web. A GitHub Action refreshes the mirror every 3 hours.

The skill lives in `skills/grok-build-docs/`. The repository is also a plugin, `grok-build-docs`, for Claude Code, Codex, and Grok Build.

## Install

| Agent | Install |
| --- | --- |
| Any agent that reads Agent Skills | `npx skills add mehmetbaykar/grok-build-docs-skill` |
| Claude Code | `/plugin marketplace add mehmetbaykar/grok-build-docs-skill`, then `/plugin install grok-build-docs@grok-build-docs-skill` |
| Codex | `codex plugin marketplace add mehmetbaykar/grok-build-docs-skill`, then `codex plugin add grok-build-docs@grok-build-docs-skill` |
| Grok Build | In **Customize**, choose **From GitHub Repository** and enter `https://github.com/mehmetbaykar/grok-build-docs-skill`, then install `grok-build-docs` |

## Use

Ask a Grok Build question and the agent picks up the skill on its own, or call it with a topic:

- Grok Build and Claude Code: `/grok-build-docs hooks` (as a Claude Code plugin, also `/grok-build-docs:grok-build-docs hooks`)
- Codex: `$grok-build-docs hooks`

With no topic, the skill shows what the mirror covers. [`skills/grok-build-docs/SKILL.md`](skills/grok-build-docs/SKILL.md) holds the instructions the agent follows.

## Update

The mirror refreshes automatically. To update your installed copy:

| Install type | Update |
| --- | --- |
| `npx skills` | `npx skills update grok-build-docs` |
| Claude Code plugin | `claude plugin marketplace update grok-build-docs-skill`, then `claude plugin update grok-build-docs@grok-build-docs-skill` |
| Codex plugin | Update the marketplace in the Codex plugin manager, then update the plugin |
| Grok Build plugin | Import the repository again from **Customize**; team marketplaces can turn on **Enable Auto Refresh** |

## What the mirror covers

The fetcher reads https://docs.grok.com/sitemap.xml and https://docs.grok.com/llms.txt and merges the lists. It mirrors the Grok Build documentation under `/build`:

- **Agents Window** under `/build/agents-window`: the editor documentation. File names drop the `/build/agents-window` prefix, so `/build/agents-window/agent/overview` becomes `agent__overview.md`.
- **Terminal UI and shared pages** under `/build`: the terminal and product overview documentation. File names drop the `/build` prefix, so `/build/features/hooks` becomes `features__hooks.md`.

Enterprise administration (`/build/agents-window/enterprise`, `/build/agents-window/enterprise/*`, `/build/agents-window/account/enterprise`, and `/build/agents-window/account/enterprise/*`), other SpaceX Super Intelligence documentation such as the Grok API and Grok Bot docs, links to files such as `llms.txt`, and other sites are left out.

[`references/INDEX.md`](skills/grok-build-docs/references/INDEX.md) lists every page by section. [`references/docs_manifest.json`](skills/grok-build-docs/references/docs_manifest.json) records each page's upstream URL, content hash, and `live` or `stale` status.

## Why trust it

- **Fetches upstream Markdown.** docs.grok.com serves the documentation source as Markdown when the request prefers Markdown, so conversion does not depend on a page layout.
- **Never deletes silently.** If a page disappears upstream or fails completely, the run fails rather than publishing a partial mirror.
- **Keeps working offline.** A page that fails while an earlier copy exists keeps that copy and is marked `stale`.
- **Fails on a redesign.** Converted pages must keep a heading and real text, so a docs.grok.com redesign fails the run instead of publishing empty pages.
- **Auditable.** The manifest records each page's hash and status, and the mirror is rebuilt by a public GitHub Actions workflow.

## Develop

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r scripts/requirements-dev.txt
python -m pytest -q
python scripts/fetch_docs.py
```

## Repository layout

```
├── plugin.json                          # Agent Plugins manifest (Codex, Grok Build)
├── .claude-plugin/                      # Claude Code plugin and marketplace
├── .cursor-plugin/                      # Grok Build plugin and marketplace
├── skills/grok-build-docs/
│   ├── SKILL.md                         # What the agent reads
│   └── references/                      # The mirrored pages
├── scripts/
│   ├── docs_mirror.py                   # Shared mirror engine
│   └── fetch_docs.py                    # Grok Build settings
├── tests/
│   ├── test_docs_mirror.py              # Shared engine tests
│   ├── test_fetch_docs.py               # Grok Build settings tests
│   └── test_repository.py               # Skill, plugin, and mirror checks
└── .github/workflows/update-docs.yml    # Refreshes every 3 hours
```

## Shared maintenance

[`scripts/fetch_docs.py`](scripts/fetch_docs.py) holds the Grok Build settings. Everything else in `scripts/`, `tests/`, and `.github/` is shared, byte for byte, with [claude-code-docs-skill](https://github.com/mehmetbaykar/claude-code-docs-skill) and [codex-docs-skill](https://github.com/mehmetbaykar/codex-docs-skill); `SHARED_FILES` in [`scripts/docs_mirror.py`](scripts/docs_mirror.py) lists the files. Change shared files in all three repositories on branches with the same name: CI's drift check (`python scripts/fetch_docs.py --check-drift`) compares against that branch in the other repositories, or their `main`, and fails while the files differ.

## Troubleshooting

- **Docs look stale:** check the latest run of [Update docs mirror](../../actions/workflows/update-docs.yml).
- **A scheduled refresh failed:** the workflow opens or updates an issue titled "Docs mirror update failures" and closes it after the next successful run.
- **A page shows `stale`:** upstream could not be reached on the last run, so the previous copy is still served.

## Legal

- **Unofficial.** This is an unofficial community project. It is not affiliated with, endorsed by, or sponsored by SpaceX Super Intelligence LLC, xAI, or Anysphere.
- **Documentation.** The mirrored pages belong to their respective owners and are subject to the owners' terms. Every page names its source, and https://docs.grok.com/build is the authoritative version.
- **Trademarks.** Grok and Grok Build are trademarks of their respective owners. They are used here only to name the product the documentation describes.
- **License.** The MIT license covers only this repository's own code: the scripts, tests, workflow, and skill instructions. It does not cover the mirrored documentation.
- **Removal requests.** If you represent the documentation owner and want this mirror changed or removed, [open an issue](../../issues) and it will be handled promptly.
