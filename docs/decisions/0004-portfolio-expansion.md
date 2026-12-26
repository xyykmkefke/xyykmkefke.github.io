# ADR 0004 · 作品集加厚（三条轴 + 中文版 + 可选增强）

- 状态：**已采纳**（2026-12-25 用户「继续 都做」）
- 日期：2026-12-25
- 决策者：用户（xyykmkefke）
- 关联：ADR 0001 / 0002 / 0003；`docs/research/` 决策调研

## 背景

v0.4 视觉方向落定后，用户选择把之前列出的「毛坯 → 作品集」三条轴与全部可选项**一次都做**，同时保持 ADR 0001–0003 的底座（纯静态、0 JS、离线重建、自托管字体、藏青黄纸白）。

## 决定（六条线）

| 线 | 落地内容 |
|---|---|
| **证据向** | `deploy.yml` 接入 `python3 scripts/evidence.py`（上游 claim 失效即阻断部署）；6 条单词级 needle 加固为 ≥16 字符 README 原文连续片段，34/34 ok；详情页 Evidence 段补 `README ↗` 出处链接；`check.py` G11 加证据时效 WARN（默认 30 天） |
| **系统向** | `deploy.yml` 加 `npm audit --audit-level=high`；`check.py` G4 改为精确页面集合断言、G5 扫 dist CSS 外链与协议相对 URL、G9 占位符扩展（`{title}`/`TODO`/`FIXME`/`TBD`/`{{`）；新增 5 条单元测试（46 条全过） |
| **独立向** | 新增 `/browse/`（按状态/语言/主题分组索引）与 `/about/`（原则 / 关于本站 / 版本说明），纯静态 0 JS；导航接入；`sitemap.xml` 与 `check.py` G4/G13 同步 |
| **中文版** | 新增 `/zh/` 静态中文首页、`/zh/p/<name>/` 21 页中文详情、`/zh/browse/`、`/zh/about/`；文案在 `src/data/site.zh.json` + `src/data/ui.json`；语言切换为纯链接（0 JS）；`lang="zh-CN"`、hreflang 交替链接；英文仍为默认主语言（`/`） |
| **og:image** | 自制纯排版 `public/og-card.svg` + `og-card.png`（1200×630，藏青黄，零外部资源）；`Base.astro` 加 `og:image` / `twitter:image`（`summary_large_image`），`check.py` G14 核验 |
| **装饰色对比度** | 链接下划线 `--blue` 改 `#4d7fc4`（浅色 3.66:1 / 暗色 3.59:1）、列表符 `--decor` 改 `#a56d00`（浅色 3.93:1 / 暗色 3.34:1），`a11y.py` 对两者设门 3:1（细线仍只报告）；原 1.72 / 2.34 的装饰色问题消除 |

## 不变

纯静态 · 0 JS（仅 ld+json 数据块）· 离线可重建 · 自托管字体 · 明暗双主题 · 精选 5 张 · 21 个项目 · 不显示星数 · 英文默认主语言 · 手动 `sync.py` → commit。

## 落地核验（2026-12-25）

- `npm run build` **49 页**（英中首页 + 42 详情页 + browse/about ×2 + 404）；`check.py` G1–G14 全过；`npm test` **46 条**；`npm run a11y` **513 条 0 failed 0 warnings**；`evidence.py` **34/34 ok**；`npm audit` 0。
- 复核期间 `evidence.py` 又抓到 `evolve-compiler` 上游 README 升至 v1.4.0 / 71/71 测试 → 更新 claim 与 needle（现 71/71），证明 CI 证据门禁有效。
- 截图复核：中文首页明/暗、中文详情、browse、about（暗）、英文首页、og 卡。

## 后续（v0.5.1，2026-12-25）

- 上文「21 个项目 / 49 页 / 46 tests / 513 a11y / 34 claims」为 v0.5 当时的实测值；v0.5.1 刷新快照后新增 `level-forge`（归档仓），v0.5.4 增加 1 条单测；现为 22 个项目 / 51 页 / 50 tests / 533 a11y / 36 claims（v0.5.7 起 6 条证据改为不绑定版本号的稳定原文）。
- 新增 `check.py` G15（逐页 hreflang 自引用 + 对偶页存在 + 404 不输出）与 G16（唯一 title + og:locale）；`sitemap.xml` 每条 url 加 `lastmod` 与 `xhtml:link` 语言对偶。
