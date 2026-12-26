#!/usr/bin/env python3
"""tests/test_a11y.py — a11y.py 的对比度数学 / token 解析 / HTML 小工具的断言

跑法（仓库根目录）：
    python -m unittest discover -s tests -v
"""
from __future__ import annotations

import importlib.util
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_script(name: str):
    spec = importlib.util.spec_from_file_location(f"site_{name}", ROOT / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


a11y = load_script("a11y")
CSS_TEXT = (ROOT / "src" / "styles" / "global.css").read_text(encoding="utf-8")


class TestContrast(unittest.TestCase):
    def test_black_on_white_is_21(self):
        self.assertAlmostEqual(a11y.contrast_ratio("#000000", "#ffffff"), 21.0, places=1)

    def test_white_luminance_is_1_black_is_0(self):
        self.assertAlmostEqual(a11y.luminance("#ffffff"), 1.0, places=4)
        self.assertAlmostEqual(a11y.luminance("#000000"), 0.0, places=4)

    def test_same_colour_is_1(self):
        self.assertAlmostEqual(a11y.contrast_ratio("#102948", "#102948"), 1.0, places=6)

    def test_short_hex_digits_work(self):
        self.assertAlmostEqual(a11y.contrast_ratio("#fff", "#000"), 21.0, places=1)

    def test_ratio_is_symmetric(self):
        a = a11y.contrast_ratio("#102948", "#eef3fa")
        b = a11y.contrast_ratio("#eef3fa", "#102948")
        self.assertAlmostEqual(a, b, places=9)


class TestTokens(unittest.TestCase):
    def test_light_and_dark_bg(self):
        t = a11y.parse_tokens(CSS_TEXT)
        self.assertEqual(t["light"]["bg"], "#eef3fa")
        self.assertEqual(t["dark"]["bg"], "#102948")
        self.assertEqual(t["light"]["ink"], "#102948")
        self.assertEqual(t["dark"]["ink"], "#eef3fa")

    def test_dark_inherits_tokens_it_does_not_override(self):
        t = a11y.parse_tokens(CSS_TEXT)
        self.assertEqual(t["dark"]["accent"], t["light"]["accent"])
        self.assertEqual(t["dark"]["on-accent"], t["light"]["on-accent"])
        self.assertEqual(t["dark"]["decor"], t["light"]["decor"])

    def test_accent_and_navy_blocks_contrast(self):
        t = a11y.parse_tokens(CSS_TEXT)
        for theme in ("light", "dark"):
            self.assertGreaterEqual(a11y.contrast_ratio(t[theme]["on-accent"], t[theme]["accent"]), 4.5)
            self.assertGreaterEqual(a11y.contrast_ratio(t[theme]["paper"], t[theme]["navy"]), 4.5)
            self.assertGreaterEqual(a11y.contrast_ratio(t[theme]["accent"], t[theme]["navy"]), 4.5)

    def test_focus_outline_uses_ink(self):
        # 2026-12-25：accent 在浅色 bg 上只有 1.72:1 → 焦点环改 ink
        self.assertEqual(a11y.focus_outline_token(CSS_TEXT), "ink")

    def test_focus_ring_contrast_passes_in_both_themes(self):
        t = a11y.parse_tokens(CSS_TEXT)
        tok = a11y.focus_outline_token(CSS_TEXT)
        for theme in ("light", "dark"):
            self.assertGreaterEqual(a11y.contrast_ratio(t[theme][tok], t[theme]["bg"]), 3.0)

    def test_body_and_muted_text_contrast(self):
        t = a11y.parse_tokens(CSS_TEXT)
        for theme in ("light", "dark"):
            self.assertGreaterEqual(a11y.contrast_ratio(t[theme]["ink"], t[theme]["bg"]), 4.5)
            self.assertGreaterEqual(a11y.contrast_ratio(t[theme]["muted"], t[theme]["bg"]), 4.5)
            self.assertGreaterEqual(a11y.contrast_ratio(t[theme]["ink"], t[theme]["card"]), 4.5)
            self.assertGreaterEqual(a11y.contrast_ratio(t[theme]["muted"], t[theme]["card"]), 4.5)

    def test_decorative_marks_and_underlines_pass_3_to_1(self):
        t = a11y.parse_tokens(CSS_TEXT)
        for theme in ("light", "dark"):
            self.assertGreaterEqual(a11y.contrast_ratio(t[theme]["decor"], t[theme]["bg"]), 3.0)
            self.assertGreaterEqual(a11y.contrast_ratio(t[theme]["blue"], t[theme]["bg"]), 3.0)

    def test_motion_is_pure_css_and_fully_disabled_for_reduced_motion(self):
        # 纯 CSS 动效：跨页过渡 + 滚动驱动 timeline
        self.assertIn("@view-transition", CSS_TEXT)
        self.assertIn("animation-timeline", CSS_TEXT)
        m = re.search(r"@media\s*\(prefers-reduced-motion:\s*reduce\)\s*\{", CSS_TEXT)
        self.assertIsNotNone(m, "missing prefers-reduced-motion: reduce block")
        block = a11y._brace_block(CSS_TEXT, CSS_TEXT.index("{", m.start()))
        self.assertIn("animation: none", block)
        self.assertIn("transition: none", block)
        self.assertIn("::view-transition", block)

    def test_mobile_touch_targets_and_browse_single_column_polish(self):
        # v0.5.11 审美审查精修防回归：中文等宽栈必须显式声明无衬线中文回退（防 NSimSun）
        mono_decl = next(line for line in CSS_TEXT.splitlines() if line.strip().startswith("--mono:"))
        self.assertIn("Microsoft YaHei", mono_decl)
        self.assertLess(mono_decl.index("Microsoft YaHei"), mono_decl.rindex("monospace"))
        # 移动端触控热区 ≥44px、列表操作组独立成行、分类网格恢复单列
        tail_start = CSS_TEXT.rindex("/* ---------- craft polish")
        m = re.search(r"@media\s*\(max-width:\s*640px\)\s*\{", CSS_TEXT[tail_start:])
        self.assertIsNotNone(m, "missing craft polish max-width:640px block")
        block = a11y._brace_block(CSS_TEXT, tail_start + m.end() - 1)
        self.assertIn("min-height: 44px", block)
        self.assertIn("flex-basis: 100%", block)
        self.assertIn("grid-template-columns: minmax(0, 1fr)", block)


class TestHtmlHelpers(unittest.TestCase):
    def test_heading_levels(self):
        self.assertEqual(a11y.heading_levels("<h1>x</h1><h2>y</h2><h3>z</h3>"), [1, 2, 3])

    def test_headings_skip(self):
        self.assertFalse(a11y.headings_skip([1, 2, 3, 3, 2, 2]))
        self.assertTrue(a11y.headings_skip([1, 3]))
        self.assertTrue(a11y.headings_skip([2, 3]))
        self.assertTrue(a11y.headings_skip([]))

    def test_anchor_with_no_text_is_flagged(self):
        bad = a11y.anchor_issues('<a href="/x"></a><a href="/y">ok</a>')
        self.assertEqual(bad, ["/x"])

    def test_anchor_with_aria_label_is_ok(self):
        self.assertEqual(a11y.anchor_issues('<a href="/x" aria-label="home"> <span>T</span></a>'), [])

    def test_anchor_with_img_alt_is_ok(self):
        self.assertEqual(a11y.anchor_issues('<a href="/x"><img alt="logo" src="/l.svg"></a>'), [])


@unittest.skipUnless((ROOT / "dist" / "index.html").exists(), "needs `npm run build` first")
class TestA11yOnBuiltSite(unittest.TestCase):
    def test_a11y_py_passes(self):
        r = subprocess.run([sys.executable, "scripts/a11y.py"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout[-2000:])


if __name__ == "__main__":
    unittest.main()