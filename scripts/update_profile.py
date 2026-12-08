#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Refresh the dynamic parts of the GitHub profile README.

Reads public data from the GitHub API and rewrites:

- the block between ``<!-- RECENT:START -->`` and ``<!-- RECENT:END -->`` in
  README.md with the most recently pushed public, non-fork repos;
- ``assets/stats-light.svg`` and ``assets/stats-dark.svg``, a self-hosted
  stats card (no third-party renderer to go down or rate-limit).

Uses only the standard library so the scheduled Action needs no install step.
Authenticates with ``GITHUB_TOKEN`` when set (higher rate limit, GraphQL).
"""

from __future__ import annotations

import argparse
import json
import logging
import os
import re
import urllib.request
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from xml.sax.saxutils import escape

log = logging.getLogger("update_profile")

API = "https://api.github.com"
START, END = "<!-- RECENT:START -->", "<!-- RECENT:END -->"
# The profile repo itself and its stubs are noise in a "recently shipped" list.
SKIP = {"ClementWalter", "claude-extensions"}


@dataclass(frozen=True)
class Repo:
    """The fields of a public repo the README shows."""

    name: str
    description: str
    url: str
    stars: int
    pushed_at: str
    language: str


@dataclass(frozen=True)
class Stats:
    """Headline numbers for the stats card."""

    stars: int
    repos: int
    followers: int
    commits_year: int
    prs_year: int


def _request(url: str, token: str | None, body: dict | None = None) -> object:
    """GET (or POST JSON) a GitHub API URL and decode the JSON response."""
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", "profile-readme-updater")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def fetch_repos(user: str, token: str | None) -> list[Repo]:
    """All public, non-fork, non-archived repos of ``user``."""
    repos: list[Repo] = []
    page = 1
    while True:
        batch = _request(
            f"{API}/users/{user}/repos?per_page=100&page={page}&type=owner",
            token,
        )
        if not batch:
            break
        repos += [
            Repo(
                name=r["name"],
                description=(r.get("description") or "").strip(),
                url=r["html_url"],
                stars=r["stargazers_count"],
                pushed_at=r["pushed_at"],
                language=r.get("language") or "",
            )
            for r in batch
            if not r["fork"] and not r["archived"] and not r["private"]
        ]
        page += 1
    log.info("fetched %d repos", len(repos))
    return repos


def fetch_contributions(user: str, token: str | None) -> tuple[int, int]:
    """Commit and PR counts over the last year; GraphQL needs a token."""
    if not token:
        log.warning("no GITHUB_TOKEN, contribution counts set to 0")
        return 0, 0
    query = (
        '{user(login:"%s"){contributionsCollection{'
        "totalCommitContributions totalPullRequestContributions}}}" % user
    )
    res = _request(f"{API}/graphql", token, {"query": query})
    cc = res["data"]["user"]["contributionsCollection"]
    return cc["totalCommitContributions"], cc["totalPullRequestContributions"]


def recent(repos: list[Repo], n: int) -> list[Repo]:
    """The ``n`` most recently pushed repos that carry a description."""
    keep = [r for r in repos if r.name not in SKIP and r.description]
    return sorted(keep, key=lambda r: r.pushed_at, reverse=True)[:n]


def render_recent(repos: list[Repo]) -> str:
    """Markdown list for the RECENT block."""
    lines = []
    for r in repos:
        day = datetime.fromisoformat(r.pushed_at.replace("Z", "+00:00"))
        star = f" · ★{r.stars}" if r.stars else ""
        lines.append(
            f"- [**{r.name}**]({r.url}) — {r.description} "
            f"<sub>{day:%b %d}{star}</sub>"
        )
    return "\n".join(lines)


def replace_block(readme: str, content: str) -> str:
    """Swap the text between the RECENT markers, keeping the markers."""
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    if not pattern.search(readme):
        raise ValueError("RECENT markers not found in README")
    return pattern.sub(lambda _: f"{START}\n{content}\n{END}", readme)


def render_card(stats: Stats, dark: bool) -> str:
    """A 420x150 SVG stats card in GitHub's own light or dark palette."""
    fg, muted, accent = (
        ("#e6edf3", "#8b949e", "#58a6ff") if dark else ("#1f2328", "#59636e", "#0969da")
    )
    cells = [
        ("Stars earned", stats.stars),
        ("Public repos", stats.repos),
        ("Followers", stats.followers),
        ("Commits, last 12 mo", stats.commits_year),
        ("PRs, last 12 mo", stats.prs_year),
    ]
    items = []
    for i, (label, value) in enumerate(cells):
        x = 20 + (i % 3) * 135
        y = 62 + (i // 3) * 52
        items.append(
            f'<text x="{x}" y="{y}" class="v">{value:,}</text>'
            f'<text x="{x}" y="{y + 18}" class="l">{escape(label)}</text>'
        )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="420" height="150" '
        'viewBox="0 0 420 150" role="img" aria-label="GitHub stats">'
        "<style>"
        f".t{{font:600 14px ui-monospace,SFMono-Regular,Menlo,monospace;fill:{accent}}}"
        f".v{{font:700 22px -apple-system,Segoe UI,Helvetica,Arial,sans-serif;fill:{fg}}}"
        f".l{{font:12px -apple-system,Segoe UI,Helvetica,Arial,sans-serif;fill:{muted}}}"
        "</style>"
        '<text x="20" y="28" class="t">$ gh stats --me</text>'
        + "".join(items)
        + "</svg>\n"
    )


def main() -> None:
    """CLI entry point."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--user", default="ClementWalter")
    parser.add_argument("--root", type=Path, default=Path(__file__).parents[1])
    parser.add_argument("-n", type=int, default=6, help="repos in the list")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")

    token = os.environ.get("GITHUB_TOKEN")
    repos = fetch_repos(args.user, token)
    user = _request(f"{API}/users/{args.user}", token)
    commits, prs = fetch_contributions(args.user, token)
    stats = Stats(
        stars=sum(r.stars for r in repos),
        repos=user["public_repos"],
        followers=user["followers"],
        commits_year=commits,
        prs_year=prs,
    )

    readme = args.root / "README.md"
    readme.write_text(replace_block(readme.read_text(), render_recent(recent(repos, args.n))))
    for dark in (False, True):
        out = args.root / "assets" / f"stats-{'dark' if dark else 'light'}.svg"
        out.write_text(render_card(stats, dark))
    log.info("updated README and stats cards: %s", stats)


if __name__ == "__main__":
    main()
