# M0 · 立项核对清单（建仓前要拍板的事）

> 状态：**已拍板（2026-12-24，「全按建议来」）**。勾一项清一项，未拍板的不进入 M1。
> 技术栈 / 骨架 / 部署三项已于 2026-12-24 调研，结论与证据见 `docs/research/决策调研-技术栈-骨架-部署来源-2026-12-24.md`（下文带「→ 调研」）。
> **口径说明**：文中 22 仓 / 20 项 / 活跃 8 是 2026-12-24 拍板时数字；2026-12-26 现况为 **25 仓 / 22 项 / 活跃 9 / 13 archived / 8 live demos**，权威数据以 `src/data/snapshot.json`、`STATUS.md` 与 `README.md` 为准。

## 1. 仓与地址

- [x] 仓库名 `xyykmkefke.github.io`（用户名 + `.github.io`，全小写，一字不能差）
- [x] 可见性 Public（免费账号私有仓不发 Pages）
- [x] 建仓方式：~~用户在网页手建~~ → 2026-12-24 用户改口令 **「你来建仓」**：助手经 GitHub API 建仓（Public）并推送 `main`，Pages 切到 GitHub Actions ✔
- [x] 上线地址预期：`https://xyykmkefke.github.io/`

## 2. 技术栈（详见 `docs/decisions/0001-tech-stack.md`）

- [ ] 选 A：零依赖静态站（手写 HTML/CSS/JS + Python 标准库生成器）（→ 调研：推荐 A）
- [x] **选 B：Astro ✅ 2026-12-24 用户拍板**（→ 决策见 ADR 0001）
- [ ] 选 C：Vite + 任一框架
- [x] 部署来源：**GitHub Actions**（`withastro/action` 构建 → `upload-pages-artifact` → `deploy-pages`）；只发 `dist/`，`docs/` 不外露
- [x] Astro 版本钉死 `7.5.3`（`package-lock.json` 入库）—— 已落地

## 3. 首页信息架构

> 参考面：`.github.io` 同类 + **自购域名个人站**（已实测 15 站，见 `docs/research/参考站点-自购域名-2026-12-24.md`）。可学排版/结构，不学 Vercel/订阅/统计等外部服务。

- [x] 骨架：**B 的底子 + C 的精选区**（极简首屏 → 精选卡 5 张 → 全部项目列表 → Elsewhere）—— 2026-12-24 定
- [x] 首屏：`Deckard` + 一句话定位 + 2 个数字（Public repos 22 · Live demos 7）—— 实际落地（另加 `On GitHub since 2022`，三个数字）
- [x] 语言：**英文**；定位文案复用 Profile README 的身份句（"Local-first tools for anime, visual novels, light novels, game screenshots, and table diffs."）
- [x] 卡片字段：名称 · 一句话 · 语言 · Archived 标 · `Live demo →` · `Source →`
- [x] 精选 5 张（顺序如下，全部活跃 + Pages 200）：
  - [x] `bangumi-anime-library`
  - [x] `galgame-library`
  - [x] `light-novel-library`
  - [x] `cs2-schedule`
  - [x] `cyber-egg-memo`
  - [x] 第 6 位：**不设**（精选只 5 张）
- [x] 全部项目：20 个（排除 `xyykmkefke` 与 `.github`）；**活跃在前、归档在后**；7 个带 Pages 的在列表里都标 `Demo →`（含 archived 的 `neon-four2`、`local-sync`）

## 4. 数据与更新

- [x] 数据来源：GitHub REST API（`users/xyykmkefke` + `repos?per_page=100`）→ `scripts/sync.py` 写快照；文案/精选顺序在 `src/data/site.json` 手工覆盖（`summaries`）
- [x] 更新方式：**手动跑 sync → commit**（2026-12-24 定，与 profile 线一致；定时 Actions 可选、不急）——详见 `docs/维护与扩展.md`
  - 2026-12-25 v0.5.3 起 `deploy.yml` 增加**每周一 02:23 UTC（北京 10:23）定时刷新快照**：先 `sync.py` → 同一套门禁全过才提交 `snapshot.json` 并部署，门禁不过则不提交。手动 `sync.py` 与 `workflow_dispatch` 仍随时可用。
- [x] 快照落地位置：`src/data/snapshot.json`（提交入库，带 `collected_at`）
- [x] 页脚标注快照时间：**标**（"Snapshot collected 2026-12-24 · rebuilt offline from src/data/snapshot.json."）

## 5. 视觉

- [x] 沿用 profile 色：藏青 `#102948` · 黄 `#f1b014` · 纸白 `#eef3fa` · 蓝 `#6fa3e6`
- [x] 明暗双主题（`prefers-color-scheme`，自动；不做手动切换）
- [x] 素材复用：**不用/不复制 banner**（纯排版；只加一个自制 `public/favicon.svg`）
- [x] 2026-12-25 视觉更新（ADR 0003）：瑞士网格骨架 + 沿用本页藏青/黄/纸白/蓝 + 第 1 层票据细节（黄块索引、键帽链接、撕纸虚线）+ 自托管 Space Grotesk / IBM Plex Mono（`public/fonts/`，OFL）；明暗双主题、纯排版、0 JS 不变

## 6. 顺带要做的（M4，可在主站上线后一并做）

- [x] 主页 Website 字段填主站地址（第 2 层 ← 第 3 层）—— 用户 2026-12-24 23:16 手填（token 无 `user` scope，`PATCH /user` 404）；API 核 `blog` = `https://xyykmkefke.github.io/`
- [x] 给 `cyber-egg-memo`、`cs2-schedule` 补 homepage 字段（2026-12-24 23:10，均 200；两个 URL 实测 200）
- [x] Pinned 6 个仓库（2026-12-24 23:10 用 GraphQL `pinnedItems` 核：**已有 6 个**——bangumi-anime-library / galgame-library / light-novel-library / cs2-schedule / cyber-egg-memo / table-diff）
- [x] Sponsor / `FUNDING.yml`：**跳过**（2026-12-24 定）
