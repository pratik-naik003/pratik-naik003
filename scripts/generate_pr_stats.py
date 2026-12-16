#!/usr/bin/env python3
"""Generate a minimal monochrome black-and-white animated SVG of open-source PR contributions."""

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
    col_gap = 18
    cols = 2
    col_w = (width - pad_x * 2 - col_gap) // cols  # 393px each

    kpi_y = 74
    kpi_h = 72
    section_title_y = 176
    grid_start_y = 192
    row_h = 54
    row_gap = 10

    num_rows = max(1, math.ceil(repo_count / cols))
    grid_h = num_rows * row_h + max(0, num_rows - 1) * row_gap
    footer_y = grid_start_y + grid_h + 26
    height = footer_y + 24

    updated_str = datetime.now(timezone.utc).strftime("%Y-%m-%d UTC")

    # 3 equal monochrome KPI cards
    kpi_gap = 14
    kpi_w = (width - pad_x * 2 - kpi_gap * 2) // 3  # 258px each
    kpi_x0 = pad_x
    kpi_x1 = pad_x + kpi_w + kpi_gap
    kpi_x2 = pad_x + (kpi_w + kpi_gap) * 2

    repo_cards: list[str] = []
    bar_max_w = col_w - 28

    for idx, (full_name, merged_cnt) in enumerate(repos):
        col = idx % cols
        row = idx // cols
        x = pad_x + col * (col_w + col_gap)
        y = grid_start_y + row * (row_h + row_gap)
        delay_ms = 100 + idx * 40

        open_cnt = open_by_repo.get(full_name, 0)
        owner = full_name.split("/", 1)[0] if "/" in full_name else ""

        max_chars = 25 if open_cnt > 0 else 33
        display_full = truncate_text(full_name, max_chars)
        if "/" in display_full and owner:
            d_owner, d_name = display_full.split("/", 1)
            repo_label = (
                f'<tspan fill="#737373">{html.escape(d_owner)}/</tspan>'
                f'<tspan fill="#fafafa" font-weight="600">{html.escape(d_name)}</tspan>'
            )
        else:
            repo_label = f'<tspan fill="#fafafa" font-weight="600">{html.escape(display_full)}</tspan>'

        ratio = merged_cnt / max_merged if max_merged > 0 else 0
        bar_w = max(10, int(round(bar_max_w * ratio)))

        merged_text = f"{merged_cnt} merged"
        merged_pill_w = max(62, len(merged_text) * 6 + 16)
        merged_pill_x = x + col_w - 14 - merged_pill_w

        open_badge_svg = ""
        if open_cnt > 0:
            open_text = f"+{open_cnt} open"
            open_pill_w = max(50, len(open_text) * 6 + 14)
            open_pill_x = merged_pill_x - open_pill_w - 6
            open_badge_svg = (
                f'<rect x="{open_pill_x}" y="{y + 10}" width="{open_pill_w}" height="18" rx="4" '
                f'fill="#141414" stroke="#333333" stroke-width="1"/>'
                f'<text x="{open_pill_x + open_pill_w / 2:.1f}" y="{y + 22.5}" text-anchor="middle" '
                f'class="badge-open">{html.escape(open_text)}</text>'
            )

        card = f"""
  <g class="repo-card" style="animation-delay: {delay_ms}ms">
    <rect x="{x}" y="{y}" width="{col_w}" height="{row_h}" rx="8" fill="#111111" stroke="#262626" stroke-width="1"/>
    <text x="{x + 14}" y="{y + 23}" class="repo-name">{repo_label}</text>
    {open_badge_svg}
    <rect x="{merged_pill_x}" y="{y + 10}" width="{merged_pill_w}" height="18" rx="4" fill="#1c1c1c" stroke="#404040" stroke-width="1"/>
    <text x="{merged_pill_x + merged_pill_w / 2:.1f}" y="{y + 22.5}" text-anchor="middle" class="badge-merged">{html.escape(merged_text)}</text>
    <rect x="{x + 14}" y="{y + 36}" width="{bar_max_w}" height="5" rx="2.5" fill="#222222"/>
    <g transform="translate({x + 14}, {y + 36})">
      <rect class="bar-fill" style="animation-delay: {delay_ms + 100}ms" x="0" y="0" width="{bar_w}" height="5" rx="2.5" fill="#e5e5e5"/>
    </g>
  </g>"""
        repo_cards.append(card)

    repo_cards_svg = "\n".join(repo_cards)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="Open Source Contributions for {html.escape(username)}">
  <style>
    .title {{ font: 600 17px -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; fill: #ffffff; letter-spacing: -0.2px; }}
    .subtitle {{ font: 400 12px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: #737373; }}
    .section-hdr {{ font: 600 11px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: #737373; letter-spacing: 0.8px; }}
    .kpi-label {{ font: 500 11px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: #737373; letter-spacing: 0.5px; }}
    .kpi-val {{ font: 700 26px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: #ffffff; }}
    .kpi-val-muted {{ font: 700 26px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: #d4d4d4; }}
    .repo-name {{ font: 400 12.5px -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
    .badge-merged {{ font: 600 10px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: #f5f5f5; }}
    .badge-open {{ font: 500 10px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: #a3a3a3; }}
    .footer {{ font: 400 11px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: #525252; }}

    @keyframes fadeUp {{
      from {{ opacity: 0; transform: translateY(5px); }}
      to {{ opacity: 1; transform: translateY(0); }}
    }}
    @keyframes growBar {{
      from {{ transform: scaleX(0); }}
      to {{ transform: scaleX(1); }}
    }}
    @keyframes pulseRing {{
      0% {{ opacity: 0.65; transform: scale(1); }}
      70% {{ opacity: 0; transform: scale(2.2); }}
      100% {{ opacity: 0; transform: scale(2.2); }}
    }}

    .kpi-card {{ opacity: 0; animation: fadeUp 0.45s ease-out forwards; }}
    .repo-card {{ opacity: 0; animation: fadeUp 0.45s ease-out forwards; }}
    .bar-fill {{ transform: scaleX(0); transform-origin: 0 0; animation: growBar 0.75s cubic-bezier(0.22, 1, 0.36, 1) forwards; }}
    .pulse-ring {{ transform-box: fill-box; transform-origin: center; animation: pulseRing 2.4s ease-out infinite; }}
  </style>

  <!-- Outer Card -->
  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="10" fill="#0a0a0a" stroke="#262626" stroke-width="1"/>

  <!-- Header -->
  <g>
    <!-- Monochrome Git Merge Icon -->
    <g transform="translate({pad_x}, 23)" fill="none" stroke="#ffffff" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">
      <circle cx="5" cy="4.5" r="2.3"/>
      <circle cx="5" cy="17.5" r="2.3"/>
      <circle cx="15.5" cy="14.5" r="2.3"/>
      <path d="M5 6.8v8.4"/>
      <path d="M5 7c0 4 2.8 7.5 8.2 7.5"/>
    </g>
    <text x="{pad_x + 26}" y="39" class="title">Open Source PR Contributions</text>
    <text x="{pad_x + 26}" y="55" class="subtitle">@{html.escape(username)} · external repositories</text>

    <!-- Monochrome live indicator -->
    <circle cx="{width - pad_x - 168}" cy="35" r="3.5" fill="#ffffff" class="pulse-ring"/>
    <circle cx="{width - pad_x - 168}" cy="35" r="3" fill="#ffffff"/>
    <text x="{width - pad_x}" y="39" text-anchor="end" class="subtitle">updated {updated_str}</text>
  </g>

  <!-- KPI Row -->
  <g class="kpi-card" style="animation-delay: 30ms">
    <rect x="{kpi_x0}" y="{kpi_y}" width="{kpi_w}" height="{kpi_h}" rx="8" fill="#111111" stroke="#262626" stroke-width="1"/>
    <text x="{kpi_x0 + 16}" y="{kpi_y + 24}" class="kpi-label">MERGED PRs</text>
    <text x="{kpi_x0 + 16}" y="{kpi_y + 55}" class="kpi-val">{total_merged}</text>
  </g>

  <g class="kpi-card" style="animation-delay: 80ms">
    <rect x="{kpi_x1}" y="{kpi_y}" width="{kpi_w}" height="{kpi_h}" rx="8" fill="#111111" stroke="#262626" stroke-width="1"/>
    <text x="{kpi_x1 + 16}" y="{kpi_y + 24}" class="kpi-label">OPEN PRs</text>
    <text x="{kpi_x1 + 16}" y="{kpi_y + 55}" class="kpi-val-muted">{total_open}</text>
  </g>

  <g class="kpi-card" style="animation-delay: 130ms">
    <rect x="{kpi_x2}" y="{kpi_y}" width="{kpi_w}" height="{kpi_h}" rx="8" fill="#111111" stroke="#262626" stroke-width="1"/>
    <text x="{kpi_x2 + 16}" y="{kpi_y + 24}" class="kpi-label">REPOSITORIES</text>
    <text x="{kpi_x2 + 16}" y="{kpi_y + 55}" class="kpi-val-muted">{repo_count}</text>
  </g>

  <!-- Repo Breakdown Title -->
  <text x="{pad_x}" y="{section_title_y}" class="section-hdr">BY REPOSITORY</text>
  <line x1="{pad_x + 106}" y1="{section_title_y - 4}" x2="{width - pad_x}" y2="{section_title_y - 4}" stroke="#222222" stroke-width="1"/>

  <!-- Repository Cards Grid -->
{repo_cards_svg}

  <!-- Footer -->
  <text x="{pad_x}" y="{footer_y}" class="footer">auto-updated via github actions · {total_open} open PRs across {open_repos_count} repositories</text>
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
