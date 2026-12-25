#!/usr/bin/env python3
"""sync.py — 拉 GitHub 公开数据 → src/data/snapshot.json

唯一联网的一步。之后 `npm run build` 只读快照，离线可重建。

用法：
    python scripts/sync.py
    GITHUB_TOKEN=ghp_xxx python scripts/sync.py   # 可选，放宽 60 次/小时匿名限额

只写 src/data/snapshot.json 这一个文件；不碰别的。
"""
from __future__ import annotations

import json
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "src" / "data" / "snapshot.json"
USER = "xyykmkefke"
CST = timezone(timedelta(hours=8))

API = f"https://api.github.com/users/{USER}"
REPOS = f"https://api.github.com/users/{USER}/repos?per_page=100&sort=pushed"


def fetch(url: str, token: str | None) -> object:
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", "xyykmkefke-github-io-sync")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    # 出口 IP 会轮换：代理与直连各试几轮（任一通就行）
    openers = [
        urllib.request.build_opener(urllib.request.ProxyHandler({})),  # 直连
        urllib.request.build_opener(),  # 系统代理（如有）
    ]
    last: Exception | None = None
    for attempt in range(8):
        for op in openers:
            try:
                with op.open(req, timeout=30) as r:
                    return json.loads(r.read().decode("utf-8"))
            except urllib.error.HTTPError as e:
                if e.code == 403 and "rate limit" in e.read().decode("utf-8", "ignore"):
                    last = e
                    continue
                sys.exit(f"GitHub API {e.code} on {url}: {e.reason}")
            except urllib.error.URLError as e:
                last = e
        time.sleep(2)
    sys.exit(f"failed after retries on {url}: {last}")


def slim_repo(r: dict) -> dict:
    return {
        "name": r["name"],
        "description": (r.get("description") or "").strip(),
        "language": r.get("language") or "",
        "archived": bool(r.get("archived")),
        "has_pages": bool(r.get("has_pages")),
        "homepage": (r.get("homepage") or "").strip(),
        "pushed_at": (r.get("pushed_at") or "")[:10],
        "stars": int(r.get("stargazers_count") or 0),
        "topics": list(r.get("topics") or []),
    }


def main() -> None:
    token = os.environ.get("GITHUB_TOKEN")
    user = fetch(API, token)
    repos: list = []
    page = 1
    while True:  # per_page=100：翻页拉取，避免仓库数过百时静默截断
        batch = fetch(f"{REPOS}&page={page}", token)
        if not isinstance(batch, list):
            sys.exit("unexpected repos payload")
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    if not isinstance(user, dict) or "login" not in user:
        sys.exit("unexpected user payload")

    slim = [slim_repo(r) for r in repos if not r.get("fork")]
    slim.sort(key=lambda x: (x["pushed_at"], x["name"]), reverse=True)

    snapshot = {
        "schema": 1,
        "collected_at": datetime.now(CST).strftime("%Y-%m-%d"),
        "collector": "scripts/sync.py",
        "source": API,
        "user": {
            "login": user["login"],
            "name": user.get("name") or "",
            "bio": " ".join((user.get("bio") or "").split()),
            "created_at": (user.get("created_at") or "")[:10],
            "public_repos": int(user.get("public_repos") or 0),
            "followers": int(user.get("followers") or 0),
        },
        "repos": slim,
    }

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    n_pages = sum(1 for r in slim if r["has_pages"])
    n_arch = sum(1 for r in slim if r["archived"])
    print(f"snapshot written: {OUT.relative_to(ROOT)}")
    print(f"  collected_at={snapshot['collected_at']}  repos={len(slim)}  pages={n_pages}  archived={n_arch}")


if __name__ == "__main__":
    main()