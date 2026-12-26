# xyykmkefke.github.io — 用户站主入口

> 「三层」里的第 3 层 · 方案 ④：一个独立网址的完整网站，当整个账号作品集的门面。

- 线上地址：<https://xyykmkefke.github.io/> —— **已上线 200**（2026-12-24 23:02，GitHub Actions 部署，Astro 产物）
- 仓库：`xyykmkefke/xyykmkefke.github.io`（Public，2026-12-24 由助手经 API 建仓并推送 `main`；Pages Source = GitHub Actions）
- 创建日期：2026-12-24

## 为什么要有它

第 1 层（Profile README）已经封版，但 GitHub 只给一段 Markdown，不能上 CSS/JS；
第 2 层（Bio / 链接 / Pinned 等）只能开关官方字段；
第 3 层是自己说了算的独立站点，能当**总入口**：把散在各处的项目站、PWA、文档串成一张门面。

三层当前状态（2026-12-24 核对）：

| 层 | 方案 | 状态 |
|---|---|---|
| 1 | ① Profile README | ✅ 已封版（15 门禁，2026-12-21 冻结点） |
| 2 | ② 官方资料字段 | 🟡 头像 / Name / Bio / **Website（= 主站）** 已填；`cyber-egg-memo`、`cs2-schedule` homepage 已补；Pinned 6 个；社交链接 / Company / Location 仍空；Sponsor 未启用 |
| 2 | ③ Organization profile | — 不适用 |
| 3 | ④ 用户站 **（本仓）** | ✅ **已上线**（2026-12-24 23:02，<https://xyykmkefke.github.io/> 200）；v0.5.6：英中双语 51 页（首页 + 22 详情页 + 分类 / 关于，双语） |
| 3 | ⑤ 项目站 8 个 | ✅ 全部 200 在线，homepage 字段已补齐 |
| 3 | ⑥ 第三方聚合页 | 未做，低优先 |

## 定位

- 给访客（招聘方 / 同行）的**第一站**：我是谁 → 在做什么 → 有哪些能点开就用的东西。
- 不重复 Profile README 的内容，而是**接住**它：从主页的 Website 字段一跳过来，就看到可交互的项目卡。
- 每个项目卡直链到已上线的 `https://xyykmkefke.github.io/<仓库名>/`。

## 首页形态（2026-12-24 拍板，M0 §3；2026-12-25 加厚 ADR 0004）

英文默认（`/`）· 简体中文（`/zh/`）· 极简首屏 + 精选 5 张卡 + 全部项目列表：

1. **Hero**：Deckard · 一句话定位（复用 Profile README 身份句）· 3 个数字（Public repos 25 · Live demos 8 · On GitHub since 2022）
2. **01 Selected work**：5 张卡（bangumi-anime-library · galgame-library · light-novel-library · cs2-schedule · cyber-egg-memo）—— 名 / 一句 / 语言 / `Live demo →` / `Source →`
3. **02 All projects**：22 个（排除 profile 仓、`.github`、本站自己）；活跃在前、归档在后（带 `archived` 标）；8 个有 Pages 的都带 `Demo →`；每行另有 `repo ↗`
4. **03 Elsewhere**：GitHub 链接
5. **项目详情页 `/p/<name>/`（`/zh/p/<name>/`）**：22 × 2 页——一句话 / Live demo / Source / Status·Language·Last push / Topics / **Evidence**（README 原文核验过的 claim + `README ↗` 出处）/ 上一项·下一项
6. **分类 `/browse/` 与 关于 `/about/`**：按状态 / 语言 / 主题分组索引 + 原则 / 关于本站 / 版本说明（双语）
7. **Footer**：快照日期 + `src/data/snapshot.json` + Astro · MIT

## 约束

- 纯静态：GitHub Pages 只能托管静态文件（HTML / CSS / JS / 静态资源），没有后端、数据库、定时任务。
- 零第三方运行时：不引外部图片服务、CDN 字体、统计脚本（沿用 profile 线的习惯）；产物 0 JS。字体为**自托管** woff2（`public/fonts/` 入仓，OFL 1.1），随仓库第一方发布，离线可构建。
- 明暗双主题：跟随 `prefers-color-scheme`，与 Profile README 的配色一致（藏青 `#102948` · 黄 `#f1b014` · 纸白 `#eef3fa` · 蓝 `#6fa3e6`）；视觉方向见 ADR 0003（瑞士网格骨架 + 本配色 + 第 1 层票据细节）。
- 内容从**真实仓库数据**生成，不手写死；数据快照带日期，页脚标注采集时间。
- 站点必须可离线重建：`npm run build` 只读 `src/data/snapshot.json`（联网只发生在 `scripts/sync.py`）。

## 非目标

- 不做博客系统 / CMS / 评论 / 登录。
- 不做博客系统 / 文章 / Now（`/about/`、`/browse/` 已于 v0.5 加入；要加更多页面是加一个文件的事，见 `docs/维护与扩展.md`）。
- 不碰第 1 层已封版的内容。

