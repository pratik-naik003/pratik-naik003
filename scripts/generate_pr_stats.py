#!/usr/bin/env python3
"""Update README.md with a compact open-source PR summary and collapsible per-org tables."""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

USERNAME = os.environ.get("GITHUB_USERNAME", "pratik-naik003")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
README_PATH = Path(os.environ.get("README_PATH", "README.md"))
GRAPHQL_URL = "https://api.github.com/graphql"

START_MARKER = "<!-- OSS_PRS_START -->"
END_MARKER = "<!-- OSS_PRS_END -->"
MAX_TITLE_LEN = 85
MAX_REPOS_SHOWN = 4

PR_SEARCH_QUERY = """
query($q: String!, $cursor: String) {
  search(query: $q, type: ISSUE, first: 100, after: $cursor) {
    issueCount
    pageInfo {
      hasNextPage
      endCursor
    }
    nodes {
      ... on PullRequest {
        number
        title
        url
        state
        createdAt
        mergedAt
        updatedAt
        repository {
          nameWithOwner
        }
      }
    }
  }
}
"""

REVIEW_SEARCH_QUERY = """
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


@dataclass(frozen=True)
class PullRequest:
    number: int
    title: str
    url: str
    repo: str
    status: str  # "merged" or "open"
    sort_date: str

    @property
    def org(self) -> str:
        return self.repo.split("/", 1)[0] if "/" in self.repo else self.repo

    @property
    def repo_name(self) -> str:
        return self.repo.split("/", 1)[1] if "/" in self.repo else self.repo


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


def fetch_authored_prs(search_filter: str, status: str) -> tuple[int, list[PullRequest]]:
    prs: list[PullRequest] = []
    cursor: str | None = None
    total = 0

    while True:
        data = graphql_request(PR_SEARCH_QUERY, {"q": search_filter, "cursor": cursor})
        search = data["search"]
        total = search["issueCount"]
        for node in search["nodes"]:
            if not node:
                continue
            repo = (node.get("repository") or {}).get("nameWithOwner")
            if not repo:
                continue
            sort_date = node.get("mergedAt") or node.get("updatedAt") or node.get("createdAt") or ""
            prs.append(
                PullRequest(
                    number=int(node["number"]),
                    title=str(node["title"]),
                    url=str(node["url"]),
                    repo=str(repo),
                    status=status,
                    sort_date=str(sort_date),
                )
            )
        page_info = search["pageInfo"]
        if not page_info["hasNextPage"]:
            break
        cursor = page_info["endCursor"]

    return total, prs


def fetch_reviewed_by_repo(search_filter: str) -> tuple[int, Counter[str]]:
    counts: Counter[str] = Counter()
    cursor: str | None = None
    total = 0

    while True:
        data = graphql_request(REVIEW_SEARCH_QUERY, {"q": search_filter, "cursor": cursor})
        search = data["search"]
        total = search["issueCount"]
        for node in search["nodes"]:
            repo = ((node or {}).get("repository") or {}).get("nameWithOwner")
            if repo:
                counts[repo] += 1
        page_info = search["pageInfo"]
        if not page_info["hasNextPage"]:
            break
        cursor = page_info["endCursor"]

    return total, counts


def sanitize_title(title: str) -> str:
    clean = re.sub(r"\s+", " ", title).strip()
    if len(clean) > MAX_TITLE_LEN:
        clean = clean[: MAX_TITLE_LEN - 3].rstrip() + "..."
    return clean.replace("|", "\\|").replace("<", "&lt;").replace(">", "&gt;")


def search_link(label: str, query: str) -> str:
    encoded = urllib.parse.quote_plus(query)
    return f"[{label}](https://github.com/pulls?q={encoded})"


def format_repo_list(repo_counts: Counter[str]) -> str:
    ordered = sorted(repo_counts.items(), key=lambda kv: (-kv[1], kv[0].lower()))
    shown = [f"`{name}`" for name, _ in ordered[:MAX_REPOS_SHOWN]]
    remaining = len(ordered) - len(shown)
    text = ", ".join(shown)
    if remaining > 0:
        text += f" (+{remaining})"
    return text


def render_markdown(
    username: str,
    total_merged: int,
    total_open: int,
    total_reviewed: int,
    merged_prs: list[PullRequest],
    open_prs: list[PullRequest],
    reviewed_by_repo: Counter[str],
) -> str:
    all_repos: set[str] = set(reviewed_by_repo.keys())
    prs_by_org: dict[str, list[PullRequest]] = defaultdict(list)
    merged_by_org: Counter[str] = Counter()
    open_by_org: Counter[str] = Counter()
    reviewed_by_org: Counter[str] = Counter()
    repos_by_org: dict[str, Counter[str]] = defaultdict(Counter)

    for pr in merged_prs:
        all_repos.add(pr.repo)
        prs_by_org[pr.org].append(pr)
        merged_by_org[pr.org] += 1
        repos_by_org[pr.org][pr.repo_name] += 1

    for pr in open_prs:
        all_repos.add(pr.repo)
        prs_by_org[pr.org].append(pr)
        open_by_org[pr.org] += 1
        repos_by_org[pr.org][pr.repo_name] += 1

    for full_repo, count in reviewed_by_repo.items():
        org, repo_name = full_repo.split("/", 1) if "/" in full_repo else (full_repo, full_repo)
        reviewed_by_org[org] += count
        repos_by_org[org][repo_name] += count

    all_orgs = set(merged_by_org) | set(open_by_org) | set(reviewed_by_org)
    orgs_sorted = sorted(
        all_orgs,
        key=lambda o: (
            -merged_by_org.get(o, 0),
            -open_by_org.get(o, 0),
            -reviewed_by_org.get(o, 0),
            o.lower(),
        ),
    )

    lines: list[str] = [
        f"**{total_merged} merged** · **{total_open} open** · **{total_reviewed} reviewed** across **{len(all_repos)} repositories**",
        "",
        "| Organization | Repositories | Merged | Open | Reviewed |",
        "|---|---|---:|---:|---:|",
    ]

    for org in orgs_sorted:
        m_cnt = merged_by_org.get(org, 0)
        o_cnt = open_by_org.get(org, 0)
        r_cnt = reviewed_by_org.get(org, 0)

        org_link = f"[{org}](https://github.com/{org})"
        repos_cell = format_repo_list(repos_by_org[org])
        merged_cell = (
            search_link(str(m_cnt), f"is:pr author:{username} org:{org} is:merged")
            if m_cnt > 0
            else "-"
        )
        open_cell = (
            search_link(str(o_cnt), f"is:pr author:{username} org:{org} is:open")
            if o_cnt > 0
            else "-"
        )
        reviewed_cell = (
            search_link(
                str(r_cnt), f"is:pr reviewed-by:{username} org:{org} -author:{username}"
            )
            if r_cnt > 0
            else "-"
        )
        lines.append(
            f"| {org_link} | {repos_cell} | {merged_cell} | {open_cell} | {reviewed_cell} |"
        )

    for org in orgs_sorted:
        org_prs = prs_by_org.get(org, [])
        if not org_prs:
            continue

        merged_list = sorted(
            [p for p in org_prs if p.status == "merged"],
            key=lambda p: (p.sort_date, p.number),
            reverse=True,
        )
        open_list = sorted(
            [p for p in org_prs if p.status == "open"],
            key=lambda p: (p.sort_date, p.number),
            reverse=True,
        )
        org_prs_sorted = merged_list + open_list

        summary_parts = []
        if merged_list:
            summary_parts.append(f"{len(merged_list)} merged")
        if open_list:
            summary_parts.append(f"{len(open_list)} open")
        summary = f"{org} ({', '.join(summary_parts)})"

        lines.extend(
            [
                "",
                "<details>",
                f"<summary><b>{summary}</b></summary>",
                "",
                "| PR | Repo | Title | Status |",
                "|---|---|---|---|",
            ]
        )
        for pr in org_prs_sorted:
            lines.append(
                f"| [#{pr.number}]({pr.url}) | `{pr.repo_name}` | {sanitize_title(pr.title)} | {pr.status} |"
            )
        lines.append("")
        lines.append("</details>")

    return "\n".join(lines)


def update_readme(readme_path: Path, generated_block: str) -> None:
    content = readme_path.read_text(encoding="utf-8") if readme_path.exists() else ""
    replacement = f"{START_MARKER}\n{generated_block}\n{END_MARKER}"

    if START_MARKER in content and END_MARKER in content:
        pattern = re.compile(
            re.escape(START_MARKER) + r".*?" + re.escape(END_MARKER),
            flags=re.DOTALL,
        )
        updated = pattern.sub(lambda _: replacement, content, count=1)
    else:
        updated = f"### Open Source Contributions\n\n{replacement}\n"

    readme_path.write_text(updated, encoding="utf-8")


def main() -> int:
    merged_q = f"author:{USERNAME} is:pr is:merged -user:{USERNAME}"
    open_q = f"author:{USERNAME} is:pr is:open -user:{USERNAME}"
    reviewed_q = f"reviewed-by:{USERNAME} is:pr -author:{USERNAME} -user:{USERNAME}"

    total_merged, merged_prs = fetch_authored_prs(merged_q, "merged")
    total_open, open_prs = fetch_authored_prs(open_q, "open")
    total_reviewed, reviewed_by_repo = fetch_reviewed_by_repo(reviewed_q)

    markdown = render_markdown(
        USERNAME,
        total_merged,
        total_open,
        total_reviewed,
        merged_prs,
        open_prs,
        reviewed_by_repo,
    )
    update_readme(README_PATH, markdown)

    print(
        f"Updated {README_PATH}: {total_merged} merged, {total_open} open, "
        f"{total_reviewed} reviewed."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
