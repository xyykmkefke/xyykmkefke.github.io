#!/usr/bin/env python3
"""a11y.py — 无障碍 / 对比度审计（WCAG 2.x 对比度 + dist 静态断言）

用法（先 `npm run build`）：
    python scripts/a11y.py             # 只打结果，退出码 = 失败数 > 0 ? 1 : 0
    python scripts/a11y.py --report    # 另写 docs/research/无障碍审计-<今天>.md

两类检查：
  C*  对比度：读 src/styles/global.css 的颜色 token（light + dark 合并级联），
      按页面实际用到的 前景/背景 对算 WCAG 相对亮度对比度。
      正文 4.5:1；焦点环、列表符、下划线这类非文字 3:1；细线只报告不设门。
  A*  静态断言：对 dist/ 里每一页 HTML：
      lang / title / 唯一 h1 / 标题不跳级 / <main id="main"> + skip link /
      每个 <a> 有可读文字 / 每个 <nav> 有 aria-label / <img> 必须有 alt /
      target=_blank 必须 rel=noopener / CSS 有 :focus-visible 与 prefers-reduced-motion
"""
from __future__ import annotations

import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSS = ROOT / "src" / "styles" / "global.css"
DIST = ROOT / "dist"
REPORT_DIR = ROOT / "docs" / "research"
CST = timezone(timedelta(hours=8))

# 正文 / UI 用的 前景·背景 对（阈值：4.5 正文文字，3.0 非文字焦点指示）
TEXT_PAIRS = [
    ("正文 ink / bg", "ink", "bg", 4.5),
    ("次要文字 muted / bg", "muted", "bg", 4.5),
    ("卡片标题 ink / card", "ink", "card", 4.5),
    ("卡片说明 muted / card", "muted", "card", 4.5),
    ("skip link：bg / ink", "bg", "ink", 4.5),
    ("黄块文字 on-accent / accent", "on-accent", "accent", 4.5),
    ("藏青块文字 paper / navy", "paper", "navy", 4.5),
]
# 装饰色：2026-12-25 起对列表符与下划线设门 3:1；细线只报告不设门
DECOR_PAIRS = [
    ("列表符 decor / bg", "decor", "bg", 3.0),
    ("链接下划线 blue / bg", "blue", "bg", 3.0),
    ("细线 line / card", "line", "card", None),
]

VAR_RE = re.compile(r"--([\w-]+)\s*:\s*(#[0-9a-fA-F]{3,8})\s*;")
HTML_TAG_RE = re.compile(r"<[^>]+>")


# --------------------------- 对比度 ---------------------------


def _lin(c: float) -> float:
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def luminance(hex_color: str) -> float:
    h = hex_color.lstrip("#")
    if len(h) == 3:
        h = "".join(ch * 2 for ch in h)
    r, g, b = (int(h[i : i + 2], 16) / 255 for i in (0, 2, 4))
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def contrast_ratio(a: str, b: str) -> float:
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def _brace_block(text: str, open_idx: int) -> str:
    depth = 0
    for i in range(open_idx, len(text)):
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                return text[open_idx + 1 : i]
    raise ValueError("unbalanced braces in CSS")


def _root_block(text: str) -> str:
    m = re.search(r":root\s*\{", text)
    if not m:
        raise ValueError("no :root block")
    return _brace_block(text, text.index("{", m.start()))


def parse_tokens(css: str) -> dict[str, dict[str, str]]:
    """颜色 token：{'light': {...}, 'dark': {...}}。
    dark 已把 light 里没有被覆盖的变量合并进来（CSS 级联语义）。"""
    i = css.find("@media (prefers-color-scheme: dark)")
    if i == -1:
        raise ValueError("no dark media block")
    light = dict(VAR_RE.findall(_root_block(css[:i])))
    dark_over = dict(VAR_RE.findall(_root_block(css[i:])))
    return {"light": light, "dark": {**light, **dark_over}}


