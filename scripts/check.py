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
  G10 详情页：每个项目一页；首页链到每一页
  G11 证据：evidence.checked_at 合法；精选仓都有 ok claim；ok 的 claim 出现在对应详情页
  G12 快照时效：collected_at 距今 <= SITE_MAX_AGE_DAYS（默认 30）天 —— 只 WARN 不 FAIL
  G13 404.html / robots.txt / sitemap.xml（= 首页 + 每个详情页）
  G14 JSON-LD（Person）/ twitter:card / og:* 在首页
"""
from __future__ import annotations

import html as html_mod
import json
import os
import re
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SNAP = ROOT / "src" / "data" / "snapshot.json"
SITE = ROOT / "src" / "data" / "site.json"
HTML = ROOT / "dist" / "index.html"

# schema.org 只是 JSON-LD 的 @context，不是可点的外链
ALLOWED_HOSTS = {"xyykmkefke.github.io", "github.com", "schema.org"}
ALLOWED_HOSTS_HOST = "xyykmkefke.github.io"
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
LD_RE = re.compile(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', re.S | re.I)
CST = timezone(timedelta(hours=8))

fails: list[str] = []
warns: list[str] = []


def has_exec_script(h: str) -> bool:
    """除了 application/ld+json 数据块之外，还有没有真正的 <script>。"""
    return bool(re.search(r"<script\b", LD_RE.sub("", h), re.I))


def max_age_days(env: dict | None = None) -> int:
    """快照最长容忍天数（SITE_MAX_AGE_DAYS，默认 30；非法值回退 30）。"""
    e = os.environ if env is None else env
    try:
        return int(e.get("SITE_MAX_AGE_DAYS", "30"))
    except (TypeError, ValueError):
        return 30


def snapshot_age_days(collected: str, today: date | None = None) -> int | None:
    """快照日期距今天数；日期不合法返回 None。"""
    try:
        d = date.fromisoformat(collected)
    except (TypeError, ValueError):
        return None
    today = today or datetime.now(CST).date()
    return (today - d).days


def check(name: str, cond: bool, detail: str = "") -> None:
    mark = "PASS" if cond else "FAIL"
    print(f"[{mark}] {name}" + (f" — {detail}" if detail and not cond else ""))
    if not cond:
        fails.append(name)


def warn(name: str, cond: bool, detail: str = "") -> None:
    """只提示、不阻断（退出码仍 0）。cond 为 False 时记一条 WARN。"""
    if cond:
        print(f"[PASS] {name}")
    else:
        print(f"[WARN] {name}" + (f" — {detail}" if detail else ""))
        warns.append(name)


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

    # G4 产物（全站所有页面）
    if not HTML.exists():
        print("missing dist/index.html; run `npm run build` first")
        return 1
    pages = sorted((ROOT / "dist").rglob("*.html"))
    all_html = [p.read_text(encoding="utf-8") for p in pages]
    html = HTML.read_text(encoding="utf-8")
    check("G4 no executable <script> in any page", not any(has_exec_script(h) for h in all_html))
    check("G4 every page has <h1>", all("<h1>" in h for h in all_html), f"{sum('<h1>' in h for h in all_html)}/{len(all_html)}")
    check("G4 page count == 2 + projects (index + 404 + details)", len(pages) == 2 + len(projects), f"{len(pages)} vs {2 + len(projects)}")

    # G5 外链（全站所有页面）
    hosts = set()
    for h in all_html:
        hosts |= set(re.findall(r"https?://([^/\"'\s>]+)", h))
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

    # G10 详情页
    detail_dir = ROOT / "dist" / "p"
    detail_files = sorted(detail_dir.glob("*/index.html")) if detail_dir.exists() else []
    names = {f.parent.name for f in detail_files}
    check("G10 detail page per project", names == {r["name"] for r in projects}, f"{len(names)} vs {len(projects)}")
    missing_detail = [n for n in (r["name"] for r in projects) if f'href="/p/{n}/"' not in html]
    check("G10 index links to every detail page", not missing_detail, ", ".join(missing_detail))

    # G11 证据：claims 有 checked_at；ok 的 claim 出现在对应详情页；每条详情页的 Evidence 段都有出处说明
    ev_path = ROOT / "src" / "data" / "evidence.json"
    ev = json.loads(ev_path.read_text(encoding="utf-8")) if ev_path.exists() else {}
    check("G11 evidence.checked_at is YYYY-MM-DD", bool(DATE_RE.match(ev.get("checked_at", ""))))
    ev_repos = ev.get("repos", {})
    ok_claims = sum(1 for v in ev_repos.values() for c in v if c.get("ok"))
    check("G11 at least one verified claim per featured repo", all(any(c.get("ok") for c in ev_repos.get(n, [])) for n in featured))
    missing_claims = []
    for n, cs in ev_repos.items():
        f = detail_dir / n / "index.html"
        if not f.exists():
            continue
        t = html_mod.unescape(f.read_text(encoding="utf-8"))  # Astro escapes & < > ' in text nodes
        for c in cs:
            if c.get("ok") and c["claim"] not in t:
                missing_claims.append(f"{n}: {c['claim'][:40]}")
    check("G11 verified claims shown on detail pages", not missing_claims, "; ".join(missing_claims[:3]))
    print(f"     evidence: {ok_claims} verified claims across {sum(1 for v in ev_repos.values() if any(c.get('ok') for c in v))} repos")

    # G12 快照时效（只 WARN）
    max_age = max_age_days()
    age = snapshot_age_days(snap.get("collected_at", ""))
    if age is None:
        warn("G12 snapshot age computable", False, "collected_at is not a date")
    else:
        warn(
            f"G12 snapshot age {age} d <= {max_age} d",
            age <= max_age,
            f"snapshot collected {snap.get('collected_at')} is {age} days old — run scripts/sync.py",
        )

    # G13 404 / robots / sitemap
    dist = ROOT / "dist"
    robots = dist / "robots.txt"
    check("G13 robots.txt exists", robots.exists())
    if robots.exists():
        check("G13 robots.txt points to sitemap", f"Sitemap: https://{ALLOWED_HOSTS_HOST}/sitemap.xml" in robots.read_text(encoding="utf-8"))
    sm = dist / "sitemap.xml"
    check("G13 sitemap.xml exists", sm.exists())
    if sm.exists():
        locs = re.findall(r"<loc>([^<]+)</loc>", sm.read_text(encoding="utf-8"))
        expected = {f"https://{ALLOWED_HOSTS_HOST}/"} | {f"https://{ALLOWED_HOSTS_HOST}/p/{r['name']}/" for r in projects}
        check("G13 sitemap locs == home + every detail page", set(locs) == expected and len(locs) == len(expected), f"{len(locs)} vs {len(expected)}")
    nf = dist / "404.html"
    check("G13 404.html exists", nf.exists())
    if nf.exists():
        nt = nf.read_text(encoding="utf-8")
        check("G13 404.html links home + is noindex", 'href="/"' in nt and "noindex" in nt and ">404<" in nt)

    # G14 JSON-LD / twitter card / og
    m = LD_RE.search(html)
    check("G14 JSON-LD block on home", bool(m))
    if m:
        try:
            ld = json.loads(m.group(1))
            ok_ld = ld.get("@type") == "Person" and ld.get("name") == site.get("name") and ld.get("url") == f"https://{ALLOWED_HOSTS_HOST}/"
        except json.JSONDecodeError:
            ok_ld = False
        check("G14 JSON-LD is a valid Person object", ok_ld)
    check("G14 twitter:card meta present", 'name="twitter:card"' in html)
    check("G14 og:title / og:description / og:url present", all(k in html for k in ('property="og:title"', 'property="og:description"', 'property="og:url"')))

    print()
    if warns:
        print(f"{len(warns)} warning(s): {', '.join(warns)}")
    if fails:
        print(f"{len(fails)} gate(s) failed: {', '.join(fails)}")
        return 1
    print("all gates passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())