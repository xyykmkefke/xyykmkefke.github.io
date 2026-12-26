# 前端审美与体验审查报告（ui-commercial-critic v5.3）

- 日期：2026-12-26
- 被审对象：`xyykmkefke.github.io`（v0.5.10 + 工作区未提交文案/证据改动，本地 `dist/` 51 页构建产物）
- 审查工具：`xyykmkefke/ui-commercial-critic` v5.3.0（探针 + 静态契约 + Schema + Gatekeeper；浏览器用系统 Edge CDP）
- 原始证据目录：`C:\Users\ASUS\Desktop\project\ui-commercial-critic\audit-io\`
  - `home/`（英文首页浅色）、`zh-home/`（中文首页浅色）、`home-dark/dark/`（英文首页暗色）、`detail/`（`bangumi-anime-library` 详情页）、`zh-browse/`（中文分类页）
- 本次仅做审查取证，**未修改站点源码、未提交或推送**。

---

## Step 0：定标、红线与契约

- **技术栈**：Astro 纯静态多页站（不在工具预置的三类 PWA/SPA 原型内），0 可执行 JS，纯 CSS 动效，瑞士网格 + 藏青 `#102948` / 黄 `#f1b014` / 纸白 `#eef3fa`，自托管 Space Grotesk + IBM Plex Mono。
- **核心用户任务**：① 3 秒内理解「我是谁、做什么」；② 从精选卡片或全部列表进入在线 Demo / 详情页 / GitHub；③ 切换中英文或按分类浏览。
- **四条重构红线**：A（首屏控制区 >30% 或导航文字折行）、B（信息组块撕裂 / 横向溢出）、C（>5 筛选控件平铺）、D（运行时水合闪烁 / 长任务）——**均未命中**（`topControlArea.percent=0`、`horizontalOverflow=false`、`nativeControls=0`、长任务 `p50Max=0`）。站点无 `localStorage` / IndexedDB / Hash 业务路由硬契约（`missingHooks=0`）。
- **决策判定**：`[局部外科精修]`——骨架与配色方向成立，不需要推翻重做。

## Step 1：确定性取证摘要（实测通过项）

| 指标 | 首页(EN/ZH) | 暗色首页 | 详情页 | 分类页 `/zh/browse/` | 判定 |
|---|---|---|---|---|---|
| 横向溢出（360/390/768/1280） | false | false | false | false | ✅ |
| 150% 字体放大 / 文本间距注入溢出 | false / false | — | — | — | ✅ |
| 物理遮挡 `occludedTargets` | 0 | 0 | 0 | 0 | ✅ |
| Axe WCAG 2.2 AA 违规 | 0 | 0 | 0 | 0 | ✅ |
| WCAG AA 文本对比度不足 `belowAA` | 0 | 0 | 0 | 0 | ✅ |
| APCA 严重难读（\|Lc\| < 45） | 0 | 0 | 0 | 0 | ✅ |
| CLS / TBT（ms） / 控制台报错 | 0 / 0–20 / 0 | 0 / 13 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | ✅ |
| 留白率（390 主视口） / 对齐轴 | 0.523 / 2 条 | — | 0.673 / 4 条 | — | ✅（轴 ≤10） |
| `prefers-reduced-motion` | 动画全关，元素 `opacity=1` 正常可见 | — | — | — | ✅ |

### 探针口径甄别（以下不是站点缺陷）

1. **完整长截图中 `Selected work` 区域空白**：探针在截图前注入 `animation-play-state: paused`，而本站滚动驱动动画 `animation-timeline: view()` + `rise` 起始帧为 `opacity: 0`，动画停在 0% 导致卡片透明。**自然加载并滚动到 `scrollY=900` 后实测卡片 `opacity` 全部为 `1`**，普通用户真实浏览无空白问题。
2. **暗色模式 `APCA belowThreshold = 147/183`**：探针按 `fontSize < 18px 一律要求 Lc ≥ 75` 计算，`severeBelow=0`。抽样子项多为 13px 导航文字 `#a8b8cf` on `#102948`（Lc≈-59.5，WCAG 对比度 7.27:1）。按仓库 README 的「正文 ≥75 / 12px ≥50」分级口径属可接受取舍，已写入报告 waiver；若想更舒服可把 12–13px 次要文字稍微提亮至 Lc≈65。
3. **`viewport-fit=cover` 未声明（A04 P1）**：本站无底部固定控制栏（`fixedBottomBars=[]`），无刘海遮挡风险，已作为既定设计取舍写入 waiver。
4. **`repo ↗` 键帽边框 1.52:1 等 `N08-NonText`**：站点 `a11y.py` 已专门对链接下划线/装饰符设 3:1 门禁（`--decor` 3.93:1），键帽 1px 细边框属装饰性描边而非控件唯一识别边界（文字本身 6.69:1）。

