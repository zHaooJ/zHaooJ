"""Read public PRs and refresh only the marked section of the profile."""
import json
import re
import subprocess
import time
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from html import escape
from pathlib import Path

USER = "zHaooJ"
BEIJING = timezone(timedelta(hours=8))
START = "<!-- public-prs:start -->"
END = "<!-- public-prs:end -->"
STATUS = {"MERGED": "🟣 已合并", "OPEN": "🟢 开放中", "CLOSED": "🔴 已关闭"}
REPO = re.compile(r"[A-Za-z0-9-]+/[A-Za-z0-9_.-]+")


def query(document):
    for delay in (0, 3, 12):
        time.sleep(delay)
        result = subprocess.run(["gh", "api", "graphql", "-f", "query=" + document],
                                stdout=subprocess.PIPE)
        if result.returncode == 0:
            payload = json.loads(result.stdout)
            if not payload.get("errors"):
                return payload["data"]
    raise RuntimeError("GitHub query failed. Keep the last complete snapshot.")


def public_pulls(fetch=query):
    # Use the author's connection, not the first 1,000 results of issue search.
    pulls, seen, cursors = [], set(), set()
    cursor = total = None
    while True:
        page = fetch('''
        query {
          user(login:"LOGIN") {
            pullRequests(first:100, after:CURSOR, orderBy:{field:CREATED_AT,direction:DESC}) {
              totalCount pageInfo { hasNextPage endCursor }
              nodes { id number createdAt title state isDraft repository { nameWithOwner visibility } }
            }
          }
        }'''.replace("LOGIN", USER).replace("CURSOR", json.dumps(cursor)))["user"]["pullRequests"]
        if total is not None and page["totalCount"] != total:
            raise RuntimeError("PR count changed during pagination")
        total = page["totalCount"]
        for pr in page["nodes"]:
            if not pr or pr["id"] in seen:
                raise RuntimeError("Incomplete or duplicate pull request")
            seen.add(pr["id"])
            repo = pr["repository"]
            if not repo or repo["visibility"] != "PUBLIC":
                continue
            if not REPO.fullmatch(repo["nameWithOwner"]) or pr["state"] not in STATUS:
                raise ValueError("Unexpected repository or PR state")
            if not isinstance(pr["number"], int) or pr["number"] < 1:
                raise ValueError("Invalid pull request number")
            pulls.append(pr)
        if not page["pageInfo"]["hasNextPage"]:
            break
        cursor = page["pageInfo"]["endCursor"]
        if not cursor or cursor in cursors:
            raise RuntimeError("Missing or repeated cursor")
        cursors.add(cursor)
    if len(seen) != total:
        raise RuntimeError("Incomplete PR history")
    return sorted(pulls, key=lambda p: (p["createdAt"], p["number"], p["id"]), reverse=True)


def by_project(pulls):
    projects = defaultdict(Counter)
    for pr in pulls:
        projects[pr["repository"]["nameWithOwner"]][pr["state"]] += 1
    return projects


def row(label, counts):
    return (f'| {label} | {sum(counts.values())} | {counts["MERGED"]} | '
            f'{counts["OPEN"]} | {counts["CLOSED"]} |')


def dashboard(pulls):
    if not pulls:
        raise RuntimeError("Empty PR history. Refusing to clear the published dashboard.")
    projects = by_project(pulls)
    lines = [
        "## 🔀 公开 PR", "",
        "按 GitHub 状态统计我发起的公开 PR。[昇思社区](#华为昇思-mindspore-社区)的任务验收单独记录。"
        f"[查看全部 PR ↗](https://github.com/pulls?q=is%3Apr+is%3Apublic+author%3A{USER}+sort%3Acreated-desc)",
        "", "| 仓库 | 总计 | 合并 | 开放 | 关闭 |", "| :--- | ---: | ---: | ---: | ---: |",
    ]
    for name, counts in sorted(projects.items(), key=lambda p: (-sum(p[1].values()), p[0].lower())):
        link = f"https://github.com/{name}/pulls?q=is%3Apr+author%3A{USER}"
        label = name.replace("/", " / ")
        lines.append(row(f"[{label}]({link})", counts))
    lines.append(row(f"**合计 · {len(projects)} 个仓库**", Counter(p["state"] for p in pulls)))
    recent = pulls[:10]
    visible, older = recent[:3], recent[3:]
    lines += ["", "开放包含草稿，关闭仅统计未合并的 PR。", "",
              f"### 最近 {len(recent)} 条 PR", "", *pr_table(visible)]
    if older:
        lines += ["", "<details>", f"<summary>查看其余 {len(older)} 条 PR</summary>", "",
                  *pr_table(older), "", "</details>"]
    return "\n".join(lines)


def pr_table(pulls):
    lines = ["<table>", '<thead><tr><th align="left">PR 与创建日期（北京时间）</th><th>状态</th></tr></thead>', "<tbody>"]
    for pr in pulls:
        repo = pr["repository"]["nameWithOwner"]
        number = pr["number"]
        date = datetime.fromisoformat(pr["createdAt"]).astimezone(BEIJING).date()
        state = "⚪ 草稿" if pr["state"] == "OPEN" and pr["isDraft"] else STATUS[pr["state"]]
        # Keep user-supplied titles literal, including Markdown, pipes and HTML.
        title = escape(" ".join(pr["title"].split()))
        label = repo.replace("/", " / ")
        lines.append(f'<tr><td><a href="https://github.com/{repo}/pull/{number}">'
                     f'<strong>{label} #{number}</strong></a> · {date}<br>{title}</td>'
                     f'<td align="center" nowrap>{state.replace(" ", "&nbsp;")}</td></tr>')
    lines += ["</tbody>", "</table>"]
    return lines


def update(path, pulls):
    original = path.read_bytes().decode("utf-8")
    if original.count(START) != 1 or original.count(END) != 1 or original.index(END) < original.index(START):
        raise ValueError("Expected one ordered pair of public-prs markers")
    prefix, _, tail = original.partition(START)
    _, _, suffix = tail.partition(END)
    updated = f"{prefix}{START}\n\n{dashboard(pulls)}\n\n{END}{suffix}"
    if updated != original:
        path.write_bytes(updated.encode("utf-8"))


if __name__ == "__main__":
    update(Path("README.md"), public_pulls())
