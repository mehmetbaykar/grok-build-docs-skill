#!/usr/bin/env python3
"""Mirror the Grok Build documentation into the grok-build-docs skill.

Product-specific settings only; the shared engine lives in docs_mirror.py.
"""

from __future__ import annotations

import re

from docs_mirror import Page, Product, Section, apply_outside_fences, run

BASE_URL = "https://docs.grok.com"

SITEMAP_FOOTER = re.compile(r"\n+---\s*\n+##\s*Sitemap\s*\n+\[[^\]]*\]\([^)]*llms\.txt\)\s*$")
MEDIA_PLACEHOLDER = re.compile(r"^[ \t]*\[Media\](?:\([^)]*\))?[ \t]*\n?", re.MULTILINE)


def clean(page: Page, content: str) -> str:
    """Drop the docs-wide sitemap footer and media placeholders."""

    content = SITEMAP_FOOTER.sub("\n", content)
    return apply_outside_fences(content, lambda text: MEDIA_PLACEHOLDER.sub("", text))


PRODUCT = Product(
    name="Grok Build",
    skill="grok-build-docs",
    repository="mehmetbaykar/grok-build-docs-skill",
    docs_url=f"{BASE_URL}/build",
    base_url=BASE_URL,
    sitemap_urls=(f"{BASE_URL}/sitemap.xml",),
    llms_txt_url=f"{BASE_URL}/llms.txt",
    sections=(
        Section(
            key="agents-window",
            label="Agents Window",
            path_prefix="/build/agents-window",
            fetch="negotiate",
        ),
        Section(
            key="terminal",
            label="Terminal UI and shared pages",
            path_prefix="/build",
            fetch="negotiate",
            root_filename="grok-build",
        ),
    ),
    # Enterprise administration remains outside this mirror.
    excluded_prefixes=(
        "/build/agents-window/account/enterprise/",
        "/build/agents-window/enterprise/",
    ),
    excluded_paths=(
        "/build/agents-window/account/enterprise",
        "/build/agents-window/enterprise",
    ),
    clean=clean,
)


if __name__ == "__main__":
    raise SystemExit(run(PRODUCT))