## Step 2：分级审美与体验问题清单（按优先级排序）

### 1. [P1] [实证确认] [H01 / H06] 移动端列表链接折行散乱、热区过小且拥挤
- **选择器 / SoM**：`li.repo .repo-head`、`a.repo-name`、`a.repo-demo`、`a.repo-repo`（对应 `02b-mobile-som.png` 列表区链接群）
- **客观证据**：`home/telemetry.json` `gateMetrics.smallTouchTargets=76`（H06 拥挤对 21 对，边缘间距最小 3.2px）；390px 实测行内框：`cs2-schedule` 名称链接 x=63–171（高 27px），`Demo →` 被挤到右上 x=273–318（高 20px），`repo ↗` 掉到第二行左侧 x=63–120（高 20px），与上一行 `Demo →` 垂直边缘仅隔 3px。导航链接高 21px、语言按钮 41×26px、`a.demo` 高 34–36px。
- **机制归因**：`.repo-head` 是 `display:flex; flex-wrap:wrap; align-items:baseline`，把「名称」「语言/标签」「Demo」「repo」全放在同一个流式容器里，窄屏宽度不够时按剩余空间随机折行，导致操作链接位置每行不同（有的右上、有的掉第二行左下）。
- **改造建议**：保持桌面现有外观；在 `@media (max-width:640px)` 下将 `.repo-head` 拆成「名称主行 + 独立操作行」（或将 `Demo →` / `repo ↗` 放进固定右侧/底部操作组，不再与语言标签混排），给操作链接 `display:inline-flex; align-items:center; min-height:40px`（并向左右扩展 `padding`），消除 3px 级缝隙与折行随机感。注：`H01`（<44px 热区）在 gatekeeper 中不可 waiver，因此当前 gatekeeper 判定为 `FAILED`。

### 2. [P1] [实证确认] [H06] `/zh/browse/` 两列高低不齐卡片导致键盘焦点上下跳跃
- **选择器 / SoM**：`.browse-grid a`（`zh-browse/telemetry.json`）
- **客观证据**：`readingOrderViolations=2`，其中 `prev="a:bangumi-anime-li" (y=1135)` → `next="a:level-forge" (y=579)`，焦点从屏幕下方直接跳回上方 556px；另一处 `y=2554 → y=2450`。`readingOrderMethod` 实测连续 Tab 与 DOM 序均为 2 处。
- **机制归因**：`v0.5.8` 给 `.browse-grid` 加了 `align-items: start` 消除大片空白（视觉改善有效），但左列长卡（如 JavaScript 13 项）高度远超右列短卡时，Tab 走完左列底部后下一焦点落在右列中部偏上的卡片。
- **改造建议**：仅在 `.browse-grid` 内给链接/列表项按视觉行交错排序（DOM 重排但视觉靠 CSS `order` 对齐），或在「主题/语言」这种条目数悬殊的分组里改回按行对齐的 `align-items: stretch` / 内部子网格对齐。优先用 CSS 顺序而不改信息结构。

### 3. [P2] [实证确认] [G04] 中文页等宽元素回退成宋体（NSimSun），与整体无衬线/瑞士网格风格冲突
- **选择器 / SoM**：`.site-nav a`、`.stats dt`、`.eyebrow`（`zh-home/natural-mobile-header.png`、`02-mobile-390.png`）
- **客观证据**：Edge CDP `CSS.getPlatformFontsForNode` 实测 `/zh/`：
  - `.site-nav a`（「精选」）：`NSimSun`（新宋体，2 字形）
  - `.stats dt`（「公开仓库」等）：`NSimSun`（4 字形）
  - `.eyebrow` 中文部分：`NSimSun`（6 字形）
  - 对比正文 `.tagline`：`Space Grotesk` + `Microsoft YaHei`（微软雅黑）
