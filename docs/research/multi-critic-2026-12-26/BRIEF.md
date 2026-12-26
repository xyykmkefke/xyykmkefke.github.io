# 多视角独立审美审视 · 共享中立简报（子代理必读）

## 你的任务性质
你是一位独立受邀的批判性设计评审员。你的职责是**找出真实、具体、可验证的审美与视觉体验缺陷并论证严重度**，不是捧场，也不是为了凑数编造问题。允许给出尖锐判断，但每条批评必须有截图观察、DOM/CSS 实测数据或源码行号支撑；同时明确指出「不应为了改而改、应当保留的优点」，避免把有效设计误杀。

## 隔离规则（保证独立性，违反则报告作废）
- **严禁读取**：
  - `xyykmkefke.github.io/docs/research/审美审查-ui-commercial-critic-2026-12-26.md`（上一轮单人审查报告，避免锚定偏见）
  - `xyykmkefke.github.io/docs/research/multi-critic-2026-12-26/` 目录下除本 `BRIEF.md` 以外的任何文件（其他子代理的产出）
- 不要修改站点源码、不要 commit/push、不要停止 8766 端口服务。只写你被指定的唯一输出文件。

## 被审对象与硬约束
- 站点：`xyykmkefke.github.io`，本地当前 `HEAD = e0b320b`（v0.5.11），已构建到 `dist/`，本地服务正在运行：`http://127.0.0.1:8766`。
- 源码根目录：`C:\Users\ASUS\Desktop\project\xyykmkefke.github.io`
  - 样式：`src/styles/global.css`
  - 布局与组件：`src/layouts/Base.astro`、`src/components/{SiteHeader,SiteFooter,ProjectCard,BrowseBody,AboutBody}.astro`
  - 页面：`src/pages/index.astro`、`src/pages/zh/index.astro`、`src/pages/browse.astro`、`src/pages/zh/browse.astro`、`src/pages/about.astro`、`src/pages/p/[name].astro`、`src/pages/zh/p/[name].astro`、`src/pages/404.astro`
  - 数据文案：`src/data/site.json`、`src/data/site.zh.json`、`src/data/snapshot.json`
- **既定工程边界（设计取舍，不要当成 bug 要求推翻）**：
  1. **0 可执行 JavaScript**（无客户端框架水合、无 JS 交互脚本；动效只能纯 CSS）。因此不要建议加 JS 筛选器、JS 轮播、JS 弹窗等违背 0 JS 约束的方案；如建议纯 CSS 方案（`:target`、`<details>`、CSS 动画等）需说明对可访问性的影响。
  2. **自托管字体 + 离线可重建**：Space Grotesk（400/500/700）、IBM Plex Mono（400/500）已自托管；CJK 不打包字体文件，使用系统无衬线回退（PingFang SC / Microsoft YaHei / Noto Sans SC）。
  3. **品牌色板**：藏青 `#102948`、黄 `#f1b014`、纸白 `#eef3fa`（改动配色需论证收益大于品牌连续性损失）。
  4. **双语**：英文默认 `/`，中文 `/zh/`（`lang="zh-CN"`），共 51 个静态页面（含 `/browse/`、`/about/`、`/p/<name>/`、`404.html`）。

