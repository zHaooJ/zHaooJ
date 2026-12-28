"""Render dependency-free SVGs for the profile using the read-only Actions token."""
import json
import subprocess
import time
from collections import Counter
from html import escape
from math import ceil
from pathlib import Path

OUT = Path("dist")
USER = "zHaooJ"
BG, LINE, WHITE, MUTED = "#101d36", "#2c4161", "#f3f7ff", "#b2c7e1"
MINT, GOLD, BLUE, LILAC = "#78e5d0", "#ffbf7c", "#86bcff", "#c5acff"
PALETTE = [BLUE, GOLD, MINT, LILAC, "#ff9393", "#8295b4"]


def query(document):
    for delay in [0, 3, 12]:
        time.sleep(delay)
        res = subprocess.run(["gh", "api", "graphql", "-f", "query=" + document],
                             stdout=subprocess.PIPE)
        if res.returncode == 0:
            return json.loads(res.stdout)["data"]
    raise RuntimeError("GitHub query failed. Keep the last complete set of graphics.")


def load_data():
    # Public PRs only. A collaboration submitted under another account is not a personal PR.
    data = query('''
    query {
      user(login:"LOGIN") {
        contributionsCollection {
          totalCommitContributions
          contributionCalendar { weeks { contributionDays { date contributionCount } } }
        }
      }
      issues:search(type:ISSUE, query:"author:LOGIN is:issue is:public") { issueCount }
    }'''.replace("LOGIN", USER))
    contributions = data["user"]["contributionsCollection"]
    days = [d for week in contributions["contributionCalendar"]["weeks"]
            for d in week["contributionDays"]][-31:]
    if len(days) != 31:
        raise RuntimeError("Incomplete contribution calendar")
    prs = Counter()
    cursor = None
    while True:
        result = query('''
        query {
          search(type:ISSUE, query:"author:LOGIN is:pr is:public", first:100, after:CURSOR) {
            issueCount pageInfo { hasNextPage endCursor }
            nodes { ... on PullRequest { state repository { nameWithOwner } } }
          }
        }'''.replace("LOGIN", USER).replace("CURSOR", json.dumps(cursor)))["search"]
        for pr in result["nodes"]:
            prs[pr["repository"]["nameWithOwner"].lower(), pr["state"]] += 1
        if not result["pageInfo"]["hasNextPage"]:
            break
        cursor = result["pageInfo"]["endCursor"]
    if sum(prs.values()) != result["issueCount"]:
        raise RuntimeError("Incomplete public PR search")

    languages, stars, cursor = Counter(), 0, None
    while True:
        repos = query('''
        query {
          user(login:"LOGIN") {
            repositories(first:100, after:CURSOR, privacy:PUBLIC, isFork:false, ownerAffiliations:[OWNER]) {
              pageInfo { hasNextPage endCursor }
              nodes { name stargazerCount languages(first:50, orderBy:{field:SIZE,direction:DESC}) {
                totalSize edges { size node { name } }
              } }
            }
          }
        }'''.replace("LOGIN", USER).replace("CURSOR", json.dumps(cursor)))["user"]["repositories"]
        for repo in repos["nodes"]:
            stars += repo["stargazerCount"]
            if repo["name"].lower() == USER.lower():
                continue  # Exclude this graphics generator.
            edges = repo["languages"]["edges"]
            for item in edges:
                languages[item["node"]["name"]] += item["size"]
            languages["其他"] += repo["languages"]["totalSize"] - sum(e["size"] for e in edges)
        if not repos["pageInfo"]["hasNextPage"]:
            break
        cursor = repos["pageInfo"]["endCursor"]
    totals = [contributions["totalCommitContributions"], sum(prs.values()),
              len({repo for repo, state in prs}), data["issues"]["issueCount"], stars]
    return prs, totals, +languages, days


def txt(x, y, value, size=15, color=WHITE, weight=500, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
            f'fill="{color}" text-anchor="{anchor}">{escape(str(value))}</text>')


def box(x, y, w, h, fill=BG, r=16):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"/>'


def group(x, y, contents):
    return f'<g transform="translate({x} {y})">{contents}</g>'


def save(name, mobile, w, h, title, contents):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
           f'viewBox="0 0 {w} {h}" role="img" font-family="Segoe UI,Arial,PingFang SC,'
           f'Microsoft YaHei,sans-serif"><title>{escape(title)}</title>{contents}</svg>\n')
    (OUT / (name + ("-mobile" if mobile else "") + ".svg")).write_text(svg, encoding="utf-8")