- **机制归因**：`--mono: "IBM Plex Mono", ui-monospace, ..., monospace` 不含 CJK 字形，Chromium 在 Windows 上走到 generic `monospace` 默认回退字体 NSimSun（衬线宋体），而同页无衬线正文回退到雅黑，导致中文导航、统计标签、试样条呈现「小宋体」，字重与质感发虚、风格不统一。
- **改造建议**：在 `global.css` 为中文页或全局 mono 栈补显式无衬线中文回退：`font-family: var(--mono), "PingFang SC", "Microsoft YaHei", "Noto Sans SC", sans-serif`（只对含 CJK 的字符生效，英文与数字仍用 IBM Plex Mono）；或在 `:lang(zh-CN)` 下把导航 / `dt` / `.eyebrow` 切到 `var(--sans)` 栈。无需下载中文字体文件，保持离线 0 第三方请求。

### 4. [P2] [实证确认] [红线A 邻近 / G05] 移动端顶栏折成三行，语言切换按钮孤立在第三行
- **选择器 / SoM**：`.site-header`、`.site-nav`、`.lang-switch`
- **客观证据**：390px 自然态实测（`home/natural-mobile-top.png`、`zh-home/natural-mobile-header.png`）：品牌 `Deckard` 在第 1 行（y=20–48），5 个导航链接挤在第 2 行（y=56–77），最后一个 `中文` / `EN` 按钮掉到第 3 行左侧（x=20, y=99–125），整个 header 高 147px（含 2px 底线）。
- **机制归因**：`.site-header` 与 `.site-nav` 都是 `flex-wrap: wrap`，`.site-nav` 列间距 `1.4rem`（22.4px）在 350px 可用宽度下放不下第 6 项；语言切换作为 nav 最后一项自然掉到下一行左端。
- **改造建议**：用 CSS `order` 或微调 DOM 位置把 `.lang-switch` 固定在品牌行右侧（如品牌 `margin-right:auto`，语言按钮 `order:-1` 之外的明确右端位），导航链接独占第二行并收紧 `gap` 至 `1rem–1.2rem`；视觉仍保持 0 JS。改后顶栏变两行、总高约 100px，语言入口也更符合直觉位置。

### 5. [P2] [实证确认] [G01] 详情页移动端 `STATUS / LANGUAGE / LAST PUSH` 折行后第三项缩进错位
- **选择器 / SoM**：`.facts > div`
- **客观证据**：390px 实测文字左边缘：Status `x=20`、Language `x=160`、Last push `x=45`（`y=571` 第二行）。
- **机制归因**：`.facts` 为 `flex-wrap`，第 3 项折行成新行首后仍命中 `.facts div + div { padding-left:1.5rem; border-left:1px solid var(--line) }`，左边多出 24px 缩进和一条孤立竖线。
- **改造建议**：`.facts` 改 `display:grid; grid-template-columns:repeat(3,minmax(0,1fr))`（窄屏 `repeat(2,minmax(0,1fr))` 或 1 列），按行列位置清除行首格的左内边距和左边框。

### 6. [P2] [推断风险] [G04] 首页字号梯度偏多（21 种），小字集中在 10.98–13.76px 窄带
- **选择器 / SoM**：`.card-lang`（0.74rem=11.84px）、`.tag-archived`（0.7rem=11.2px）、`.pill`（0.72rem=11.52px）、`.stats dt` / `.repo-num`（0.76–0.82rem）等；`telemetry.json` `fontSizes` 含 10.98、11.2、11.84、12.16、12.48、12.8、13.12、13.44、13.6、13.76 等近十种仅差 0.3–0.6px 的字号。
- **机制归因**：多处 `rem` 微差值叠加，肉眼上难以区分层级差异，只增加字阶噪声（注意其中一部分差异来自探针字体缩放微调，建议收敛为 12 / 13 / 14px 三档辅助字号即可）。
- **改造建议**：把徽章、语言、编号、页脚等辅助信息统一收敛到 `--fs-xs: 0.75rem`（12px）与 `--fs-sm: 0.8125rem`（13px）两档，主正文保持 15–16px，大标题与数字不动。

## Step 3：Gatekeeper 结果与验收建议

在 `ui-commercial-critic/audit-io/home/` 运行官方 `node bin/gatekeeper.mjs --dir audit-io/home`（报告文件 `audit-report.json` 已通过 Schema 校验）：

