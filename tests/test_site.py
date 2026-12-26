#!/usr/bin/env python3
"""tests/test_site.py — 站点数据 + 门禁辅助函数的断言测试（unittest，无第三方依赖）

跑法（仓库根目录）：
    python -m unittest discover -s tests -v
    # 或 python tests/test_site.py

两类：
  - 数据不变量：snapshot.json / site.json / evidence.json 的契约（不依赖构建）
  - 门禁辅助函数：check.py 的 snapshot_age_days / has_exec_script，sync.py 的 slim_repo
需要 dist/ 的那一条（check.main() 全过）在没 build 时会自动 skip。
"""
from __future__ import annotations

import importlib.util
import json
import re
import subprocess
import sys
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_script(name: str):
    """按路径加载 scripts/<name>.py 成模块（scripts/ 不是包）。"""
    spec = importlib.util.spec_from_file_location(f"site_{name}", ROOT / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


check = load_script("check")
sync = load_script("sync")

SNAP = json.loads((ROOT / "src" / "data" / "snapshot.json").read_text(encoding="utf-8"))
SITE = json.loads((ROOT / "src" / "data" / "site.json").read_text(encoding="utf-8"))
SITE_ZH = json.loads((ROOT / "src" / "data" / "site.zh.json").read_text(encoding="utf-8"))
UI = json.loads((ROOT / "src" / "data" / "ui.json").read_text(encoding="utf-8"))
EV = json.loads((ROOT / "src" / "data" / "evidence.json").read_text(encoding="utf-8"))
PROJECTS = [r for r in SNAP["repos"] if r["name"] not in SITE["exclude"]]


class TestSyncHelpers(unittest.TestCase):
    def test_slim_repo_keeps_the_contract(self):
        raw = {
            "name": "demo",
            "description": "  a demo repo  ",
            "language": "Python",
            "archived": False,
            "has_pages": True,
            "homepage": " https://example.test/ ",
            "pushed_at": "2026-12-24T10:00:00Z",
            "stargazers_count": 3,
            "topics": ["x", "y"],
            "fork": False,
        }
        slim = sync.slim_repo(raw)
        self.assertEqual(
            set(slim),
            {"name", "description", "language", "archived", "has_pages", "homepage", "pushed_at", "stars", "topics"},
        )
        self.assertEqual(slim["description"], "a demo repo")
        self.assertEqual(slim["homepage"], "https://example.test/")
        self.assertEqual(slim["pushed_at"], "2026-12-24")
        self.assertEqual(slim["stars"], 3)
        self.assertIs(slim["has_pages"], True)

    def test_slim_repo_tolerates_missing_fields(self):
        slim = sync.slim_repo({"name": "bare"})
        self.assertEqual(slim["description"], "")
        self.assertEqual(slim["language"], "")
        self.assertEqual(slim["stars"], 0)
        self.assertEqual(slim["topics"], [])


class TestSnapshot(unittest.TestCase):
    def test_schema_version(self):
        self.assertEqual(SNAP["schema"], 1)

    def test_collected_at_is_a_date(self):
        self.assertRegex(SNAP["collected_at"], r"^\d{4}-\d{2}-\d{2}$")

    def test_login_is_the_account(self):
        self.assertEqual(SNAP["user"]["login"], "xyykmkefke")

    def test_repo_fields_present(self):
        want = {"name", "description", "language", "archived", "has_pages", "homepage", "pushed_at", "stars", "topics"}
        for r in SNAP["repos"]:
            self.assertTrue(want <= set(r), f"{r.get('name')} missing fields")
            self.assertRegex(r["pushed_at"], r"^\d{4}-\d{2}-\d{2}$")
            self.assertIsInstance(r["archived"], bool)
            self.assertIsInstance(r["has_pages"], bool)

    def test_repo_names_unique(self):
        names = [r["name"] for r in SNAP["repos"]]
        self.assertEqual(len(names), len(set(names)))

    def test_site_itself_and_profile_are_excluded(self):
        self.assertIn("xyykmkefke.github.io", SITE["exclude"])
        self.assertIn("xyykmkefke", SITE["exclude"])
        self.assertNotIn("xyykmkefke.github.io", [r["name"] for r in PROJECTS])

    def test_projects_non_empty(self):
        self.assertGreater(len(PROJECTS), 0)


class TestSiteCopy(unittest.TestCase):
    def test_featured_is_five(self):
        self.assertEqual(len(SITE["featured"]), 5)

    def test_featured_exist_pageable_and_active(self):
        by = {r["name"]: r for r in SNAP["repos"]}
        for n in SITE["featured"]:
            self.assertIn(n, by, n)
            self.assertTrue(by[n]["has_pages"], f"{n} has no pages")
            self.assertFalse(by[n]["archived"], f"{n} is archived")

    def test_summaries_cover_every_project(self):
        for r in PROJECTS:
            self.assertTrue(SITE["summaries"].get(r["name"]) or r["description"], r["name"])

    def test_summaries_are_english(self):
        for n, s in SITE["summaries"].items():
            self.assertFalse(re.search(r"[\u4e00-\u9fff]", s), f"{n}: {s}")

    def test_summaries_have_no_stray_whitespace(self):
        for n, s in SITE["summaries"].items():
            self.assertEqual(s, s.strip(), n)
            self.assertNotIn("\n", s, n)

    def test_zh_summaries_cover_every_project(self):
        for r in PROJECTS:
            self.assertTrue(SITE_ZH["summaries"].get(r["name"]), r["name"])

    def test_zh_summaries_are_chinese(self):
        for n, s in SITE_ZH["summaries"].items():
            self.assertRegex(s, r"[\u4e00-\u9fff]", n)

    def test_ui_en_and_zh_keys_match(self):
        self.assertEqual(set(UI["en"]), set(UI["zh"]))
        self.assertEqual(len(UI["en"]["about_principles"]), len(UI["zh"]["about_principles"]))
        for en_row, zh_row in zip(UI["en"]["about_principles"], UI["zh"]["about_principles"]):
            self.assertEqual(len(en_row), len(zh_row))
        self.assertEqual(len(UI["en"]["about_facts"]), len(UI["zh"]["about_facts"]))


class TestEvidence(unittest.TestCase):
    def test_checked_at_is_a_date(self):
        self.assertRegex(EV["checked_at"], r"^\d{4}-\d{2}-\d{2}$")

    def test_repos_are_real_and_listed(self):
        listed = {r["name"] for r in PROJECTS}
        for n in EV["repos"]:
            self.assertIn(n, listed, f"evidence for unknown/excluded repo: {n}")

    def test_every_project_has_at_least_one_ok_claim(self):
        for n in (r["name"] for r in PROJECTS):
            claims = EV["repos"].get(n, [])
            self.assertTrue(any(c.get("ok") for c in claims), n)

    def test_claim_shape(self):
        for n, claims in EV["repos"].items():
            for c in claims:
                self.assertEqual(set(c), {"claim", "needle", "ok"}, n)
                self.assertTrue(c["claim"].strip(), n)
                self.assertTrue(c["needle"].strip(), n)
                self.assertIsInstance(c["ok"], bool, n)

    def test_every_featured_repo_has_ok_claim(self):
        for n in SITE["featured"]:
            self.assertTrue(any(c.get("ok") for c in EV["repos"].get(n, [])), n)


class TestCheckHelpers(unittest.TestCase):
    def test_snapshot_age_days(self):
        self.assertEqual(check.snapshot_age_days("2026-12-24", date(2026, 12, 25)), 1)
        self.assertEqual(check.snapshot_age_days("2026-12-24", date(2026, 12, 24)), 0)
        self.assertEqual(check.snapshot_age_days("2026-11-24", date(2026, 12, 24)), 30)
        self.assertIsNone(check.snapshot_age_days("not-a-date"))
        self.assertIsNone(check.snapshot_age_days(""))

    def test_placeholder_re_catches_templates_not_normal_text(self):
        for s in ("{title}", "{date}", "{{ x }}", "TODO", "FIXME"):
            self.assertIsNotNone(check.PLACEHOLDER_RE.search(s), s)
        for s in ("Snapshot collected 2026-12-25", "{\"@type\":\"Person\"}", "Local-first tools"):
            self.assertIsNone(check.PLACEHOLDER_RE.search(s), s)

    def test_has_exec_script_ignores_ld_json(self):
        ld = '<script type="application/ld+json">{"@type":"Person"}</script>'
        self.assertFalse(check.has_exec_script(ld))
        self.assertFalse(check.has_exec_script(f"<p>hi</p>{ld}"))
        self.assertTrue(check.has_exec_script(f"{ld}<script>alert(1)</script>"))
        self.assertTrue(check.has_exec_script('<script src="/x.js"></script>'))
        self.assertTrue(check.has_exec_script("<SCRIPT>alert(1)</SCRIPT>"))

    def test_max_age_days_reads_env(self):
        self.assertEqual(check.max_age_days({}), 30)
        self.assertEqual(check.max_age_days({"SITE_MAX_AGE_DAYS": "7"}), 7)
        self.assertEqual(check.max_age_days({"SITE_MAX_AGE_DAYS": "x"}), 30)

    def test_count_helper_counts_only_projects(self):
        names = {r["name"] for r in PROJECTS}
        self.assertNotIn("xyykmkefke", names)
        self.assertTrue(names)


class TestGatesOnBuiltSite(unittest.TestCase):
    @unittest.skipUnless((ROOT / "dist" / "index.html").exists(), "dist/ not built — run `npm run build` first")
    def test_check_py_passes(self):
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "check.py")], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout[-800:])

    @unittest.skipUnless((ROOT / "dist" / "index.html").exists(), "dist/ not built — run `npm run build` first")
    def test_hreflang_is_per_page_and_self_referencing(self):
        """hreflang 必须是「本页 + 对偶页 + x-default」，不能全站都指首页（v0.5 的真实缺陷）。"""
        pages = [p for p in (ROOT / "dist").rglob("*.html") if p.name != "404.html"]
        self.assertGreater(len(pages), 10)
        for p in pages:
            h = p.read_text(encoding="utf-8")
            alts = dict(re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', h))
            self.assertEqual(set(alts), {"en", "zh-CN", "x-default"}, p)
            canon = re.search(r'<link rel="canonical" href="([^"]+)"', h)
            self.assertIsNotNone(canon, p)
            self.assertIn(canon.group(1), alts.values(), f"canonical 未自引用：{p}")
            self.assertEqual(alts["x-default"], alts["en"], p)
            self.assertNotEqual(alts["en"], alts["zh-CN"], f"英中对偶指向同一页：{p}")

    @unittest.skipUnless((ROOT / "dist" / "index.html").exists(), "dist/ not built — run `npm run build` first")
    def test_404_is_noindex_without_hreflang(self):
        h = (ROOT / "dist" / "404.html").read_text(encoding="utf-8")
        self.assertNotIn("hreflang", h)
        self.assertIn("noindex", h)
        self.assertIn('rel="canonical" href="https://xyykmkefke.github.io/404.html"', h)

    @unittest.skipUnless((ROOT / "dist" / "index.html").exists(), "dist/ not built — run `npm run build` first")
    def test_breadcrumb_ld_on_every_detail_page(self):
        """详情页要有 BreadcrumbList JSON-LD：Home → 项目，末项等于本页 canonical。"""
        details = [p for p in (ROOT / "dist").rglob("index.html") if p.parent.parent.name == "p"]
        self.assertEqual(len(details), 44, "22 项目 × 2 语言")
        for p in details:
            h = p.read_text(encoding="utf-8")
            blocks = [json.loads(x) for x in check.LD_RE.findall(h)]
            bc = [b for b in blocks if b.get("@type") == "BreadcrumbList"]
            self.assertEqual(len(bc), 1, p)
            items = bc[0]["itemListElement"]
            self.assertEqual([i["position"] for i in items], [1, 2], p)
            self.assertEqual(items[1]["name"], p.parent.name, p)
            canon = re.search(r'<link rel="canonical" href="([^"]+)"', h).group(1)
            self.assertEqual(items[1]["item"], canon, p)
            self.assertTrue(items[0]["item"].endswith("/zh/") == (p.parent.parent.parent.name == "zh"), p)

    @unittest.skipUnless((ROOT / "dist" / "index.html").exists(), "dist/ not built — run `npm run build` first")
    def test_sitemap_carries_lastmod_and_language_pairs(self):
        xml = (ROOT / "dist" / "sitemap.xml").read_text(encoding="utf-8")
        locs = xml.count("<loc>")
        self.assertGreater(locs, 10)
        self.assertEqual(xml.count("<lastmod>"), locs)
        self.assertEqual(xml.count('hreflang="zh-CN"'), locs)
        self.assertEqual(xml.count('hreflang="x-default"'), locs)
        self.assertNotIn("404", xml)
        self.assertIn(f"<lastmod>{SNAP['collected_at']}</lastmod>", xml)

    @unittest.skipUnless((ROOT / "dist" / "index.html").exists(), "dist/ not built — run `npm run build` first")
    def test_unique_titles_and_og_locale(self):
        """G16：所有页面 title 唯一，og:locale 只能是 en_US 或 zh_CN，且中文页标 zh_CN。"""
        titles = []
        locales = []
        for p in sorted((ROOT / "dist").rglob("*.html")):
            h = p.read_text(encoding="utf-8")
            m = re.search(r"<title>([^<]+)</title>", h)
            self.assertIsNotNone(m, p)
            titles.append(m.group(1))
            loc = re.search(r'property="og:locale" content="([^"]+)"', h)
            self.assertIsNotNone(loc, p)
            locales.append(loc.group(1))
        self.assertEqual(len(titles), len(set(titles)), "存在重复 title")
        self.assertEqual(set(locales), {"en_US", "zh_CN"})
        zh_index = (ROOT / "dist" / "zh" / "index.html").read_text(encoding="utf-8")
        self.assertIn('property="og:locale" content="zh_CN"', zh_index)

    @unittest.skipUnless((ROOT / "dist" / "index.html").exists(), "dist/ not built — run `npm run build` first")
    def test_size_budget_guard(self):
        """G17：体积预算有硬上限（测试端独立复核，防门禁被调松）。"""
        dist = ROOT / "dist"
        pages = list(dist.rglob("*.html"))
        self.assertLessEqual(max(p.stat().st_size for p in pages), 24 * 1024)
        self.assertLessEqual(max(p.stat().st_size for p in dist.rglob("*.css")), 20 * 1024)
        self.assertLessEqual(sum(p.stat().st_size for p in (dist / "fonts").glob("*.woff2")), 120 * 1024)
        self.assertLessEqual(sum(p.stat().st_size for p in dist.rglob("*") if p.is_file()), 600 * 1024)

    @unittest.skipUnless((ROOT / "dist" / "index.html").exists(), "dist/ not built — run `npm run build` first")
    def test_built_css_keeps_animation_timeline_separate(self):
        """防回归：压缩器曾把 animation-timeline: view() 并进 animation 简写（非法 CSS）导致滚动驱动失效。"""
        css = "".join(p.read_text(encoding="utf-8") for p in (ROOT / "dist").rglob("*.css"))
        self.assertIn("animation-timeline:view()", css)
        self.assertNotRegex(css, r"animation:[^;}]*view\(")


if __name__ == "__main__":
    unittest.main(verbosity=2)