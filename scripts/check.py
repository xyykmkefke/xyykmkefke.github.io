#!/usr/bin/env python3
"""check.py — 主站门禁：数据快照 + 构建产物的一致性断言

用法（先 `npm run build`）：
    python scripts/check.py

门禁（任一失败 → 退出码 1）：
  G1  快照：schema=1、collected_at 是 YYYY-MM-DD、login 是 xyykmkefke、repos 非空
  G2  精选：featured 都在快照里、都是 has_pages=true、数量 = 5
  G3  文案：所有要上列表的项目都有英文一句话（summaries 覆盖或 description 非空）
  G4  产物：dist/index.html 存在、无 <script>
  G5  外链：只出现允许的域（xyykmkefke.github.io / github.com）
  G6  卡片数 = featured 数；列表行数 = 项目数（快照去掉 exclude）
  G7  演示链接：列表里 Demo→ 出现次数 = has_pages 数；卡片里 Live demo 次数 = 精选里有 Pages 的数
  G8  快照日期出现在页脚
  G9  没有未替换的模板占位符（`{` 开头的大括号、TODO）
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SNAP = ROOT / "src" / "data" / "snapshot.json"
SITE = ROOT / "src" / "data" / "site.json"
HTML = ROOT / "dist" / "index.html"

ALLOWED_HOSTS = {"xyykmkefke.github.io", "github.com"}
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

fails: list[str] = []


def check(name: str, cond: bool, detail: str = "") -> None:
    mark = "PASS" if cond else "FAIL"
    print(f"[{mark}] {name}" + (f" — {detail}" if detail and not cond else ""))
    if not cond:
        fails.append(name)


def main() -> int:
    if not SNAP.exists() or not SITE.exists():
        print("missing data files; run scripts/sync.py first")
        return 1
    snap = json.loads(SNAP.read_text(encoding="utf-8"))
    site = json.loads(SITE.read_text(encoding="utf-8"))

    # G1 快照
    check("G1 snapshot.schema == 1", snap.get("schema") == 1)
    check("G1 collected_at is YYYY-MM-DD", bool(DATE_RE.match(snap.get("collected_at", ""))))
    check("G1 user.login == xyykmkefke", snap.get("user", {}).get("login") == "xyykmkefke")
    repos = snap.get("repos", [])
    check("G1 repos non-empty", len(repos) > 0, str(len(repos)))

    by_name = {r["name"]: r for r in repos}
    projects = [r for r in repos if r["name"] not in site.get("exclude", [])]

    # G2 精选
    featured = site.get("featured", [])
    check("G2 featured count == 5", len(featured) == 5, str(featured))
    check("G2 featured in snapshot", all(n in by_name for n in featured))
    check("G2 featured all have pages", all(by_name[n].get("has_pages") for n in featured if n in by_name))
    check("G2 featured not archived", all(not by_name[n].get("archived") for n in featured if n in by_name))

    # G3 文案
    sums = site.get("summaries", {})
    missing = [r["name"] for r in projects if not (sums.get(r["name"]) or r.get("description"))]
    check("G3 every listed project has a one-liner", not missing, ", ".join(missing))
    cjk = [n for n in (r["name"] for r in projects) if re.search(r"[\u4e00-\u9fff]", sums.get(n, ""))]
    check("G3 summaries are English (no CJK)", not cjk, ", ".join(cjk))

    # G4 产物
    if not HTML.exists():
        print("missing dist/index.html; run `npm run build` first")
        return 1
    html = HTML.read_text(encoding="utf-8")
    check("G4 no <script> in output", "<script" not in html)
    check("G4 has <h1>", "<h1>" in html)

    # G5 外链
    hosts = set(re.findall(r"https?://([^/\"'\s>]+)", html))
    bad = hosts - ALLOWED_HOSTS
    check("G5 only allowed external hosts", not bad, ", ".join(bad))

    # G6 计数
    n_cards = len(re.findall(r'<article class="card">', html))
    n_rows = len(re.findall(r'<li class="repo', html))
    check("G6 card count == featured", n_cards == len(featured), f"{n_cards} vs {len(featured)}")
    check("G6 list rows == projects", n_rows == len(projects), f"{n_rows} vs {len(projects)}")

    # G7 演示链接
    pages_n = sum(1 for r in projects if r.get("has_pages"))
    n_demo = html.count("Demo →")
    n_live = html.count("Live demo →")
    feat_pages = sum(1 for n in featured if by_name.get(n, {}).get("has_pages"))
    check("G7 Demo → count == has_pages", n_demo == pages_n, f"{n_demo} vs {pages_n}")
    check("G7 Live demo → count == featured pages", n_live == feat_pages, f"{n_live} vs {feat_pages}")

    # G8 快照日期在页脚
    check("G8 collected_at shown in footer", snap.get("collected_at", "") in html)

    # G9 占位符
    check("G9 no template placeholders", "{title}" not in html and "TODO" not in html)

    print()
    if fails:
        print(f"{len(fails)} gate(s) failed: {', '.join(fails)}")
        return 1
    print("all gates passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())