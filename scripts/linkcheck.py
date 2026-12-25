#!/usr/bin/env python3
"""linkcheck.py — 链接巡检：把主站会跳出去的链接逐个打一遍，写一份报告。

用法（先 `python scripts/sync.py` 拿到快照）：
    python scripts/linkcheck.py
    GITHUB_TOKEN=ghp_xxx python scripts/linkcheck.py   # 可选

查什么（全部来自 src/data/snapshot.json + src/data/site.json）：
  - 主站自身            https://xyykmkefke.github.io/
  - 每个列表项目的仓库   https://github.com/<login>/<name>
  - 每个有 Pages 的演示  https://<login>.github.io/<name>/

写到 docs/research/链接巡检-<YYYY-MM-DD>.md（当天覆盖）。任一链接非 2xx/3xx → 退出码 1。
"""
from __future__ import annotations

import json
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SNAP = ROOT / "src" / "data" / "snapshot.json"
SITE = ROOT / "src" / "data" / "site.json"
OUT_DIR = ROOT / "docs" / "research"
CST = timezone(timedelta(hours=8))
UA = "xyykmkefke-github-io-linkcheck (+https://xyykmkefke.github.io/)"


def probe(url: str) -> tuple[int, str, int]:
    """HEAD 先行，非 2xx/3xx 再 GET。返回 (status, final_url, ms)。"""
    openers = [
        urllib.request.build_opener(),  # 系统代理（如有）——直连到 raw.githubusercontent 常被挡
        urllib.request.build_opener(urllib.request.ProxyHandler({})),  # 直连备用
    ]
    last = "no attempt"
    t_all = time.perf_counter()
    for method in ("HEAD", "GET"):
        for op in openers:
            req = urllib.request.Request(url, method=method)
            req.add_header("User-Agent", UA)
            t0 = time.perf_counter()
            try:
                with op.open(req, timeout=25) as r:
                    ms = int((time.perf_counter() - t0) * 1000)
                    return r.status, r.geturl(), ms
            except urllib.error.HTTPError as e:
                ms = int((time.perf_counter() - t0) * 1000)
                if method == "GET":
                    return e.code, url, ms
                last = f"HEAD {e.code}"
                break  # HEAD 不给 → 换 GET
            except Exception as e:  # noqa: BLE001 — 巡检要记下一切失败
                last = f"{type(e).__name__}: {e}"
    return 0, url, int((time.perf_counter() - t_all) * 1000)  # 真实耗时，不是 0


def main() -> int:
    if not SNAP.exists() or not SITE.exists():
        print("missing data files; run scripts/sync.py first")
        return 1
    snap = json.loads(SNAP.read_text(encoding="utf-8"))
    site = json.loads(SITE.read_text(encoding="utf-8"))
    login = snap["user"]["login"]
    projects = [r for r in snap["repos"] if r["name"] not in site.get("exclude", [])]

    targets: list[tuple[str, str, str]] = []
    targets.append(("site", "main site", f"https://{login}.github.io/"))
    for r in projects:
        targets.append(("repo", r["name"], f"https://github.com/{login}/{r['name']}"))
    for r in projects:
        if r.get("has_pages"):
            targets.append(("demo", r["name"], f"https://{login}.github.io/{r['name']}/"))

    def run(t: tuple[str, str, str]) -> dict:
        kind, label, url = t
        status, final, ms = probe(url)
        print(f"{status or 'ERR':>4}  {ms:>5} ms  {kind:<8} {url}", flush=True)
        return {"kind": kind, "label": label, "url": url, "status": status, "final": final, "ms": ms}

    with ThreadPoolExecutor(max_workers=6) as pool:
        rows = list(pool.map(run, targets))

    # 抖动重试：首轮非 2xx/3xx 的链接串行再打一轮（实测 2026-12-25：并发 6 时 5 条 SSL 握手超时，单独复测 200）
    bad_idx = [i for i, r in enumerate(rows) if not (200 <= r["status"] < 400)]
    if bad_idx:
        print(f"[retry] {len(bad_idx)} link(s) failed, retrying once: {', '.join(rows[i]['label'] for i in bad_idx)}", flush=True)
        time.sleep(3)
        with ThreadPoolExecutor(max_workers=3) as pool:
            again = list(pool.map(run, [targets[i] for i in bad_idx]))
        for i, r in zip(bad_idx, again):
            rows[i] = r

    bad = [x for x in rows if not (200 <= x["status"] < 400)]
    now = datetime.now(CST)
    date = now.strftime("%Y-%m-%d")
    lines = [
        f"# 链接巡检 · {date}",
        "",
        f"- 运行：{now.strftime('%Y-%m-%d %H:%M')} (Asia/Shanghai) · `scripts/linkcheck.py`",
        f"- 对象：主站 1 · 仓库 {sum(1 for x in rows if x['kind'] == 'repo')} · 演示 {sum(1 for x in rows if x['kind'] == 'demo')}，共 {len(rows)} 条",
        f"- 结果：**{'全部正常' if not bad else str(len(bad)) + ' 条异常'}**（2xx/3xx 算过；先 HEAD，失效再 GET）",
        "",
    ]
    if bad:
        lines += ["## 异常", "", "| 类型 | 名字 | URL | 状态 |", "|---|---|---|---|"]
        for x in bad:
            lines.append(f"| {x['kind']} | `{x['label']}` | {x['url']} | {x['status'] or 'ERR'} |")
        lines.append("")
    lines += ["## 明细", "", "| 类型 | 名字 | 状态 | 耗时 ms | URL |", "|---|---|---|---|---|"]
    for x in rows:
        lines.append(f"| {x['kind']} | `{x['label']}` | {x['status'] or 'ERR'} | {x['ms']} | {x['url']} |")
    lines += ["", "> 只测可达性（HTTP 状态），不判断页面内容。可结合 `scripts/check.py`（产物门禁）一起看。", ""]

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUT_DIR / f"链接巡检-{date}.md"
    out.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"\nreport: {out.relative_to(ROOT)}")
    print(f"checked {len(rows)} · bad {len(bad)}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())