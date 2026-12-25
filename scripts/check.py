#!/usr/bin/env python3
"""check.py — 主站门禁：数据快照 + 构建产物的一致性断言

用法（先 `npm run build`）：
    python scripts/check.py

门禁（任一 FAIL → 退出码 1；WARN 不阻断）：
  G1  快照：schema=1、collected_at 是 YYYY-MM-DD、login 是 xyykmkefke、repos 非空
  G2  精选：featured 都在快照里、都是 has_pages=true、数量 = 5
  G3  文案：英中覆盖表都覆盖所有项目、英文一句话无 CJK
  G4  产物：dist 页面集合 == 预期（双语首页 + 详情页 + browse/about + 404）、无可执行 <script>、每页有 <h1>
  G5  外链：HTML 与 CSS 只出现允许的域（xyykmkefke.github.io / github.com / schema.org），无协议相对外链
  G6  卡片数 = featured 数；列表行数 = 项目数（英中首页）
  G7  演示链接：列表 Demo→ 数 = has_pages 数；卡片 Live demo 数 = 精选有 Pages 数（英中）
  G8  快照日期出现在英中首页页脚
  G9  没有未替换的模板占位符（{title} / TODO / FIXME / TBD / {{）
  G10 详情页：英中每个项目一页；英中首页链到每一页
  G11 证据：checked_at 合法；精选仓都有 ok claim；ok 的 claim 出现在英中详情页；证据时效 WARN
  G12 快照时效：collected_at 距今 <= SITE_MAX_AGE_DAYS（默认 30）天 —— 只 WARN 不 FAIL
  G13 404.html / robots.txt / sitemap.xml（= 全部非 404 页面）
  G14 JSON-LD（Person）/ twitter:card / og:* / og:image 在首页
  G15 语言对偶：每页 hreflang 三条（en / zh-CN / x-default）含自引用、对偶页真实存在；404 不输出 hreflang
  G16 每页 title 唯一；每页有 og:locale（en_US / zh_CN）
  G17 体积预算：单页 HTML <= 24 KB、CSS <= 20 KB、字体 <= 120 KB、dist 合计 <= 600 KB
  G18 详情页 BreadcrumbList JSON-LD（Home → 项目，末项 = 本页 canonical）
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
SITE_ZH = ROOT / "src" / "data" / "site.zh.json"
HTML = ROOT / "dist" / "index.html"

# schema.org 只是 JSON-LD 的 @context，不是可点的外链
ALLOWED_HOSTS = {"xyykmkefke.github.io", "github.com", "schema.org"}
ALLOWED_HOSTS_HOST = "xyykmkefke.github.io"
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
LD_RE = re.compile(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', re.S | re.I)
PLACEHOLDER_RE = re.compile(r"\{(?:title|name|date|active|archived)\}|\{\{|TODO|FIXME|TBD|lorem ipsum", re.I)
CST = timezone(timedelta(hours=8))

fails: list[str] = []
warns: list[str] = []


def has_exec_script(h: str) -> bool:
    """除了 application/ld+json 数据块之外，还有没有真正的 <script>。"""
    return bool(re.search(r"<script\b", LD_RE.sub("", h), re.I))


def max_age_days(env: dict | None = None) -> int:
    """最长容忍天数（SITE_MAX_AGE_DAYS，默认 30；非法值回退 30）。"""
    e = os.environ if env is None else env
    try:
        return int(e.get("SITE_MAX_AGE_DAYS", "30"))
    except (TypeError, ValueError):
        return 30


def snapshot_age_days(collected: str, today: date | None = None) -> int | None:
    """日期距今天数；日期不合法返回 None。"""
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
    site_zh = json.loads(SITE_ZH.read_text(encoding="utf-8")) if SITE_ZH.exists() else {}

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
    sums_zh = site_zh.get("summaries", {})
    missing = [r["name"] for r in projects if not (sums.get(r["name"]) or r.get("description"))]
    check("G3 every listed project has a one-liner", not missing, ", ".join(missing))
    cjk = [n for n in (r["name"] for r in projects) if re.search(r"[\u4e00-\u9fff]", sums.get(n, ""))]
    check("G3 summaries are English (no CJK)", not cjk, ", ".join(cjk))
    missing_zh = [r["name"] for r in projects if not sums_zh.get(r["name"])]
    check("G3 zh summaries cover every project", not missing_zh, ", ".join(missing_zh))

    # G4 产物（全站所有页面）
    if not HTML.exists():
        print("missing dist/index.html; run `npm run build` first")
        return 1
    dist = ROOT / "dist"
    pages = sorted(dist.rglob("*.html"))
    all_html = [p.read_text(encoding="utf-8") for p in pages]
    html = HTML.read_text(encoding="utf-8")
    rel_pages = {p.relative_to(dist).as_posix() for p in pages}
    expected_pages = {
        "index.html", "404.html", "browse/index.html", "about/index.html",
        "zh/index.html", "zh/browse/index.html", "zh/about/index.html",
    } | {f"p/{r['name']}/index.html" for r in projects} | {f"zh/p/{r['name']}/index.html" for r in projects}
    check("G4 expected page set (en+zh + browse/about + 404)", rel_pages == expected_pages,
          f"missing={sorted(expected_pages - rel_pages)[:5]} extra={sorted(rel_pages - expected_pages)[:5]}")
    check("G4 no executable <script> in any page", not any(has_exec_script(h) for h in all_html))
    check("G4 every page has <h1>", all("<h1>" in h for h in all_html),
          f"{sum('<h1>' in h for h in all_html)}/{len(all_html)}")

    # G5 外链（HTML + CSS，含协议相对 URL）
    hosts = set()
    for h in all_html:
        hosts |= set(re.findall(r"https?://([^/\"'\s>)]+)", h))
    for c in dist.rglob("*.css"):
        css_txt = c.read_text(encoding="utf-8")
        hosts |= set(re.findall(r"https?://([^/\"'\s>)]+)", css_txt))
        hosts |= set(re.findall(r"url\(\s*//([^/\"'\s>)]+)", css_txt))
    check("G5 only allowed external hosts", not (hosts - ALLOWED_HOSTS), ", ".join(hosts - ALLOWED_HOSTS))
    proto_rel = [m for h in all_html for m in re.findall(r'(?:href|src)="//([^"]+)"', h)]
    check("G5 no protocol-relative external links", not proto_rel, ", ".join(proto_rel[:5]))

    # G6 计数（英中首页）
    zh_html = (dist / "zh" / "index.html").read_text(encoding="utf-8")
    for tag, doc in (("en", html), ("zh", zh_html)):
        n_cards = len(re.findall(r'<article class="card">', doc))
        n_rows = len(re.findall(r'<li class="repo', doc))
        check(f"G6 [{tag}] card count == featured", n_cards == len(featured), f"{n_cards} vs {len(featured)}")
        check(f"G6 [{tag}] list rows == projects", n_rows == len(projects), f"{n_rows} vs {len(projects)}")

    # G7 演示链接
    pages_n = sum(1 for r in projects if r.get("has_pages"))
    feat_pages = sum(1 for n in featured if by_name.get(n, {}).get("has_pages"))
    check("G7 [en] Demo → count == has_pages", html.count("Demo →") == pages_n, f"{html.count('Demo →')} vs {pages_n}")
    check("G7 [en] Live demo → count == featured pages", html.count("Live demo →") == feat_pages,
          f"{html.count('Live demo →')} vs {feat_pages}")
    zh_demo = zh_html.count("演示 →") - zh_html.count("在线演示 →")
    check("G7 [zh] 演示 → count == has_pages", zh_demo == pages_n, f"{zh_demo} vs {pages_n}")
    check("G7 [zh] 在线演示 → count == featured pages", zh_html.count("在线演示 →") == feat_pages,
          f"{zh_html.count('在线演示 →')} vs {feat_pages}")

    # G8 快照日期在页脚
    check("G8 [en] collected_at shown in footer", snap.get("collected_at", "") in html)
    check("G8 [zh] collected_at shown in footer", snap.get("collected_at", "") in zh_html)

    # G9 占位符（全站）
    bad_ph = [p.relative_to(dist).as_posix() for p, h in zip(pages, all_html) if PLACEHOLDER_RE.search(h)]
    check("G9 no template placeholders in any page", not bad_ph, ", ".join(bad_ph[:5]))

    # G10 详情页（英中）
    for tag, d, idx, prefix in (("en", dist / "p", html, ""), ("zh", dist / "zh" / "p", zh_html, "/zh")):
        detail_files = sorted(d.glob("*/index.html")) if d.exists() else []
        names = {f.parent.name for f in detail_files}
        check(f"G10 [{tag}] detail page per project", names == {r["name"] for r in projects},
              f"{len(names)} vs {len(projects)}")
        missing_detail = [n for n in (r["name"] for r in projects) if f'href="{prefix}/p/{n}/"' not in idx]
        check(f"G10 [{tag}] index links to every detail page", not missing_detail, ", ".join(missing_detail[:5]))

    # G11 证据
    ev_path = ROOT / "src" / "data" / "evidence.json"
    ev = json.loads(ev_path.read_text(encoding="utf-8")) if ev_path.exists() else {}
    check("G11 evidence.checked_at is YYYY-MM-DD", bool(DATE_RE.match(ev.get("checked_at", ""))))
    ev_repos = ev.get("repos", {})
    ok_claims = sum(1 for v in ev_repos.values() for c in v if c.get("ok"))
    check("G11 at least one verified claim per featured repo", all(any(c.get("ok") for c in ev_repos.get(n, [])) for n in featured))
    missing_claims = []
    for n, cs in ev_repos.items():
        for tag, fpath in (("en", dist / "p" / n / "index.html"), ("zh", dist / "zh" / "p" / n / "index.html")):
            if not fpath.exists():
                continue
            t = html_mod.unescape(fpath.read_text(encoding="utf-8"))
            for c in cs:
                if c.get("ok") and c["claim"] not in t:
                    missing_claims.append(f"{tag}:{n}: {c['claim'][:40]}")
    check("G11 verified claims shown on en+zh detail pages", not missing_claims, "; ".join(missing_claims[:3]))
    max_age = max_age_days()
    ev_age = snapshot_age_days(ev.get("checked_at", ""))
    warn(f"G11 evidence age {ev_age} d <= {max_age} d" if ev_age is not None else "G11 evidence age computable",
         ev_age is not None and ev_age <= max_age,
         f"evidence checked {ev.get('checked_at')} is {ev_age} days old — run scripts/evidence.py")
    print(f"     evidence: {ok_claims} verified claims across {sum(1 for v in ev_repos.values() if any(c.get('ok') for c in v))} repos")

    # G12 快照时效（只 WARN）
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
    robots = dist / "robots.txt"
    check("G13 robots.txt exists", robots.exists())
    if robots.exists():
        check("G13 robots.txt points to sitemap", f"Sitemap: https://{ALLOWED_HOSTS_HOST}/sitemap.xml" in robots.read_text(encoding="utf-8"))
    sm = dist / "sitemap.xml"
    check("G13 sitemap.xml exists", sm.exists())
    if sm.exists():
        locs = re.findall(r"<loc>([^<]+)</loc>", sm.read_text(encoding="utf-8"))
        expected = set()
        for rel in rel_pages:
            if rel == "404.html":
                continue
            path = "" if rel == "index.html" else rel[:-len("/index.html")] + "/"
            expected.add(f"https://{ALLOWED_HOSTS_HOST}/{path}")
        check("G13 sitemap locs == all non-404 pages", set(locs) == expected and len(locs) == len(expected),
              f"{len(locs)} vs {len(expected)}")
    nf = dist / "404.html"
    check("G13 404.html exists", nf.exists())
    if nf.exists():
        nt = nf.read_text(encoding="utf-8")
        check("G13 404.html links home + is noindex", 'href="/"' in nt and "noindex" in nt and ">404<" in nt)

    # G14 JSON-LD / twitter card / og / og:image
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
    check("G14 og:image / twitter:image present", 'property="og:image"' in html and 'name="twitter:image"' in html)
    check("G14 og:image asset exists", (dist / "og-card.png").exists())

    # G15 语言对偶：每页自引用 hreflang（en + zh-CN + x-default），对偶页真实存在；404 不输出
    def url_to_rel(u: str) -> str:
        path = u.split(f"https://{ALLOWED_HOSTS_HOST}/", 1)[-1]
        if not path.endswith("/"):
            path += "/"
        return "index.html" if path == "/" else path + "index.html"

    alt_bad: list[str] = []
    for p in pages:
        rel = p.relative_to(dist).as_posix()
        page_html = p.read_text(encoding="utf-8")
        alts = dict(re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', page_html))
        if rel == "404.html":
            if alts:
                alt_bad.append(f"{rel} has hreflang")
            continue
        canon_m = re.search(r'<link rel="canonical" href="([^"]+)"', page_html)
        canon = canon_m.group(1) if canon_m else ""
        if set(alts) != {"en", "zh-CN", "x-default"}:
            alt_bad.append(f"{rel} hreflang keys {sorted(alts)}")
            continue
        if canon not in alts.values():
            alt_bad.append(f"{rel} canonical not self")
        if alts["x-default"] != alts["en"]:
            alt_bad.append(f"{rel} x-default != en")
        if any(url_to_rel(u) not in rel_pages for u in alts.values()):
            alt_bad.append(f"{rel} alternates point to missing page")
    check("G15 per-page hreflang self + pair + x-default (404 excluded)", not alt_bad,
          "; ".join(alt_bad[:3]))

    # G16 唯一 title + og:locale（双语各自标注，避免英文/中文页 title 撞车）
    titles = [re.search(r"<title>([^<]*)</title>", h) for h in all_html]
    title_vals = [m.group(1) for m in titles if m]
    dupes = sorted({t for t in title_vals if title_vals.count(t) > 1})
    check("G16 every page title is unique", len(title_vals) == len(all_html) and not dupes,
          f"{len(title_vals)}/{len(all_html)} titles, dupes={dupes[:3]}")
    locale_bad = [p.relative_to(dist).as_posix() for p in pages
                  if not re.search(r'property="og:locale" content="(en_US|zh_CN)"', p.read_text(encoding="utf-8"))]
    check("G16 og:locale on every page", not locale_bad, ", ".join(locale_bad[:3]))

    # G17 体积预算（防膨胀）：单页 HTML / CSS / 字体 / 整站（2026-12-25 实测 16.6 / 12.3 / 67.5 / 424.5 KB）
    html_max = max((f.stat().st_size for f in pages), default=0)
    css_files = list(dist.rglob("*.css"))
    css_max = max((f.stat().st_size for f in css_files), default=0)
    fonts_dir = dist / "fonts"
    fonts_kb = sum(f.stat().st_size for f in fonts_dir.glob("*.woff2")) if fonts_dir.exists() else 0
    total_bytes = sum(f.stat().st_size for f in dist.rglob("*") if f.is_file())
    for label, val, lim in (
        ("G17 largest HTML <= 24 KB", html_max, 24 * 1024),
        ("G17 CSS <= 20 KB", css_max, 20 * 1024),
        ("G17 fonts <= 120 KB", fonts_kb, 120 * 1024),
        ("G17 dist total <= 600 KB", total_bytes, 600 * 1024),
    ):
        check(label, val <= lim, f"{val / 1024:.1f} KB > {lim // 1024} KB")

    # G18 详情页 BreadcrumbList JSON-LD（与可见面包屑一致：Home → 项目，末项 = 本页 canonical）
    bc_bad: list[str] = []
    for rel in sorted(rel_pages):
        if not (rel.startswith("p/") or rel.startswith("zh/p/")):
            continue
        page_html = (dist / rel).read_text(encoding="utf-8")
        try:
            blocks = [json.loads(x) for x in LD_RE.findall(page_html)]
        except json.JSONDecodeError:
            bc_bad.append(f"{rel} bad json")
            continue
        bc = [b for b in blocks if b.get("@type") == "BreadcrumbList"]
        canon_m = re.search(r'<link rel="canonical" href="([^"]+)"', page_html)
        canon = canon_m.group(1) if canon_m else ""
        if not bc:
            bc_bad.append(f"{rel} no BreadcrumbList")
            continue
        items = bc[0].get("itemListElement", [])
        proj = rel.split("/")[-2]
        root = f"https://{ALLOWED_HOSTS_HOST}/zh/" if rel.startswith("zh/") else f"https://{ALLOWED_HOSTS_HOST}/"
        if len(items) != 2 or items[0].get("item") != root or items[1].get("name") != proj or items[1].get("item") != canon:
            bc_bad.append(f"{rel} items mismatch")
    check("G18 BreadcrumbList JSON-LD on every detail page", not bc_bad, "; ".join(bc_bad[:3]))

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
