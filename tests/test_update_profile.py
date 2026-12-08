"""Unit tests for the profile README updater (pure functions, no network)."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))

from update_profile import Repo, Stats, recent, render_card, render_recent, replace_block  # noqa: E402


@pytest.fixture
def repos() -> list[Repo]:
    return [
        Repo("old", "Old thing", "https://x/old", 0, "2025-01-01T00:00:00Z", "Python"),
        Repo("new", "New thing", "https://x/new", 5, "2026-12-01T00:00:00Z", "Rust"),
        Repo("nodesc", "", "https://x/nodesc", 0, "2026-12-05T00:00:00Z", "Python"),
        Repo("ClementWalter", "Profile", "https://x/p", 0, "2026-12-06T00:00:00Z", ""),
    ]


def test_recent_orders_by_push_date_and_drops_undescribed_and_skipped(repos):
    assert [r.name for r in recent(repos, 5)] == ["new", "old"]


def test_recent_truncates_to_n(repos):
    assert len(recent(repos, 1)) == 1


def test_render_recent_shows_stars_only_when_nonzero(repos):
    assert render_recent([repos[1]]) == (
        "- [**new**](https://x/new) — New thing <sub>Dec 01 · ★5</sub>"
    )


def test_replace_block_keeps_markers_and_surroundings():
    readme = "a\n<!-- RECENT:START -->\nold\n<!-- RECENT:END -->\nb"
    assert replace_block(readme, "fresh") == (
        "a\n<!-- RECENT:START -->\nfresh\n<!-- RECENT:END -->\nb"
    )


def test_replace_block_rejects_readme_without_markers():
    with pytest.raises(ValueError):
        replace_block("no markers here", "x")


def test_render_card_formats_large_numbers_with_separators():
    card = render_card(Stats(1234, 1, 1, 1, 1), dark=False)
    assert ">1,234<" in card


@pytest.mark.parametrize(("dark", "colour"), [(False, "#1f2328"), (True, "#e6edf3")])
def test_render_card_uses_palette_for_theme(dark, colour):
    assert colour in render_card(Stats(0, 0, 0, 0, 0), dark=dark)
