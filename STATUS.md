# STATUS

- 状态：**首版已写完、构建通过，待建仓上线**（2026-12-24；M1 拍板完成 · M2 首版完成 · M3 未开始）
- 创建日期：2026-12-24
- 最后更新：2026-12-24 23:05
- 一句话说明：账号第 3 层「用户站」主入口（https://xyykmkefke.github.io/），把第 1 层 profile 与 7 个已上线项目站串成一张作品集门面
- 归档原因：无

## 阶段进度

| 阶段 | 内容 | 状态 |
|---|---|---|
| M0 | 立项：建工作文件夹、盘点账号现状（22 仓 / 7 个 Pages 在线 / 资料字段缺口） | **已完成**（2026-12-24，见 `docs/research/账号现状-2026-12-24.md`） |
| M1 | 拍板：技术栈（ADR 0001）、首页信息架构、精选项目清单与排序、明暗配色 | **已完成**（2026-12-24「全按建议来」；ADR 0002 记首页形态） |
| M2 | 首版：页面源文件 + 数据快照 + 构建脚本 + 校验（不联网可重建） | **已完成**（2026-12-24）：sync.py → snapshot.json → index.astro + 组件 + 全局样式 → `npm run build`（12.5 KB HTML + CSS，**0 JS**）→ check.py G1–G9 全过 |
| M3 | 上线：建 `xyykmkefke.github.io` 仓 → 开启 Pages（Source = GitHub Actions）→ push → 验 `https://xyykmkefke.github.io/` 200 + 资源引用 | 未开始（**等用户手建空仓**；workflow 已写好） |
| M4 | 回填：把主页 Website 字段指向主站；给 `cyber-egg-memo` / `cs2-schedule` 补 homepage 字段 | 未开始 |

## 已知事实（2026-12-24 通过 GitHub API 核对）

- `xyykmkefke/xyykmkefke`（第 1 层）在，`master` 分支，README 8278 字节、assets 29 个。
- `xyykmkefke.github.io` 仓库不存在，网址 404。
- 22 个公开仓库，7 个开了 Pages 且全部 200：`bangumi-anime-library`、`galgame-library`、`light-novel-library`、`neon-four2`、`local-sync`、`cs2-schedule`、`cyber-egg-memo`。
- `cyber-egg-memo`、`cs2-schedule` 的 homepage 字段为空；其余已填。
- 资料字段：Bio ✅、头像 ✅（定制 460×460）、Name=Deckard ✅；blog(Website) / company / location / social_accounts / twitter ❌；无 `FUNDING.yml`。
- 12 个仓库处于 Archived：`table-diff`、`indextts-ryo-recipe`、`eval-loop`、`gameshot-vault`、`neon-four2`、`genart-runtime`、`text2skeleton`、`agent-guard`、`local-sync`、`desktop-interaction-layer`、`webgpu-live-stage`、`webgpu-render-kernel`。
- 未核实（本机访问 github.com 页面被挡）：Pinned 是否已设、个人 Status、Achievements。

## 风险 / 待确认

1. **仓库名**：必须是 `xyykmkefke.github.io`、必须 Public，写错就降级成项目站（`/仓库名/`）。
2. **根路径已被抢占的错觉**：现有 7 个项目站走的是 `xyykmkefke.github.io/<仓库名>/`，用户站占根路径 `/`，两者不冲突，但要在主站里给它们留链接。
3. **Archived 项目**：置顶/展示时会出现灰色 Archived 标签，建议卡片上标注状态或改选活跃项目。
4. **建仓授权**：建仓是账号写操作；工作区内 `gh auth token` 可用（`gh auth status` 却报未登录），动手前需用户明确说一声。
5. **数据时效**：第 1 层已于 2026-12-21 冻结（上游 pipeline 归档），主站若自动拉数据需自己调 API，不复用旧快照。

## 更新记录

- 2026-12-24：建工作文件夹（独立 git 仓，`main`，初始 commit）；落盘 README / STATUS / M0-checklist / ADR 0001（提议中）/ 账号现状快照。
- 2026-12-24：决策调研完成（技术栈 / 首页骨架 / 部署来源）→ `docs/research/决策调研-技术栈-骨架-部署来源-2026-12-24.md`；ADR 0001 补调研证据；M0 清单标上推荐项（待拍板）。
- 2026-12-24 22:41：**用户拍板技术栈 = B · Astro**；ADR 0001 改「已采纳」；M0 §2 勾 B；Astro 脚手架落地（package.json / astro.config.mjs / `src/pages/index.astro` 占位页），`astro build` 验证通过。
- 2026-12-24 22:45：写进 `docs/维护与扩展.md`（更新节奏：不用勤更新、内容驱动；拓展清单：文件即路由/内容集合/组件/双语/群岛…）；M0 §4 勾「更新方式 = 手动 sync → commit」与快照落地 `src/data/snapshot.json`。
- 2026-12-24 22:49：用户「全按建议来」→ M0 清单全勾（ADR 0002）；首版首页写完：`scripts/sync.py`（拉 API → snapshot.json，22 仓 / 7 pages / 12 archived，collected_at 2026-12-24）、`src/data/site.json`（精选 5 + 20 条英文一句话）、`Base.astro` / `ProjectCard.astro` / `index.astro` / `global.css` / `favicon.svg`；`scripts/check.py` G1–G9 全过；`.github/workflows/deploy.yml` 写好（withastro/action@v6 → check → deploy-pages@v5）。截图抽查：1280（明/暗）+ 600 → ok。
