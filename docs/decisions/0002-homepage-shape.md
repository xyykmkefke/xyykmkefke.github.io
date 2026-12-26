# ADR 0002 · 首页形态与部署组合

- 状态：**已采纳**（2026-12-24 用户「全按建议来」）
- 日期：2026-12-24
- 决策者：用户（xyykmkefke）
- 关联：`docs/M0-checklist.md` §3–§5；调研见 `docs/research/决策调研-技术栈-骨架-部署来源-2026-12-24.md`
- 口径：下表数量（22 仓 / 20 项 / 活跃 8）为 2026-12-24 拍板时快照；2026-12-26 现况为 **25 仓 / 22 项 / 活跃 9 / 13 archived / 8 live demos**，以 `src/data/snapshot.json`、`STATUS.md` 与 `README.md` 为准。

## 决定

| 项 | 选项 | 说明 |
|---|---|---|
| 骨架 | **B 的底子 + C 的精选区** | 极简首屏 → 精选卡 → 全部项目列表 → Elsewhere。不选 A（左栏身份+锚点靠任职经历撑） |
| 语言 | **英文** | 与 Profile README 同语言；文案复用其身份句 |
| 首屏 | 姓名 + 一句话 + **3 个数字** | Public repos 22 · Live demos 7 · On GitHub since 2022 |
| 卡片字段 | 名称 · 一句话 · 语言 · Archived 标 · `Live demo →` · `Source →` | 不显示星数（22 仓全 0 星，摆出来反而冷清） |
| 精选 | **5 张**（活跃 + Pages 200） | bangumi-anime-library · galgame-library · light-novel-library · cs2-schedule · cyber-egg-memo；不设第 6 位 |
| 全部项目 | **20 个**（排除 profile 仓与 `.github`） | 活跃 8 在前、归档 12 在后（带 `archived` 标）；7 个有 Pages 的都带 `Demo →` |
| 数据 | **API 快照 + 手工覆盖表** | 数字/语言/归档/Pages 来自 `src/data/snapshot.json`；一句话与顺序来自 `src/data/site.json` 的 `summaries` / `featured` |
| 更新 | 手动 `sync.py` → commit | 与 profile 线一致 |
| 页脚 | 标快照日期 | `Snapshot collected YYYY-MM-DD` |
| 视觉 | profile 色 + 明暗自动 | `#102948` · `#f1b014` · `#eef3fa` · `#6fa3e6`；`prefers-color-scheme`；不做手动切换 |
| 素材 | 不用 banner，只加自制 favicon | 纯排版 |
| 部署 | **GitHub Actions** | `withastro/action@v6` → `python3 scripts/check.py` → `actions/deploy-pages@v5`；只发 `dist/` |
| 建仓 | ~~用户在网页手建~~ → 2026-12-24 用户「你来建仓」 | 助手经 API 建 Public 仓并推送 `main`（见 `docs/research/上线记录-2026-12-24.md`） |

## 为什么不选其他

- **A 左栏身份 + 锚点**（brittanychiang 式）：靠 5 段任职经历撑版面，自己是在读学生、没有这层内容，左栏会空。
- **纯 B**：7 个可点开的 demo 被埋没。
- **纯 C**（proyecto26 式）：要分 3 个区，分类整理成本最高；20 个仓里 12 个已归档，分区反而稀释招牌。
- **中文/双语**：中文跟 Profile README 断层；双语文案双倍维护、要上 i18n 路由（可后加）。
- **Branch 直发**：Astro 产物还要另存目录、整仓外露、要先过 Jekyll、受 10 次/小时软限额（Actions 不受）。

## 结果（2026-12-24 落地核验）

- `npm run build` → `dist/index.html` 12.5 KB + 1 份 CSS，**0 JS**。
- `python scripts/check.py` → G1–G9 全过（快照 / 精选 / 文案 / 产物 / 外链 / 计数 / 演示链接 / 日期 / 占位符）。
- 截图抽查：1280 宽（明/暗）+ 600 宽（暗）无遮挡、无溢出；无外部资源。
- 上线（23:02）：<https://xyykmkefke.github.io/> 200；线上与本地 `dist/index.html` 逐字节一致；只发 `dist/`（`/README.md` 等 404）。