def focus_outline_token(css: str) -> str | None:
    """`:focus-visible` 那条独立的 outline 规则用的颜色变量（如 accent / ink）。"""
    for m in re.finditer(r":focus-visible[^{}]*\{([^{}]*)\}", css):
        mm = re.search(r"outline\s*:[^;]*var\(--([\w-]+)\)", m.group(1))
        if mm:
            return mm.group(1)
    return None


# --------------------------- HTML 静态断言 ---------------------------


def _text(fragment: str) -> str:
    return re.sub(r"\s+", " ", HTML_TAG_RE.sub(" ", fragment)).strip()


def anchor_issues(html: str) -> list[str]:
    """每个 <a> 必须有可读文字（或 aria-label）；返回问题列表。"""
    bad: list[str] = []
    for m in re.finditer(r"<a\b([^>]*)>(.*?)</a>", html, re.S):
        attrs, inner = m.group(1), m.group(2)
        if re.search(r'aria-label\s*=\s*"[^"]+"', attrs):
            continue
        if _text(inner) or re.search(r"<img[^>]+alt=\"[^\"]+\"", inner):
            continue
        href = re.search(r'href\s*=\s*"([^"]*)"', attrs)
        bad.append(href.group(1) if href else "(no href)")
    return bad


def heading_levels(html: str) -> list[int]:
    return [int(x) for x in re.findall(r"<h([1-6])\b", html)]


def headings_skip(levels: list[int]) -> bool:
    """标题层级是否跳级（h1 → h3 这种）。空列表 / 不以 1 开头也算不合格。"""
    if not levels or levels[0] != 1:
        return True
    return any(b > a + 1 for a, b in zip(levels, levels[1:]))


# --------------------------- 主流程 ---------------------------


