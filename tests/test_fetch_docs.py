"""Offline tests for the Grok Build product settings in fetch_docs.py."""

from __future__ import annotations

import docs_mirror as dm
import pytest
from fetch_docs import PRODUCT


def page_path(url: str) -> str | None:
    return dm.page_path(PRODUCT, url)


@pytest.mark.parametrize(
    "url",
    [
        "https://docs.grok.com/build",
        "https://docs.grok.com/build/overview",
        "https://docs.grok.com/build/agents-window/agent/overview",
        "https://docs.grok.com/build/agents-window/models/grok-4-7",
        "https://docs.grok.com/build/agents-window/account/teams/sso",
        "https://docs.grok.com/build/features/hooks",
        "https://docs.grok.com/build/cli/reference",
        "https://docs.grok.com/build/settings/reference",
        "https://docs.grok.com/build/enterprise",
    ],
)
def test_keeps_grok_build_pages(url: str) -> None:
    assert page_path(url) is not None


@pytest.mark.parametrize(
    "url",
    [
        "https://docs.grok.com/developers/overview",
        "https://docs.grok.com/cookbook/examples",
        "https://docs.grok.com/grok-bot/overview",
        "https://docs.grok.com/build/agents-window/enterprise",
        "https://docs.grok.com/build/agents-window/enterprise/admin-api",
        "https://docs.grok.com/build/agents-window/account/enterprise",
        "https://docs.grok.com/build/agents-window/account/enterprise/audit-logs",
        "https://docs.grok.com/build/agents-window/agent/overview?theme=dark",
        "https://docs.grok.com/build/llms.txt",
        "https://example.com/build/agents-window/agent/overview",
        "ftp://docs.grok.com/build/agents-window/agent/overview",
    ],
)
def test_drops_out_of_scope_pages(url: str) -> None:
    assert page_path(url) is None


@pytest.mark.parametrize(
    ("path", "expected"),
    [
        ("/build", "grok-build.md"),
        ("/build/overview", "overview.md"),
        ("/build/features/hooks", "features__hooks.md"),
        ("/build/cli/reference", "cli__reference.md"),
        ("/build/agents-window/agent/overview", "agent__overview.md"),
        ("/build/agents-window/models/grok-4-7", "models__grok-4-7.md"),
    ],
)
def test_filename_for(path: str, expected: str) -> None:
    section = dm.section_for(PRODUCT, path)
    assert section is not None
    assert dm.filename_for(section, path) == expected


def test_title_from_terminal_path() -> None:
    section = dm.section_for(PRODUCT, "/build/features/hooks")
    assert section is not None
    assert dm.title_from_path(section, "/build/features/hooks") == "Features Hooks"


def test_clean_removes_footer_and_media_placeholder() -> None:
    page = dm.pages_from_paths(PRODUCT, {"/build"})[0]
    dirty = "# Page\n\nContent.\n\n[Media](/video.mp4)\n\nVisible.\n\n---\n\n## Sitemap\n\n[Overview](/llms.txt)\n"
    assert PRODUCT.clean is not None
    cleaned = PRODUCT.clean(page, dirty)
    assert "[Media]" not in cleaned
    assert "## Sitemap" not in cleaned
    assert cleaned.startswith("# Page")
    assert cleaned.rstrip().endswith("Visible.")


def test_clean_keeps_media_markers_inside_code() -> None:
    page = dm.pages_from_paths(PRODUCT, {"/build"})[0]
    raw = "# Page\n\n```bash\n[Media](/video.mp4)\n```\n"
    assert PRODUCT.clean is not None
    assert "[Media](/video.mp4)" in PRODUCT.clean(page, raw)