def community(prs, mobile):
    # Community sign-off is separate from GitHub merge status. Sources are linked in README.
    accepted = (1808, 1730, 1764)
    collaborations = (1821,)
    cards = [
        ("DeerFlow", prs["bytedance/deer-flow", "MERGED"], "已合并 PR", MINT),
        ("OpenViking", prs["volcengine/openviking", "OPEN"], "Open PR", BLUE),
        ("MindSpore", len(accepted), "已验收任务", GOLD),
        ("MindNLP Wizard", len(collaborations), "合作项目", LILAC),
    ]
    cols = 2 if mobile else 4
    w, h = 200 * cols, 112 * (4 // cols)
    parts = [box(0, 0, w, h)]
    for i, (name, n, label, color) in enumerate(cards):
        x, y = (i % cols) * 200, (i // cols) * 112
        if x:
            parts.append(box(x, y + 20, 1, 72, LINE, 0))
        if y and not x:
            parts.append(box(20, y, w - 40, 1, LINE, 0))
        parts += [box(x + 22, y + 26, 8, 8, color, 4),
                  txt(x + 40, y + 36, name, 17, WHITE, 650),
                  txt(x + 21, y + 84, n, 38, color, 700),
                  txt(x + 58 + 21 * (len(str(n)) - 1), y + 80, label, 15, MUTED)]
    save("community", mobile, w, h, "社区贡献", "".join(parts))


def stats(totals, languages, mobile):
    w, h = 394, 256
    panel = box(0, 0, w, h)
    left = panel + txt(24, 37, "GitHub 统计", 21, WHITE, 700)
    left += txt(w - 24, 36, "公开数据", 14, MUTED, anchor="end")
    left += box(24, 54, w - 48, 1, LINE, 0)
    labels = ["近一年提交次数", "提交的 PR", "提交过 PR 的仓库", "提出的 Issue", "非 Fork 仓库获星"]
    for i, (label, n) in enumerate(zip(labels, totals)):
        y = 87 + 36 * i
        left += box(25, y - 10, 7, 7, [MINT, BLUE, LILAC, "#ff9393", GOLD][i], 4)
        left += txt(46, y, label, 16, MUTED) + txt(w - 25, y, f"{n:,}", 19, WHITE, 650, "end")

    right = panel + txt(24, 37, "代码语言", 21, WHITE, 700)
    right += txt(w - 24, 36, "按代码字节数", 14, MUTED, anchor="end")
    right += box(24, 54, w - 48, 1, LINE, 0)
    total = sum(languages.values())
    if not total:
        raise RuntimeError("No language data")
    top = [(k, v) for k, v in languages.most_common() if k != "其他"][:5]
    rest = total - sum(n for _, n in top)
    if rest:
        top.append(("其他", rest))
    offset = 0
    for i, (lang, n) in enumerate(top):
        color = PALETTE[i]
        pct = n / total * 100
        right += (f'<circle cx="94" cy="153" r="61" fill="none" stroke="{color}" '
                  f'stroke-width="19" pathLength="100" stroke-dasharray="{pct:.5f} 100" '
                  f'stroke-dashoffset="{-offset:.5f}" transform="rotate(-90 94 153)"/>')
        offset += pct
        y = 160 + (i - (len(top) - 1) / 2) * 29
        right += box(186, y - 11, 8, 8, color, 4) + txt(202, y, lang, 15)
        right += txt(w - 22, y, f"{pct:.1f}%", 15, MUTED, 550, "end")
    right += txt(94, 150, "公开仓库", 16, WHITE, 600, "middle")
    right += txt(94, 172, "非 Fork", 14, MUTED, 500, "middle")
    width, height = (w, h * 2 + 12) if mobile else (w * 2 + 12, h)
    right = group(0, h + 12, right) if mobile else group(w + 12, 0, right)
    save("stats", mobile, width, height, "GitHub 统计与语言分布", left + right)


def activity(days, mobile):
    w, h = (400, 214) if mobile else (800, 208)
    values = [day["contributionCount"] for day in days]
    total = sum(values)
    cap = 2 * max(1, ceil(max(values) / 2))
    date = lambda i: days[i]["date"][5:].replace("-", "/")
    svg = box(0, 0, w, h) + txt(23, 35, "近 31 天贡献", 19, WHITE, 700)
    svg += txt(w - 23, 35, f"{total} 次贡献  ·  {sum(v > 0 for v in values)} 天活跃",
               14 if mobile else 16, MINT, 600, "end")
    start, end, base, height = 51, w - 39, h - 43, 100
    for v in [0, cap // 2, cap]:
        y = base - height * v / cap
        svg += txt(29, y + 5, v, 13, MUTED, 500, "end") + box(40, y, w - 60, 1, LINE, 0)
    for i, value in enumerate(values):
        x = round(start + (end - start) * i / 30, 1)
        bh = max(3, round(value * height / cap, 2))
        bw = 6 if mobile else 13
        color = (GOLD if value == max(values) else MINT) if value else "#52698a"
        svg += box(x - bw / 2, base - bh, bw, bh, color, min(3, bh / 2))
        if i % (10 if mobile else 5) == 0:
            svg += txt(x, base + 25, date(i), 13, MUTED, 500, "middle")
    save("activity", mobile, w, h, f"{date(0)} – {date(-1)} · {total} 次贡献", svg)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    prs, totals, languages, days = load_data()
    for mobile in (False, True):
        community(prs, mobile)
        stats(totals, languages, mobile)
        activity(days, mobile)