def main() -> int:
    report = "--report" in sys.argv
    css = CSS.read_text(encoding="utf-8")
    tokens = parse_tokens(css)

    fails: list[str] = []
    warnings: list[str] = []
    lines: list[str] = []

    def check(name: str, cond: bool, detail: str = "") -> None:
        lines.append(f"[{'PASS' if cond else 'FAIL'}] {name}" + (f" — {detail}" if detail and not cond else ""))
        if not cond:
            fails.append(name)

    def warn(name: str, cond: bool, detail: str = "") -> None:
        lines.append(f"[{'PASS' if cond else 'WARN'}] {name}" + (f" — {detail}" if detail and not cond else ""))
        if not cond:
            warnings.append(name)

    # ---- C：对比度 ----
    contrast_rows: list[tuple[str, str, str, float | None, str, str]] = []
    for theme in ("light", "dark"):
        t = tokens[theme]
        for label, fg, bg, ratio_min in TEXT_PAIRS:
            r = contrast_ratio(t[fg], t[bg])
            ok = r >= ratio_min
            check(f"C 对比度 {theme} · {label} ({t[fg]} on {t[bg]}) {r:.2f} >= {ratio_min}", ok)
            contrast_rows.append((label, f"{t[fg]} / {t[bg]}", theme, r, f"{ratio_min}", "PASS" if ok else "FAIL"))
        # 焦点环：颜色取 CSS 里 :focus-visible 实际用的 token
        tok = focus_outline_token(css) or "accent"
        r = contrast_ratio(t[tok], t["bg"])
        ok = r >= 3.0
        check(f"C 对比度 {theme} · 焦点环 {tok} / bg ({t[tok]} on {t['bg']}) {r:.2f} >= 3", ok)
        contrast_rows.append(("焦点环（非文字）", f"{t[tok]} / {t['bg']}", theme, r, "3.0", "PASS" if ok else "FAIL"))
        for label, fg, bg, ratio_min in DECOR_PAIRS:
            r = contrast_ratio(t[fg], t[bg])
            if ratio_min is None:
                contrast_rows.append((f"{label}（装饰，不设门）", f"{t[fg]} / {t[bg]}", theme, r, "—", "info"))
            else:
                ok = r >= ratio_min
                check(f"C 对比度 {theme} · {label} ({t[fg]} on {t[bg]}) {r:.2f} >= {ratio_min}", ok)
                contrast_rows.append((label, f"{t[fg]} / {t[bg]}", theme, r, f"{ratio_min}", "PASS" if ok else "FAIL"))

    # ---- A：CSS 侧 ----
    check("A CSS 有 :focus-visible 规则", ":focus-visible" in css)
    check("A CSS 有 prefers-reduced-motion 降级", "prefers-reduced-motion" in css)
    check("A 焦点环用 token 而非写死颜色", focus_outline_token(css) is not None)

    # ---- A：dist 每页 ----
    pages = sorted(DIST.rglob("*.html"))
    if not pages:
        print("missing dist/*.html; run `npm run build` first")
        return 1

    for p in pages:
        rel = p.relative_to(DIST).as_posix()
        h = p.read_text(encoding="utf-8")
        check(f"A {rel} · <html lang>", bool(re.search(r'<html[^>]*\blang="[a-zA-Z-]+"', h)))
        check(f"A {rel} · <title> 非空", bool(re.search(r"<title>[^<]+</title>", h)))
        lv = heading_levels(h)
        check(f"A {rel} · 恰有 1 个 <h1>", lv.count(1) == 1, f"h1 x{lv.count(1)}")
        check(f"A {rel} · 标题不跳级", not headings_skip(lv), str(lv))
        check(f"A {rel} · 恰有 1 个 <main>", len(re.findall(r"<main\b", h)) == 1)
        check(f"A {rel} · 有 skip link → #main", 'class="skip"' in h and 'href="#main"' in h and 'id="main"' in h)
        bad_a = anchor_issues(h)
        check(f"A {rel} · 每个 <a> 有可读文字", not bad_a, "; ".join(bad_a[:5]))
        navs = re.findall(r"<nav\b[^>]*>", h)
        check(f"A {rel} · 每个 <nav> 有 aria-label", all("aria-label=" in n for n in navs), str(len(navs)))
        imgs = re.findall(r"<img\b[^>]*>", h)
        check(f"A {rel} · <img> 都有 alt", all("alt=" in i for i in imgs), f"{len(imgs)} img")
        blank = re.findall(r'<a\b[^>]*target="_blank"[^>]*>', h)
        check(f"A {rel} · target=_blank 带 noopener", all("noopener" in b for b in blank))

    # ---- 输出 ----
    print("\n".join(lines))
    print()
    print(f"{len(lines)} checks · {len(fails)} failed · {len(warnings)} warnings · {len(pages)} pages")

    if report:
        REPORT_DIR.mkdir(parents=True, exist_ok=True)
        now = datetime.now(CST)
        day = now.strftime("%Y-%m-%d")
        out = REPORT_DIR / f"无障碍审计-{day}.md"
        md = [f"# 无障碍 / 对比度审计 · {day}", ""]
        md.append(f"- 运行：{now.strftime('%Y-%m-%d %H:%M')} (Asia/Shanghai) · `scripts/a11y.py --report`")
        md.append(f"- 对象：`dist/` {len(pages)} 页 HTML + `src/styles/global.css` 颜色 token（light / dark）")
        md.append(f"- 结果：**{len(lines) - len(fails) - len(warnings)} / {len(lines)} PASS** · {len(fails)} failed · {len(warnings)} warnings")
        md.append("")
        md.append("## 对比度（WCAG 2.x 相对亮度）")
        md.append("")
        md.append("| 对 | 颜色 | 主题 | 对比度 | 阈值 | 结果 |")
        md.append("|---|---|---|---|---|---|")
        for label, col, theme, r, th, res in contrast_rows:
            md.append(f"| {label} | `{col}` | {theme} | **{r:.2f}** | {th} | {res} |")
        md.append("")
        md.append("## 静态断言")
        md.append("")
        md.append("<details><summary>展开 " + str(len(lines)) + " 条</summary>")
        md.append("")
        md.append("```")
        md.extend(lines)
        md.append("```")
        md.append("</details>")
        md.append("")
        out.write_text("\n".join(md), encoding="utf-8")
        print(f"report: {out.relative_to(ROOT)}")

    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())