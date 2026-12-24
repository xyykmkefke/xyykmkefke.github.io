# ADR 0001 · 技术栈选型

- 状态：**已采纳 · 选 B（Astro）**
- 日期：2026-12-24（提出）· 2026-12-24（拍板）
- 决策者：用户（xyykmkefke）
- 关联：`docs/M0-checklist.md` §2；调研见 `docs/research/决策调研-技术栈-骨架-部署来源-2026-12-24.md`

## 背景

主站要托管在 GitHub Pages（纯静态），由个人维护，要求：明暗双主题、项目卡从真实仓库数据生成、可离线重建、零第三方运行时。已有一条先例：第 1 层 `profile-readme-pipeline` 用 Python 标准库 + 门禁校验，产出 README + 全套 SVG，已封版。

## 选项（调研证据见调研文档 1.2–1.6 节）

### A. 零依赖静态站（调研推荐，未采纳）
手写 HTML / CSS / JS，加一个 Python 标准库脚本做 sync（拉 GitHub API → 快照 JSON）→ build（套模板输出 `public/`）→ check（引用完整性 / 对比度 / 结构断言）。

- 优点：零 npm 依赖、无供应链风险；与 profile 线同哲学（快照 JSON + 确定性重建 + 门禁）；打不开就 `python scripts/build.py`。
- 缺点：没有组件复用，卡片模板要自己写；改版式靠模板字符串。

### B. Astro（✅ 2026-12-24 拍板采纳）
- 优点：组件化、内容集合、构建优化开箱即用；**默认零 JS**（实测最小页产物 126 字节 HTML、0 JS）；是「现代流行」的静态站路线（npm 周下载 1488 万，实测自购域名个人站 una.im、jhey.dev 用 Astro；RyanFitzgerald/devportfolio 模板已迁 Astro）。
- 缺点：工具链重（**实测 Astro 7.5.3：188 包 / 169 MB / 安装 2 分钟 / Node ≥22.23.4**，本机 v24.21.0 满足）；无网络/无缓存时 `npm install` 会失败；Astro 大版本升级频繁（官方升级指南列到 v7）；对 1–3 页小站，内容集合、图片优化这些强项暂时吃不到。

### C. Vite + 框架（React/Vue）
- 未采纳：默认 SPA，实测空壳 + 218 kB JS 才渲染出内容，与「脚本不执行页面也完整可见」冲突；GitHub Pages 无服务端重写。

## 决策

- [x] **2026-12-24：用户拍板选 B · Astro**（调研原推荐 A；用户改选「现代流行方案」）。
- 落地形态按 B 调整：
  - `src/`：Astro 页面 / 组件 / 布局 + 少量客户端脚本（渐进增强）
  - `src/data/snapshot.json`：数据快照（提交入库），由 `sync` 脚本从 GitHub API 抓
  - `astro build` → `dist/`（纯静态）
  - GitHub Actions（`withastro/action` 或自写 build 步骤）→ `upload-pages-artifact` → `deploy-pages`
- **保留的约束**：产物纯静态、**零第三方运行时**（页面不引外部 CDN、字体自托管、不跑脚本内容也完整可见）；联网只发生在 `sync` 拉快照与 `npm install` / CI 构建时。
- **保留的待拍项**：首页骨架、语言、精选清单（M0 §3–§5）；部署来源按 B 配套走 **GitHub Actions**（待 M0 §2 勾确认）。
- **重审条件**：若 Astro 工具链在维护周期内升级到打不开（依赖树荒废、Node 门槛越过本机）、或嫌 188 包太重，可退回 A——两者输出都是静态 HTML，互转不亏。

## 调研证据（2026-12-24）

详见 `docs/research/决策调研-技术栈-骨架-部署来源-2026-12-24.md`：

- 本机实测（1.4）：Astro 188 包 / 169 MB / 2 分钟；最小页 `astro build` 384 ms，产物 126 字节 HTML、0 JS。Vite+React 最小页 218 kB JS（gzip 68 kB）。
- 流行度（1.5）：npm 周下载 vite 3.25 亿、react 3.01 亿、next 9846 万、astro 1488 万、svelte 1178 万；15 个自购域名个人站实测 Next 9 / Astro 2，但 Next 依赖 Vercel。
- Next 风险（1.6）：实测 22 包 / 360 MB；静态导出首屏 572 KB JS（gzip 176 KB）；`output: 'export'` 不支持 ISR、图片优化默认 loader、Server Actions 等；Vercel Hobby 限个人非商用，可「with or without notice」下线。
- GitHub Docs：非 Jekyll 构建「推荐写 GitHub Actions 工作流」；branch 直发发整个目录且受 10 次/小时构建软限额（Actions 不适用）。
- 自家先例：`cyber-egg-memo`、`local-sync` 用 Actions 发布；其余 5 个站点是 branch 直发。

内容由AI生成

---
AIGC:
  Label: "1"
  ContentProducer: 001191340100MA8QP9WJ5400000
  ProduceID: 472f7e3e-661d-4bc5-8410-bad0cf8f1663:ee62305a-a5d3-4be3-afcd-6808ca435f34
  ReservedCode1: ""
  ContentPropagator: 001191340100MA8QP9WJ5400000
  PropagateID: 472f7e3e-661d-4bc5-8410-bad0cf8f1663:ee62305a-a5d3-4be3-afcd-6808ca435f34
  ReservedCode2: ""
---
