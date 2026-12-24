# STATUS

- 状态：**已上线 · M0–M4 完成 · v0.1 加厚中**（2026-12-24 23:02 起 <https://xyykmkefke.github.io/> 200；2026-12-25 00:10 起 22 页：首页 + 21 张项目详情页）
- 创建日期：2026-12-24
- 最后更新：2026-12-25 00:12
- 一句话说明：账号第 3 层「用户站」主入口（https://xyykmkefke.github.io/），把第 1 层 profile 与 7 个已上线项目站串成一张作品集门面
- 归档原因：无

## 阶段进度

| 阶段 | 内容 | 状态 |
|---|---|---|
| M0 | 立项：建工作文件夹、盘点账号现状（22 仓 / 7 个 Pages 在线 / 资料字段缺口） | **已完成**（2026-12-24，见 `docs/research/账号现状-2026-12-24.md`） |
| M1 | 拍板：技术栈（ADR 0001）、首页信息架构、精选项目清单与排序、明暗配色 | **已完成**（2026-12-24「全按建议来」；ADR 0002 记首页形态） |
| M2 | 首版：页面源文件 + 数据快照 + 构建脚本 + 校验（不联网可重建） | **已完成**（2026-12-24）：sync.py → snapshot.json → index.astro + 组件 + 全局样式 → `npm run build`（12.5 KB HTML + CSS，**0 JS**）→ check.py G1–G9 全过 |
| M3 | 上线：建 `xyykmkefke.github.io` 仓 → 开启 Pages（Source = GitHub Actions）→ push → 验 `https://xyykmkefke.github.io/` 200 + 资源引用 | **已完成**（2026-12-24 23:02）：API 建 Public 仓 → 推送 `main`（f654d2e）→ Pages 自动启用后被切到 `workflow` → 重跑 Deploy 成功 → 线上 12580 B 与本地 `dist/index.html` **逐字节一致**；`/favicon.svg` 200、`/_astro/index.qVyAVLoJ.css` 200；`/README.md` `/STATUS.md` `/package.json` 均 404（只发 `dist/`）；http→https 301 |
| M4 | 回填：把主页 Website 字段指向主站；给 `cyber-egg-memo` / `cs2-schedule` 补 homepage 字段 | **已完成**（2026-12-24 23:10–23:16）：homepage 2/2 已补（API 200）；Pinned = 6 个（用户早先手置）；Website 用户手填 `https://xyykmkefke.github.io/`（API 核 `blog` 已为该值）；Sponsor 跳过 |
| v0.1 | 加厚（用户「开工」）：① 链接巡检 ② 项目详情页 `/p/<name>/` ③ 证据字段 | **已完成**（2026-12-25 00:05–00:10）：`scripts/linkcheck.py` 29/29 全 200（并发 63s）；`/p/` 21 页（getStaticPaths 自快照；一句话 / Live demo / Source / Status·Language·Last push / Topics / Evidence / 上·下一项）；`src/data/evidence.json` 34 claims / 21 repos（英文 claim + 原文 needle，`scripts/evidence.py` 核验 34/34 ok，checked_at 2026-12-25）；`check.py` 扩到 G1–G11（全站无 script / 外域 / 详情页数 / 证据呈现） |

## 已知事实（2026-12-24 通过 GitHub API 核对）

- `xyykmkefke/xyykmkefke`（第 1 层）在，`master` 分支，README 8278 字节、assets 29 个。
- `xyykmkefke.github.io` 仓库 **2026-12-24 23:00 已建**（Public，默认分支 `main`）；23:02 起网址 200。
- 22 个公开仓库，7 个开了 Pages 且全部 200：`bangumi-anime-library`、`galgame-library`、`light-novel-library`、`neon-four2`、`local-sync`、`cs2-schedule`、`cyber-egg-memo`。
- `cyber-egg-memo`、`cs2-schedule` 的 homepage 字段为空；其余已填。
- 资料字段：Bio ✅、头像 ✅（定制 460×460）、Name=Deckard ✅；blog(Website) / company / location / social_accounts / twitter ❌；无 `FUNDING.yml`。
- 12 个仓库处于 Archived：`table-diff`、`indextts-ryo-recipe`、`eval-loop`、`gameshot-vault`、`neon-four2`、`genart-runtime`、`text2skeleton`、`agent-guard`、`local-sync`、`desktop-interaction-layer`、`webgpu-live-stage`、`webgpu-render-kernel`。
- 未核实（本机访问 github.com 页面被挡）：Pinned 是否已设、个人 Status、Achievements。

## 风险 / 待确认

1. **仓库名**：必须是 `xyykmkefke.github.io`、必须 Public，写错就降级成项目站（`/仓库名/`）。
2. **根路径已被抢占的错觉**：现有 7 个项目站走的是 `xyykmkefke.github.io/<仓库名>/`，用户站占根路径 `/`，两者不冲突，但要在主站里给它们留链接。
3. **Archived 项目**：置顶/展示时会出现灰色 Archived 标签，建议卡片上标注状态或改选活跃项目。
4. ~~**建仓授权**~~：2026-12-24 用户说「你来建仓」→ 已建。⚠️ 遗留：`gh auth token` 仍可被本工作区读到（`gh auth status` 却报未登录）；推完曾把 token 写进 `.git/config` 的 branch.main.remote，已改回 `origin` 并确认 `.git/` 无 `gho_` 残留。
5. **数据时效**：第 1 层已于 2026-12-21 冻结（上游 pipeline 归档），主站若自动拉数据需自己调 API，不复用旧快照。

