#!/usr/bin/env python3
"""Generate an animated GitHub Dark SVG dashboard of open-source PR contributions."""

from __future__ import annotations

import html
import json
import math
import os
import sys
import urllib.error
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

USERNAME = os.environ.get("GITHUB_USERNAME", "pratik-naik003")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUTPUT_PATH = Path(os.environ.get("OUTPUT_SVG", "assets/oss-contributions.svg"))
GRAPHQL_URL = "https://api.github.com/graphql"

SEARCH_QUERY = """
query($q: String!, $cursor: String) {
  search(query: $q, type: ISSUE, first: 100, after: $cursor) {
    issueCount
    pageInfo {
      hasNextPage
      endCursor
    }
    nodes {
      ... on PullRequest {
        repository {
          nameWithOwner
        }
      }
    }
  }
}
"""


def graphql_request(query: str, variables: dict) -> dict:
    if not TOKEN:
        raise RuntimeError("GITHUB_TOKEN environment variable is required")
    payload = json.dumps({"query": query, "variables": variables}).encode("utf-8")
    req = urllib.request.Request(
        GRAPHQL_URL,
        data=payload,
        headers={
            "Authorization": f"bearer {TOKEN}",
            "Content-Type": "application/json",
            "User-Agent": f"{USERNAME}-pr-stats-generator",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"GitHub API HTTP {exc.code}: {body}") from exc

    if "errors" in data:
        raise RuntimeError(f"GitHub GraphQL error: {data['errors']}")
    return data["data"]


def fetch_pr_counts(search_filter: str) -> tuple[int, Counter[str]]:
    counts: Counter[str] = Counter()
    cursor: str | None = None
    total = 0

    while True:
        data = graphql_request(SEARCH_QUERY, {"q": search_filter, "cursor": cursor})
        search = data["search"]
        total = search["issueCount"]
        for node in search["nodes"]:
            repo = (node or {}).get("repository", {}).get("nameWithOwner")
            if repo:
                counts[repo] += 1
        page_info = search["pageInfo"]
        if not page_info["hasNextPage"]:
            break
        cursor = page_info["endCursor"]

    return total, counts


def truncate_text(text: str, max_len: int) -> str:
    if len(text) <= max_len:
        return text
    return text[: max_len - 1] + "…"


def render_svg(
    username: str,
    total_merged: int,
    total_open: int,
    merged_by_repo: Counter[str],
    open_by_repo: Counter[str],
) -> str:
    repos = sorted(merged_by_repo.items(), key=lambda kv: (-kv[1], kv[0].lower()))
    repo_count = len(repos)
    max_merged = max((cnt for _, cnt in repos), default=1)
    open_repos_count = len(open_by_repo)

    width = 860
    pad_x = 28
    col_gap = 20
    cols = 2
    col_w = (width - pad_x * 2 - col_gap) // cols  # 392px each

    header_h = 68
    kpi_y = 74
    kpi_h = 74
    section_title_y = 178
    grid_start_y = 194
    row_h = 56
    row_gap = 10

    num_rows = max(1, math.ceil(repo_count / cols))
    grid_h = num_rows * row_h + max(0, num_rows - 1) * row_gap
    footer_y = grid_start_y + grid_h + 26
    height = footer_y + 22

    updated_str = datetime.now(timezone.utc).strftime("%Y-%m-%d UTC")

    # Build KPI cards (3 equal columns)
    kpi_gap = 14
    kpi_w = (width - pad_x * 2 - kpi_gap * 2) // 3  # 258px each
    kpi_x0 = pad_x
    kpi_x1 = pad_x + kpi_w + kpi_gap
    kpi_x2 = pad_x + (kpi_w + kpi_gap) * 2

    # Build repository cards
    repo_cards: list[str] = []
    bar_max_w = col_w - 28  # inner padding 14px left/right

    for idx, (full_name, merged_cnt) in enumerate(repos):
        col = idx % cols
        row = idx // cols
        x = pad_x + col * (col_w + col_gap)
        y = grid_start_y + row * (row_h + row_gap)
        delay_ms = 120 + idx * 45

        open_cnt = open_by_repo.get(full_name, 0)
        if "/" in full_name:
            owner, name = full_name.split("/", 1)
        else:
            owner, name = "", full_name

        # Leave room for badges on the right
        max_chars = 26 if open_cnt > 0 else 33
        display_full = truncate_text(full_name, max_chars)
        if "/" in display_full and owner:
            d_owner, d_name = display_full.split("/", 1)
            repo_label = (
                f'<tspan fill="#8b949e">{html.escape(d_owner)}/</tspan>'
                f'<tspan fill="#e6edf3" font-weight="600">{html.escape(d_name)}</tspan>'
            )
        else:
            repo_label = f'<tspan fill="#e6edf3" font-weight="600">{html.escape(display_full)}</tspan>'

        ratio = merged_cnt / max_merged if max_merged > 0 else 0
        bar_w = max(14, int(round(bar_max_w * ratio)))

        # Merged count pill
        merged_text = f"{merged_cnt} merged"
        merged_pill_w = max(62, len(merged_text) * 6 + 16)
        merged_pill_x = x + col_w - 14 - merged_pill_w

        open_badge_svg = ""
        if open_cnt > 0:
            open_text = f"+{open_cnt} open"
            open_pill_w = max(50, len(open_text) * 6 + 14)
            open_pill_x = merged_pill_x - open_pill_w - 6
            open_badge_svg = (
                f'<rect x="{open_pill_x}" y="{y + 10}" width="{open_pill_w}" height="18" rx="9" '
                f'fill="#238636" fill-opacity="0.18" stroke="#3fb950" stroke-opacity="0.45" stroke-width="1"/>'
                f'<text x="{open_pill_x + open_pill_w / 2:.1f}" y="{y + 22.5}" text-anchor="middle" '
                f'class="badge-open">{html.escape(open_text)}</text>'
            )

        card = f"""
  <g class="repo-card" style="animation-delay: {delay_ms}ms">
    <rect x="{x}" y="{y}" width="{col_w}" height="{row_h}" rx="10" fill="#161b22" stroke="#30363d" stroke-width="1"/>
    <text x="{x + 14}" y="{y + 23}" class="repo-name">{repo_label}</text>
    {open_badge_svg}
    <rect x="{merged_pill_x}" y="{y + 10}" width="{merged_pill_w}" height="18" rx="9" fill="#8957e5" fill-opacity="0.2" stroke="#a371f7" stroke-opacity="0.5" stroke-width="1"/>
    <text x="{merged_pill_x + merged_pill_w / 2:.1f}" y="{y + 22.5}" text-anchor="middle" class="badge-merged">{html.escape(merged_text)}</text>
    <rect x="{x + 14}" y="{y + 37}" width="{bar_max_w}" height="7" rx="3.5" fill="#21262d"/>
    <g transform="translate({x + 14}, {y + 37})">
      <rect class="bar-fill" style="animation-delay: {delay_ms + 120}ms" x="0" y="0" width="{bar_w}" height="7" rx="3.5" fill="url(#barGrad)"/>
    </g>
  </g>"""
        repo_cards.append(card)

    repo_cards_svg = "\n".join(repo_cards)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="Open Source Contributions for {html.escape(username)}">
  <defs>
    <linearGradient id="topAccent" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#8957e5"/>
      <stop offset="50%" stop-color="#58a6ff"/>
      <stop offset="100%" stop-color="#3fb950"/>
    </linearGradient>
    <linearGradient id="barGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#8957e5"/>
      <stop offset="60%" stop-color="#a371f7"/>
      <stop offset="100%" stop-color="#58a6ff"/>
    </linearGradient>
    <linearGradient id="shimmerGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0"/>
      <stop offset="50%" stop-color="#ffffff" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="cardClip">
      <rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="14"/>
    </clipPath>
  </defs>

  <style>
    .title {{ font: 700 18px -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; fill: #f0f6fc; }}
    .subtitle {{ font: 400 12px -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; fill: #8b949e; }}
    .section-hdr {{ font: 600 12px -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; fill: #8b949e; letter-spacing: 0.6px; }}
    .kpi-label {{ font: 500 12px -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; fill: #8b949e; }}
    .kpi-val {{ font: 700 26px -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
    .repo-name {{ font: 400 12.5px -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
    .badge-merged {{ font: 600 10.5px -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; fill: #d2a8ff; }}
    .badge-open {{ font: 600 10.5px -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; fill: #56d364; }}
    .footer {{ font: 400 11px -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; fill: #6e7681; }}

    @keyframes fadeUp {{
      from {{ opacity: 0; transform: translateY(6px); }}
      to {{ opacity: 1; transform: translateY(0); }}
    }}
    @keyframes growBar {{
      from {{ transform: scaleX(0); }}
      to {{ transform: scaleX(1); }}
    }}
    @keyframes pulseRing {{
      0% {{ opacity: 0.75; transform: scale(1); }}
      70% {{ opacity: 0; transform: scale(2.2); }}
      100% {{ opacity: 0; transform: scale(2.2); }}
    }}
    @keyframes sweep {{
      0% {{ transform: translateX(-220px); }}
      100% {{ transform: translateX({width + 220}px); }}
    }}

    .kpi-card {{ opacity: 0; animation: fadeUp 0.55s ease-out forwards; }}
    .repo-card {{ opacity: 0; animation: fadeUp 0.5s ease-out forwards; }}
    .bar-fill {{ transform: scaleX(0); transform-origin: 0 0; animation: growBar 0.85s cubic-bezier(0.22, 1, 0.36, 1) forwards; }}
    .pulse-ring {{ transform-box: fill-box; transform-origin: center; animation: pulseRing 2.2s ease-out infinite; }}
    .accent-sweep {{ animation: sweep 4.5s ease-in-out infinite; }}
  </style>

  <!-- Outer Card -->
  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="14" fill="#0d1117" stroke="#30363d" stroke-width="1"/>

  <!-- Top Accent Line with subtle shimmer -->
  <g clip-path="url(#cardClip)">
    <rect x="0" y="0" width="{width}" height="3" fill="url(#topAccent)"/>
    <rect class="accent-sweep" x="0" y="0" width="180" height="3" fill="url(#shimmerGrad)"/>
  </g>

  <!-- Header -->
  <g>
    <!-- Git Merge Icon -->
    <g transform="translate({pad_x}, 24)" fill="none" stroke="#a371f7" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
      <circle cx="5" cy="4.5" r="2.5"/>
      <circle cx="5" cy="17.5" r="2.5"/>
      <circle cx="16" cy="14.5" r="2.5"/>
      <path d="M5 7v8"/>
      <path d="M5 7c0 4 3 7.5 8.5 7.5"/>
    </g>
    <text x="{pad_x + 28}" y="40" class="title">Open Source PR Contributions</text>
    <text x="{pad_x + 28}" y="56" class="subtitle">@{html.escape(username)} · Live stats across external repositories</text>

    <!-- Live badge -->
    <circle cx="{width - pad_x - 148}" cy="35" r="4" fill="#3fb950" class="pulse-ring"/>
    <circle cx="{width - pad_x - 148}" cy="35" r="3.5" fill="#3fb950"/>
    <text x="{width - pad_x}" y="39" text-anchor="end" class="subtitle">Updated {updated_str}</text>
  </g>

  <!-- KPI Row -->
  <g class="kpi-card" style="animation-delay: 40ms">
    <rect x="{kpi_x0}" y="{kpi_y}" width="{kpi_w}" height="{kpi_h}" rx="10" fill="#161b22" stroke="#30363d" stroke-width="1"/>
    <rect x="{kpi_x0}" y="{kpi_y}" width="4" height="{kpi_h}" rx="2" fill="#a371f7"/>
    <text x="{kpi_x0 + 18}" y="{kpi_y + 24}" class="kpi-label">TOTAL MERGED PRs</text>
    <text x="{kpi_x0 + 18}" y="{kpi_y + 56}" class="kpi-val" fill="#d2a8ff">{total_merged}</text>
  </g>

  <g class="kpi-card" style="animation-delay: 100ms">
    <rect x="{kpi_x1}" y="{kpi_y}" width="{kpi_w}" height="{kpi_h}" rx="10" fill="#161b22" stroke="#30363d" stroke-width="1"/>
    <rect x="{kpi_x1}" y="{kpi_y}" width="4" height="{kpi_h}" rx="2" fill="#3fb950"/>
    <text x="{kpi_x1 + 18}" y="{kpi_y + 24}" class="kpi-label">CURRENTLY OPEN PRs</text>
    <text x="{kpi_x1 + 18}" y="{kpi_y + 56}" class="kpi-val" fill="#56d364">{total_open}</text>
  </g>

  <g class="kpi-card" style="animation-delay: 160ms">
    <rect x="{kpi_x2}" y="{kpi_y}" width="{kpi_w}" height="{kpi_h}" rx="10" fill="#161b22" stroke="#30363d" stroke-width="1"/>
    <rect x="{kpi_x2}" y="{kpi_y}" width="4" height="{kpi_h}" rx="2" fill="#58a6ff"/>
    <text x="{kpi_x2 + 18}" y="{kpi_y + 24}" class="kpi-label">REPOSITORIES (MERGED)</text>
    <text x="{kpi_x2 + 18}" y="{kpi_y + 56}" class="kpi-val" fill="#79c0ff">{repo_count}</text>
  </g>

  <!-- Repo Breakdown Title -->
  <text x="{pad_x}" y="{section_title_y}" class="section-hdr">MERGED PRs BY REPOSITORY</text>
  <line x1="{pad_x + 178}" y1="{section_title_y - 4}" x2="{width - pad_x}" y2="{section_title_y - 4}" stroke="#21262d" stroke-width="1"/>

  <!-- Repository Cards Grid -->
{repo_cards_svg}

  <!-- Footer -->
  <text x="{pad_x}" y="{footer_y}" class="footer">Auto-updated via GitHub Actions · {total_open} open PRs active across {open_repos_count} repositories</text>
</svg>
"""
    return svg


def main() -> int:
    merged_q = f"author:{USERNAME} is:pr is:merged -user:{USERNAME}"
    open_q = f"author:{USERNAME} is:pr is:open -user:{USERNAME}"

    total_merged, merged_by_repo = fetch_pr_counts(merged_q)
    total_open, open_by_repo = fetch_pr_counts(open_q)

    svg = render_svg(USERNAME, total_merged, total_open, merged_by_repo, open_by_repo)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(svg, encoding="utf-8")

    print(
        f"Generated {OUTPUT_PATH}: {total_merged} merged PRs across "
        f"{len(merged_by_repo)} repos, {total_open} open PRs across {len(open_by_repo)} repos."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