## 审查工具仓库（用户的 GitHub 审查仓库 `xyykmkefke/ui-commercial-critic`）
- 本地路径：`C:\Users\ASUS\Desktop\project\ui-commercial-critic`
- 必读规则文件：`SKILL.md`（重点看「铁律一：4 条触发红线 A–D」、「C. 完整学术与工程评审公理库」里的 `N01–N10`、`G01–G06`、`H01–H06`、`E01-APCA`、`I01–I08`、`A01–A09`），以及 `references/` 下与你视角相关的参考文件。
- 注意该工具的适用边界：它主要面向 PWA/Hash SPA/表单工具页，对「纯文字作品集/编辑排版型站点」的某些指标（例如卡片组块≤3、筛选控件收敛、禁全宽 1px 线等）要批判性地结合作品集语境判断——**既可以用它的公理质疑本站，也可以指出该公理在本站语境下是否适用过度**。
- 如需运行探针，可用 `C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe` 作为 Chromium executablePath（`playwright` 包位于 `C:\Users\ASUS\Desktop\project\ui-commercial-critic\node_modules`，在该目录下用 `node -e` 或临时 `.mjs` 运行，临时文件请写到 `C:\Users\ASUS\Desktop\project\ui-commercial-critic\audit-io\multi-critic\tmp-<你的代号>\` 下，不要污染站点仓库）。

## 已拍好的真实渲染截图（请用 `inspect_images` 亲自看图，不要只看代码脑补！）
目录：`C:\Users\ASUS\Desktop\project\ui-commercial-critic\audit-io\multi-critic\shots\`
同一页面有 `-top.png`（首屏视口）与 `-full.png` / `-settled-full.png`（全页长图）。
页面代号：`en-home`、`zh-home`、`en-browse`、`zh-browse`、`en-detail`（`/p/bangumi-anime-library/`）、`zh-detail`、`en-about`、`en-404`；尺寸后缀：`-desktop`（1440×900）、`-mobile`（390×844）。
暗色截图代号：`dark-en-home`、`dark-zh-home`、`dark-en-detail`（对应 `-desktop`/`-mobile`）。

两类截图的区别（**非常重要，防止误判**）：
1. **`*-settled-full.png`**（共 22 张）：以 `prefers-reduced-motion: reduce` 拍摄，所有入场/滚动动画关闭，元素 `opacity=1`。这是看**纯静态版式、网格、色彩、全页节奏**的首选底图，不会出现透明空白卡片。
2. **`*-top.png`、`*-full.png`**（无 `settled` 字样）：正常动效设置拍摄。注意 `.card` 使用了 CSS 滚动驱动动画 `animation-timeline: view()`（`animation-range: entry 0% entry 60%`），**不在视口内的卡片 opacity 接近 0 或半透明**，因此 `*-full.png`（拼接时页面回滚到顶部）里下半部分卡片半透明/空白是 `view()` 动画在视口外的真实状态，**不是内容缺失**；但它也真实反映了「卡片进入视口过程会经历从透明到不透明的渐变」。判断动效问题请看自然滚动实测或 `*-selected-natural.png`。
3. `en-home-desktop-selected-natural.png`、`en-home-mobile-selected-natural.png`、`zh-home-desktop-selected-natural.png`、`zh-home-mobile-selected-natural.png`：正常动效下滚动到 `Selected work` 标题位于视口顶部下方 24px 处、等待 800ms 后的**真实用户视口截图**。
4. 几何与排印实测数据：`C:\Users\ASUS\Desktop\project\ui-commercial-critic\audit-io\multi-critic\metrics.json`（包含各版本 h1/h2/header/navLinks/卡片/stats/facts/footer 的 x/y/w/h、fontSize、fontWeight、lineHeight、fontFamily、color、opacity 等，注意 `y` 为相对文档顶部的坐标，且该 JSON 拍摄时部分卡片处于滚动动画中所以 `opacity` 字段不代表静态终态）。

## 输出报告统一格式（写入你被指定的 `.md` 文件）
请用中文撰写（专业术语/选择器/公理编号可保留英文），结构如下：
1. **视角与审查范围声明**：一句话说明你的独立视角、实际查看了哪些截图（列出文件名）、实际运行了哪些实测（若有）。
2. **总体审美判决**：给出 1–10 分的「本视角美学完成度」评分与 3–5 句毫不客气的总评（说清当前最大短板是什么、气质上像什么/不像什么）。并明确回答：**4 条架构红线 A/B/C/D 在你的视角下是否命中**（逐条给证据或「未命中+理由」；注意红线 A 的导航折行指同一导航项内部文字折成多行，需实测确认，不要把「导航整体作为第二行换行」混淆成 `navWrapped`）。
3. **分级缺陷清单（按 P0 > P1 > P2 排序，P0=严重破坏可读性/可用性或架构红线，P1=明显损害专业感/层级/效率，P2=精修级微差与不一致）**：
   每条缺陷严格按以下格式：
   - 标题：`### [P1] [实证确认|推断风险] [公理编号，可多个] 缺陷一句话标题`
   - **位置与选择器**：具体页面（URL 路径）+ CSS 选择器（如有 SoM 编号可附，非强制）
   - **证据**：截图文件名 + 观察到的现象 + 实测数值（坐标/尺寸/字号/对比度/间距等，注明来源是 `metrics.json` 还是你自跑 Playwright 实测）+ 源码 `文件:行号`
   - **为什么这是审美问题**：用格式塔/排印/色彩/人机工学原理说明它如何损害观感或信任感，避免空泛形容。
   - **修复建议（0 JS 约束内）**：具体可落地的 CSS/结构改法（尽量给出属性与数值方向），并说明改动对现有风格的副作用与风险。
4. **反方辩护：哪些批评是「矫情」或不应改的**：至少列出 2 条你视角下「看似有问题但其实合理/改了反而更差」的设计点，展示独立批判而非盲从清单。
5. **如果只能改 3 件事**：按投入产出比排序的 Top 3 行动项，每项一句话说清改什么、预期收益。
