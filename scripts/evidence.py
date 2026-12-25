#!/usr/bin/env python3
"""evidence.py — 核验 src/data/evidence.json 里每条 claim 的原文 needle 是否还在该仓 README 中。

用法：
    python scripts/evidence.py
    GITHUB_TOKEN=ghp_xxx python scripts/evidence.py   # 可选（读 API 备用通道时有用）

做法：对每个有 claim 的仓库读 README.md（raw.githubusercontent 优先，GitHub API 备用），
把每条 needle 是否出现在原文里写回 evidence.json 的 `ok`，并把顶层 `checked_at` 写成今天。
任一 claim 失效 → 退出码 1（要么更新 claim，要么从 evidence.json 删掉它）。
"""
from __future__ import annotations

import json
import os
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EVIDENCE = ROOT / "src" / "data" / "evidence.json"
SNAP = ROOT / "src" / "data" / "snapshot.json"
CST = timezone(timedelta(hours=8))


def get_text(url: str, token: str | None = None) -> str | None:
    req = urllib.request.Request(url)
    req.add_header("User-Agent", "xyykmkefke-github-io-evidence")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    openers = [
        urllib.request.build_opener(),  # 系统代理（如有）——直连到 raw.githubusercontent 常被挡
        urllib.request.build_opener(urllib.request.ProxyHandler({})),  # 直连备用
    ]
    for _ in range(4):
        for op in openers:
            try:
                with op.open(req, timeout=25) as r:
                    return r.read().decode("utf-8", "replace")
            except urllib.error.HTTPError as e:
                if e.code == 404:
                    return None
            except Exception:  # noqa: BLE001
                pass
        time.sleep(1)
    return None


def fetch_readme(login: str, repo: str, token: str | None) -> str | None:
    text = get_text(f"https://raw.githubusercontent.com/{login}/{repo}/HEAD/README.md")
    if text is not None:
        return text
    text = get_text(f"https://api.github.com/repos/{login}/{repo}/readme", token)
    if text and text.lstrip().startswith("{"):  # JSON 响应的 content 是 base64
        import base64

        try:
            text = base64.b64decode(json.loads(text).get("content", "")).decode("utf-8", "replace")
        except Exception:  # noqa: BLE001
            return None
    return text


def main() -> int:
    if not EVIDENCE.exists():
        print("missing src/data/evidence.json")
        return 1
    ev = json.loads(EVIDENCE.read_text(encoding="utf-8"))
    login = "xyykmkefke"
    if SNAP.exists():
        login = json.loads(SNAP.read_text(encoding="utf-8"))["user"]["login"]
    token = os.environ.get("GITHUB_TOKEN")

    repos = list(ev.get("repos", {}).keys())

    def fetch_all(names: list[str]) -> dict[str, str | None]:
        with ThreadPoolExecutor(max_workers=6) as pool:
            return dict(zip(names, pool.map(lambda r: fetch_readme(login, r, token), names)))

    texts = fetch_all(repos)
    # 单次抖动不该阻断发布：整轮重试最多 2 次（实测 2026-12-25 首轮 9/21 抓不到，第二轮全过）
    for attempt in range(1, 3):
        missing = [r for r in repos if texts.get(r) is None]
        if not missing:
            break
        print(f"[retry {attempt}] {len(missing)} README(s) not fetched, retrying: {', '.join(missing)}")
        time.sleep(3 * attempt)
        texts.update(fetch_all(missing))

    total = ok_n = 0
    bad: list[str] = []
    missed = False
    for repo in repos:
        claims = ev["repos"][repo]
        text = texts[repo]
        if text is None:
            print(f"[MISS] {repo}: README not fetched (previous ok state kept)")
            missed = True
            continue
        text = text.replace("\r\n", "\n")
        for c in claims:
            total += 1
            c["ok"] = c["needle"] in text
            if c["ok"]:
                ok_n += 1
            else:
                bad.append(f"{repo}: {c['claim']}")
                print(f"[FAIL] {repo}: needle not found → {c['needle']!r}")
    if missed:
        print("some READMEs could not be fetched; evidence.json left unchanged")
        return 1
    ev["checked_at"] = datetime.now(CST).strftime("%Y-%m-%d")
    EVIDENCE.write_text(json.dumps(ev, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"evidence checked: {ok_n}/{total} claims ok · {len(ev.get('repos', {}))} repos · {ev['checked_at']}")
    if bad:
        print(f"{len(bad)} claim(s) failed:")
        for b in bad:
            print("  -", b)
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())