## 目录

```
xyykmkefke.github.io/
├── README.md                 本文件：定位与约束
├── STATUS.md                 状态、阶段进度、风险
├── LICENSE                   MIT
├── docs/
│   ├── M0-checklist.md       立项核对清单（已拍板）
│   ├── 维护与扩展.md         更新节奏 + 拓展清单（2026-12-24）
│   ├── decisions/            ADR 索引 + 0001 技术栈 + 0002 首页形态 + 0003 视觉方向 + 0004 作品集加厚
│   └── research/             账号现状快照、参考站点、决策调研、上线记录、链接巡检、无障碍审计（2026-12-24/25）
├── astro.config.mjs          Astro 配置（site: https://xyykmkefke.github.io）
├── package.json              依赖：astro 7.5.3（唯一依赖）；dist/ 不入库
├── src/
│   ├── data/snapshot.json    GitHub API 数据快照（sync.py 产出，带 collected_at）
│   ├── data/site.json        手工覆盖：文案 / 精选顺序 / 21 条英文一句话
│   ├── data/site.zh.json     中文文案与 21 条中文一句话
│   ├── data/ui.json          英中共用界面词条（导航 / 标签 / 关于）
│   ├── data/evidence.json    手工 claim + 原文 needle（evidence.py 核验，带 checked_at）
│   ├── layouts/Base.astro    html 壳：meta（og/twitter/og:image）、hreflang、canonical、favicon、主题色、JSON-LD Person
│   ├── components/ProjectCard.astro · SiteHeader.astro · SiteFooter.astro · BrowseBody.astro · AboutBody.astro
│   ├── pages/index.astro     英文首页；pages/zh/index.astro 中文首页
│   ├── pages/p/[name].astro · pages/zh/p/[name].astro  项目详情页（22 × 2 页，getStaticPaths 来自快照）
│   ├── pages/browse.astro · pages/about.astro · pages/zh/browse.astro · pages/zh/about.astro  分类 / 关于（双语）
│   ├── pages/404.astro       404 页（noindex，链回首页 / 全部项目）
│   ├── pages/sitemap.xml.ts  构建期生成的 sitemap（51 页去掉 404 = 50 loc，每条带 lastmod + xhtml:link 语言对偶）
│   └── styles/global.css     CSS 变量 + 明暗双主题 + @font-face（自托管字体）+ 装饰色 3:1 门禁 + 纯 CSS 动效（View Transitions / 入场 / 滚动驱动，reduced-motion 全关）
├── public/favicon.svg · robots.txt（Sitemap: /sitemap.xml）
├── public/og-card.svg · public/og-card.png  自制纯排版社交预览卡（1200×630）
├── public/fonts/             自托管 woff2（Space Grotesk 400/500/700 · IBM Plex Mono 400/500）+ LICENSE.txt（OFL 1.1）
├── scripts/
│   ├── sync.py               GitHub API → snapshot.json（唯一联网的一步）
│   ├── evidence.py           claim 的 needle 对 README 原文核验 → evidence.json 的 ok + checked_at
│   ├── linkcheck.py          链接巡检（主站 + 22 仓库 + 8 演示 = 31 条）→ docs/research/链接巡检-<date>.md
│   ├── a11y.py               无障碍 / 对比度审计（WCAG 对比度含装饰色 3:1 + dist 51 页静态断言，533 条）→ --report 写 docs/research/无障碍审计-<date>.md
│   ├── overflow-check.mjs    可选：响应式横向溢出实测（CDP 真改视口，量 scrollWidth vs clientWidth；本地工具，不进 CI）
│   └── check.py              门禁 G1–G18（…双语页集 + 证据时效 WARN + CSS 外链 + 404/robots/sitemap + JSON-LD/og:image + 逐页 hreflang 自引用 + 唯一 title / og:locale + 体积预算 + 详情页 BreadcrumbList）
├── .github/workflows/deploy.yml   Actions：withastro/action → check.py → unittest → a11y.py → evidence.py → npm audit → deploy-pages；`schedule` 每周一北京时间 10:23 先 sync 快照（门禁全过才提交回 main）并跑链接巡检（非阻断）
└── tests/                    test_site.py（35 条）+ test_a11y.py（19 条）unittest 断言
```

## 技术栈（ADR 0001，2026-12-24 已采纳）

- **Astro 7.5.3**（`output: 'static'`，默认零 JS）→ `npm run build` → `dist/`
- 部署：**GitHub Actions**（`.github/workflows/deploy.yml`）→ `withastro/action@v6` → `actions/deploy-pages@v5`；只发 `dist/`
- 实测定性：188 包 / 169 MB 工具链，Node ≥ 22.23.4；51 页静态 HTML + 一份 CSS + 5 个自托管 woff2（约 69 KB）+ 自制 og 卡，0 JS