## 更新记录

- 2026-12-24：建工作文件夹（独立 git 仓，`main`，初始 commit）；落盘 README / STATUS / M0-checklist / ADR 0001（提议中）/ 账号现状快照。
- 2026-12-24：决策调研完成（技术栈 / 首页骨架 / 部署来源）→ `docs/research/决策调研-技术栈-骨架-部署来源-2026-12-24.md`；ADR 0001 补调研证据；M0 清单标上推荐项（待拍板）。
- 2026-12-24 22:41：**用户拍板技术栈 = B · Astro**；ADR 0001 改「已采纳」；M0 §2 勾 B；Astro 脚手架落地（package.json / astro.config.mjs / `src/pages/index.astro` 占位页），`astro build` 验证通过。
- 2026-12-24 22:45：写进 `docs/维护与扩展.md`（更新节奏：不用勤更新、内容驱动；拓展清单：文件即路由/内容集合/组件/双语/群岛…）；M0 §4 勾「更新方式 = 手动 sync → commit」与快照落地 `src/data/snapshot.json`。
- 2026-12-24 22:49：用户「全按建议来」→ M0 清单全勾（ADR 0002）；首版首页写完：`scripts/sync.py`（拉 API → snapshot.json，22 仓 / 7 pages / 12 archived，collected_at 2026-12-24）、`src/data/site.json`（精选 5 + 20 条英文一句话）、`Base.astro` / `ProjectCard.astro` / `index.astro` / `global.css` / `favicon.svg`；`scripts/check.py` G1–G9 全过；`.github/workflows/deploy.yml` 写好（withastro/action@v6 → check → deploy-pages@v5）。截图抽查：1280（明/暗）+ 600 → ok。

- 2026-12-24 23:00–23:02：**建仓并上线**——用户「你来建仓」；API `POST /user/repos` 建 `xyykmkefke/xyykmkefke.github.io`（Public，description/homepage 已填）→ 推 `main`（f654d2e，26 文件）→ GitHub 自动开 Pages 为 legacy（branch 直发，先出了一版 Jekyll 的 README 页）→ `PUT /pages {"build_type":"workflow"}` 切 Actions → 首跑成功但被 legacy 抢跑 → `workflow_dispatch` 重跑 Deploy 成功 → 线上与本地 `dist/index.html` 逐字节一致（12580 B）；详见 `docs/research/上线记录-2026-12-24.md`。
- 2026-12-24 23:06–23:10：**M4 回填**——用户「继续」。`PATCH /repos/.../cyber-egg-memo`、`cs2-schedule` 的 `homepage` 设为 `https://xyykmkefke.github.io/<repo>/`（均 200，两个 URL 实测 200）；GraphQL `user.pinnedItems` 核出 **Pinned 已有 6 个**（bangumi-anime-library / galgame-library / light-novel-library / cs2-schedule / cyber-egg-memo / table-diff）；`PATCH /user {"blog":...}` → **404（token 无 `user` scope）**，Website 字段留给你在网页 Profile → Edit profile → Website 填 `https://xyykmkefke.github.io/`。
- 2026-12-24 23:09：重跑 `sync.py`（带 token）→ 快照变 **24 仓 / 8 pages / 12 archived**：新增 `xyykmkefke.github.io`（本站自己）与 `evolve-compiler`（你新推的项目）。修正：`site.json` exclude 加本站自身 → 列表 21 行；`liveDemos` 改为按 `projects` 计数 → **7**（不是 8）；给 `evolve-compiler` 补英文一句话；`check.py` G7 的 `pages_n` 同口径改。build + check 全过；抽查 1280 截图正常（24 / 7 / 2022、21 行）。
- 2026-12-24 23:16：用户「ok了」→ 手填 Website 完成；`GET /user` 与 `GET /users/xyykmkefke` 的 `blog` 均为 `https://xyykmkefke.github.io/` → **M4 完结，三层全通**。
- 2026-12-25 00:00–00:12：**v0.1 加厚**——用户「开工」（承接上一轮建议 ① 链接巡检 ② 项目详情页 ③ 证据字段）。① `scripts/linkcheck.py`：主站 1 + 仓库 21 + 演示 7 = 29 条，HEAD→GET，并发 6，全 200 → `docs/research/链接巡检-2026-12-25.md`（首跑串行 6 min，改并发 63 s；opener 顺序改为系统代理优先——直连 raw.githubusercontent 30 s 超时）。② `src/pages/p/[name].astro` + `SiteHeader.astro` / `SiteFooter.astro`（首页与详情页共用）；首页卡片与列表的名字改链到详情页，列表每行加 `repo ↗`；CSS 加详情页段。③ `src/data/evidence.json`（21 仓 34 条 claim，含 7 条中文 needle 原文）+ `scripts/evidence.py`（并发 6 抓 README，needle in text → ok + checked_at）；首跑 5 min20 s 超时 → 改并发 + 代理优先后 3 s 全过。`npm run build` 22 页 418 ms；`check.py` G1–G11 全过；截图 1280 首页 / 详情、600 详情 = ok；commit → Actions → 线上复核。