- **通过项**：报告 Schema ✅、硬功能契约零丢失（`missingHooks=0`）✅、全视口零横向溢出 ✅、零物理遮挡 ✅、4 项软警告中垂直对齐轴（2 ≤ 10）/ 留白率（0.523 ≥ 0.32）/ TBT（0 ≤ 150ms）✅，内联链接尺寸 1 项软警告 ⚠️。
- **未通过项（真实残余问题，未作弊绕过）**：
  1. `残余 P0 === 0 且 P1 === 0`：P0=0、P1=2（`H01` 76 个热区 <44px、`H06` 21 对热区拥挤/相邻间距 <8px）。
  2. `主控热区 ≥44px`：`smallTouchTargets=76`（该项按工具规则不可 waiver）。
- **第 1 轮结论（仅审查时）**：`GATEKEEPER: FAILED (2 项硬阻断未通过)`。

---

## 第 2 轮：局部精修与复验（2026-12-26 已完成，`GATEKEEPER: PASSED`）

本轮在**不改配色、不加 JS、不删任何业务字段、桌面端保留瑞士网格骨架**的前提下完成精修：

### 改动文件
1. `src/components/SiteHeader.astro`：DOM 顺序改为 `brand → lang-switch → nav`，使桌面（品牌+语言切换靠左、导航靠右）与移动端（首行品牌左/语言切换右，第二行 5 个导航链接单行排开）在任意宽度下都满足 **DOM 顺序 = 视觉顺序 = Tab 顺序**（无 `order`  hack，键盘焦点不折返）。
2. `src/pages/index.astro` 与 `src/pages/zh/index.astro`：给 `Demo →` / `repo ↗` 外套 `<span class="repo-actions">`；桌面用 `display: contents` 保持原行内排版不变，移动端独立成一行 flex 操作组。
3. `src/styles/global.css`：
   - `--mono` 栈在 `monospace` 前显式补 `"PingFang SC", "Microsoft YaHei", "Noto Sans SC"` 无衬线回退（CDP 实测 `/zh/` 导航字体由 `NSimSun` 变为 `Microsoft YaHei`）；
   - 零碎辅助字号收敛到 `0.75rem`（12px）；
   - `.facts` 改为 Grid 三列（移动端两列、末格奇数时通栏 `grid-column: 1/-1`），消除折行缩进与半截竖线；
   - 在文件末尾 `@media (max-width: 640px)` 中恢复 `.browse-grid` 单列（修掉此前第 639 行规则被第 902 行两列规则覆盖的层叠 bug），移动端可点 `<a>` 高度全部 ≥44px、相邻间距 ≥8px、`.repo-actions` 独立成行。
4. `tests/test_a11y.py`：新增 1 条聚焦回归测试 `test_mobile_touch_targets_and_browse_single_column_polish`（总数 54 → **55**）。

### 复验结果
- **官方 Gatekeeper（`ui-commercial-critic`）**：`GATEKEEPER: PASSED`（exit 0）
  - 6 项硬阻断全 PASS：Schema OK、残余 P0=0/P1=0（仅保留 `A04` 无底部固定栏与 `E01-APCA` 黄/藏青品牌色 Lc 62.5–62.8 两项有依据的 waiver）、硬契约 `missingHooks=0`、横向溢出 false、物理遮挡 0、**`smallTouchTargets: 76 → 0`**、`consoleErrors=0`。
  - 4 项软警告全 PASS：垂直对齐轴 `2 → 1`、留白率 0.483 ≥ 0.32、**内联文本链接小热区 `5 → 0`**、TBT 0ms。
  - 像素差分 `7.26%`（仅移动端局部版式精修），存储契约完整。
- **附加探针指标（390px 实测）**：中文首页、详情页、分类页热区 <44px 均为 0，相邻间距拥挤对均为 0（首页移动端拥挤 21 → 0），`/zh/browse/` 焦点顺序违规 2 → 0；详情页 Axe 仅在探针瞬态采到 1 处滚动入场动画半透明（`02 Evidence` 滚入后 `opacity=1`，正常静态与终态对比度 13.15:1 不变）。
- **本站门禁**：`npm run build` 51 页、`check.py` G1–G18 全过、55 tests OK、`a11y.py` 533 条全过、`overflow-check` 204 组合 0 溢出。
- 截图与前后对比证据：`ui-commercial-critic/audit-io/home/verify-side-by-side.png`、`verify-diff.png`、以及 `audit-io/final-*-mobile.png`、`final-detail-facts-mobile.png`。
- 本次改动仍在工作区，**未 commit、未 push**。
