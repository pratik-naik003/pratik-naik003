#!/usr/bin/env python3
"""Generate a simple, clean monochrome SVG table of open-source PR contributions and reviews."""

from __future__ import annotations

import html
import json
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


def render_svg(
    username: str,
    total_merged: int,
    total_open: int,
    total_reviewed: int,
    merged_by_repo: Counter[str],
    open_by_repo: Counter[str],
    reviewed_by_repo: Counter[str],
) -> str:
    all_repos = set(merged_by_repo.keys()) | set(reviewed_by_repo.keys()) | set(open_by_repo.keys())
    repos = sorted(
        all_repos,
        key=lambda r: (
            -merged_by_repo.get(r, 0),
            -reviewed_by_repo.get(r, 0),
            -open_by_repo.get(r, 0),
            r.lower(),
        ),
    )

    width = 780
    pad_x = 28

    # Column x positions
    col_repo_x = pad_x
    col_merged_x = width - pad_x - 180
    col_open_x = width - pad_x - 95
    col_review_x = width - pad_x

    header_y = 38
    divider1_y = 56
    col_hdr_y = 80
    divider2_y = 92
    row_start_y = 92
    row_h = 34

    table_end_y = row_start_y + len(repos) * row_h
    footer_y = table_end_y + 26
    height = footer_y + 18

    updated_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    rows_svg: list[str] = []
    for idx, full_name in enumerate(repos):
        y_top = row_start_y + idx * row_h
        y_text = y_top + 22
        delay_ms = 40 + idx * 30

        merged_cnt = merged_by_repo.get(full_name, 0)
        open_cnt = open_by_repo.get(full_name, 0)
        review_cnt = reviewed_by_repo.get(full_name, 0)

        if "/" in full_name:
            owner, name = full_name.split("/", 1)
            repo_label = (
                f'<tspan fill="#ffffff">{html.escape(owner)}/</tspan>'
                f'<tspan fill="#ffffff" font-weight="500">{html.escape(name)}</tspan>'
            )
        else:
            repo_label = f'<tspan fill="#ffffff" font-weight="500">{html.escape(full_name)}</tspan>'

        merged_display = str(merged_cnt) if merged_cnt > 0 else "-"
        merged_class = "num-merged" if merged_cnt > 0 else "num-zero"

        open_display = str(open_cnt) if open_cnt > 0 else "-"
        open_class = "num-sub" if open_cnt > 0 else "num-zero"

        review_display = str(review_cnt) if review_cnt > 0 else "-"
        review_class = "num-sub" if review_cnt > 0 else "num-zero"

        sep = ""
        if idx < len(repos) - 1:
            sep = f'<line x1="{pad_x}" y1="{y_top + row_h}" x2="{width - pad_x}" y2="{y_top + row_h}" stroke="#21262d" stroke-width="1"/>'

        rows_svg.append(
            f"""  <g class="row" style="animation-delay: {delay_ms}ms">
    <text x="{col_repo_x}" y="{y_text}" class="repo">{repo_label}</text>
    <text x="{col_merged_x}" y="{y_text}" text-anchor="end" class="{merged_class}">{merged_display}</text>
    <text x="{col_open_x}" y="{y_text}" text-anchor="end" class="{open_class}">{open_display}</text>
    <text x="{col_review_x}" y="{y_text}" text-anchor="end" class="{review_class}">{review_display}</text>
    {sep}
  </g>"""
        )

    rows_block = "\n".join(rows_svg)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="Open Source Pull Requests for {html.escape(username)}">
  <style>
    .title {{ font: 600 15px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: #ffffff; }}
    .summary {{ font: 500 12.5px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: #ffffff; }}
    .col-hdr {{ font: 600 11px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: #ffffff; letter-spacing: 0.8px; }}
    .repo {{ font: 400 13px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }}
    .num-merged {{ font: 600 13px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: #ffffff; }}
    .num-sub {{ font: 400 13px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: #ffffff; }}
    .num-zero {{ font: 400 13px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: #ffffff; }}
    .footer {{ font: 400 11px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: #ffffff; }}

    @keyframes fadeIn {{
      from {{ opacity: 0; }}
      to {{ opacity: 1; }}
    }}
    .row {{ opacity: 0; animation: fadeIn 0.35s ease-out forwards; }}
  </style>

  <!-- Simple Line Box (no fill) -->
  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" fill="none" stroke="#484f58" stroke-width="1"/>

  <!-- Header -->
  <text x="{pad_x}" y="{header_y}" class="title">Open Source PRs</text>
  <text x="{width - pad_x}" y="{header_y}" text-anchor="end" class="summary">{total_merged} merged  /  {total_open} open  /  {total_reviewed} reviewed</text>
  <line x1="{pad_x}" y1="{divider1_y}" x2="{width - pad_x}" y2="{divider1_y}" stroke="#30363d" stroke-width="1"/>

  <!-- Table Column Headers -->
  <text x="{col_repo_x}" y="{col_hdr_y}" class="col-hdr">REPOSITORY</text>
  <text x="{col_merged_x}" y="{col_hdr_y}" text-anchor="end" class="col-hdr">MERGED</text>
  <text x="{col_open_x}" y="{col_hdr_y}" text-anchor="end" class="col-hdr">OPEN</text>
  <text x="{col_review_x}" y="{col_hdr_y}" text-anchor="end" class="col-hdr">REVIEWED</text>
  <line x1="{pad_x}" y1="{divider2_y}" x2="{width - pad_x}" y2="{divider2_y}" stroke="#30363d" stroke-width="1"/>

  <!-- Repository Rows -->
{rows_block}

  <!-- Footer -->
  <text x="{pad_x}" y="{footer_y}" class="footer">@{html.escape(username)} · {len(repos)} repositories</text>
  <text x="{width - pad_x}" y="{footer_y}" text-anchor="end" class="footer">updated {updated_str}</text>
</svg>
"""
    return svg


def main() -> int:
    merged_q = f"author:{USERNAME} is:pr is:merged -user:{USERNAME}"
    open_q = f"author:{USERNAME} is:pr is:open -user:{USERNAME}"
    reviewed_q = f"reviewed-by:{USERNAME} is:pr -author:{USERNAME} -user:{USERNAME}"

    total_merged, merged_by_repo = fetch_pr_counts(merged_q)
    total_open, open_by_repo = fetch_pr_counts(open_q)
    total_reviewed, reviewed_by_repo = fetch_pr_counts(reviewed_q)

    svg = render_svg(
        USERNAME,
        total_merged,
        total_open,
        total_reviewed,
        merged_by_repo,
        open_by_repo,
        reviewed_by_repo,
    )
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(svg, encoding="utf-8")

    print(
        f"Generated {OUTPUT_PATH}: {total_merged} merged, {total_open} open, "
        f"{total_reviewed} reviewed across {len(set(merged_by_repo) | set(reviewed_by_repo) | set(open_by_repo))} repos."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
