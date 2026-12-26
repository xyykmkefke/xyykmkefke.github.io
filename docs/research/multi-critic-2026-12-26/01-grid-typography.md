# 瑞士国际主义网格与编辑排印批判（代号 grid）

## 1. 视角与审查范围声明

我以瑞士国际主义网格（Müller-Brockmann 复合栏与公共轴线）与编辑排印（字阶、行长、字距、CJK 混排、垂直节奏）为唯一审查视角，不评价按钮点击率、表单转化等交互议题。已阅读源码 `src/styles/global.css`（1–1153 全量）、`src/components/SiteHeader.astro`、`src/pages/index.astro`、`src/pages/zh/index.astro`，以及 `src/layouts/Base.astro`、`ProjectCard.astro`、`AboutBody.astro`、`BrowseBody.astro`、`src/pages/about.astro`、`src/pages/zh/about.astro`、`src/pages/p/[name].astro` 与 `src/data/{ui,site,site.zh}.json`，并阅读 `ui-commercial-critic/SKILL.md` 对照红线与公理。

**截图查看说明（诚实声明）**：已通过 `inspect_images` 调阅以下 10 张截图：`en-home-desktop-settled-full.png`、`zh-home-desktop-settled-full.png`、`en-home-mobile-settled-full.png`、`zh-home-mobile-settled-full.png`、`en-detail-desktop-settled-full.png`、`zh-detail-desktop-settled-full.png`、`en-about-desktop-settled-full.png`、`en-detail-mobile-settled-full.png`、`zh-browse-desktop-settled-full.png`、`dark-zh-home-desktop-settled-full.png`。本子代理运行时中 `inspect_images` 返回原生图像句柄但未回传 OCR/文字描述，因此下文所有像素数值、折行位置均来自我在相同视口与 `prefers-reduced-motion: reduce` 条件下自跑 Playwright 的 DOM/`Range` 实测（与 `metrics.json` 交叉核对），不编造未能从工具读出的像素细节；截图文件名用于标识页面与视觉状态。另：`shots/` 目录未提供 `zh-about` 截图（请求 `zh-about-desktop-settled-full.png` 返回文件不存在），故 `/zh/about/` 以自跑 Playwright 补充。

**实测方法与证据来源**：使用 `ui-commercial-critic/node_modules/playwright` + Chromium 内核 Edge（`C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe`）访问 `http://127.0.0.1:8766`，在 `1440×900`（desktop）与 `390×844`（mobile）下遍历 8 个页面（`/`、`/zh/`、`/p/bangumi-anime-library/`、`/zh/p/bangumi-anime-library/`、`/about/`、`/zh/about/`、`/browse/`、`/zh/browse/`）共 16 组，执行 `document.fonts.ready` 后用 `getBoundingClientRect` 测几何与计算样式，并用逐字符 `document.createRange()` 按 `y` 坐标聚类还原真实折行字符串、行起点 `x` 与行宽 `ch`（`ch` 以同字体同字距下 `0` 的字宽为单位）。原始结果已存于 `ui-commercial-critic/audit-io/multi-critic/tmp-grid/measure.json`（脚本 `m.mjs` 同目录，已执行成功）。下文标注「自跑实测」即来源于此；标注「CSS 推导」为由已读源码确定值与实测坐标精确计算所得；`metrics.json` 单独注明。

---

## 2. 总体审美判决

**本视角美学完成度评分：6.5 / 10。**

骨架有瑞士网格的「形」，关节却是散的：外边界（桌面 232 / 1208px）与精选 6 栏卡骨立得住，但 `.stats`、`.hero-copy`、卡片网格、列表网格各自划分栏宽，副轴反复插进别人的槽沟里，没有任何一处次级网格严丝合缝。排印层面最刺眼的是「口号与级联不符」——CSS 注释宣称辅助字号已收敛到两档，实际 12–15px 之间挤着 8 档微差字号，64px 统计大数字还在吃伪粗体。中文版则几乎没有做排印本地化：把为 Space Grotesk 设计的 -0.03em / -0.04em 拉丁紧排直接套在汉字上，导致「表格」「截图」跨行断裂、「口。」孤字吊尾；移动端列表更把链接按钮塞进标题与描述之间。气质上像一份「有工业态度的极客规格书初稿」，锐利、干净、有辨识度，但离 Müller-Brockmann 式的精密编辑网格还差两轮严谨的对轴与字距校订。

**四条架构红线判定：A / B / C / D 全部未命中（按 SKILL 铁律一，应执行局部外科精修，严禁推翻 DOM 骨架）。**

- **红线 A（首屏失衡）——未命中**。自跑实测 `en-home-mobile`：5 个 `.site-nav a` 的 `Range.getClientRects()` 有效行盒数均为 **1**（项内文字零折行）；整个 `.site-nav` 作为 flex 容器整体换到第二行（`x=20, y=74.39, w=350`），按 BRIEF 定义不属于 `navWrapped`。顶栏 `.site-header` 总高 **140.39px**，占 390×844 视口高度的 **16.63%**（远低于 30% 阈值）。桌面 5 个导航项同样全部单行（`boxes=1`），顶栏高 72.78px。中文页导航文案更短（`精选`、`分类` 等），不构成分项折行风险。
- **红线 B（动线与空间撕裂）——未命中红线判据，但存在非红线级组块缺陷**。实测 `en-home-mobile` 与 `zh-home-mobile` 的 `document.documentElement.scrollWidth` 均为 **390**（等于视口宽），无横向溢出；卡片标题与描述上下紧邻，语言标签在右上属同级元信息，不构成「标题在左上、关键状态孤立右下」的典型撕裂。注意：移动端列表 `.repo` 把操作链接插在标题与摘要之间属于 P1 级排印/组块缺陷（见下文），但它不触发红线 B 的两项客观判据（卡片信息对角撕裂、横向溢出），且不涉及 `.card` 卡片撕裂。
- **红线 C（控件平铺）——未命中**。首页、详情页、关于页无筛选下拉框或筛选按钮组；`/browse/` 仅有文本列表与静态 `pill` 标签（无 `<select>`、无筛选按钮平铺）。
- **红线 D（运行时缺陷）——未命中**。站点为 Astro 静态生成、0 客户端可执行 JS（仅 JSON-LD 结构化数据脚本，`Base.astro:89-90`），无 IndexedDB 冷启动、无 Hash 筛选路由状态、无万级数据水合挂载场景。实测卡片在 `reducedMotion: reduce` 下全部 `opacity=1` 稳定渲染；`metrics.json` 中部分卡片 `opacity: 0` 为未滚动视口外 `animation-timeline: view()` 的已知状态，非运行时缺陷。

**P0 缺陷：0 条。** 当前没有架构红线命中，也没有阻断阅读或造成严重可用性崩坏的版式（WCAG 对比度实测色值计算达标、无横向溢出、文本无裁切丢失）。

---

## 3. 分级缺陷清单（按 P0 > P1 > P2 排序）

### [P1] [实证确认] [G01, G04, G05, N04] 移动端列表把 44px 操作链接行插在标题与摘要之间，且 `01` 与标题基线错位
- **位置与选择器**：`/`、`/zh/` 在 `≤640px` 断点下的 `ol.repos > li.repo`（内部 `.repo-head`、`.repo-name`、`.repo-lang`、`.repo-actions`、`.repo-sum`）
- **证据**：
  - 对应状态截图：`en-home-mobile-settled-full.png`、`zh-home-mobile-settled-full.png`。
  - 自跑实测（390×844，`zh-home-mobile`）：`.repo` 采用 `grid-template-columns: 2.2rem minmax(0,1fr); column-gap: 0.5rem`（`global.css:652-655`），`.repo-num` 位于 `x=20`，`.repo-name` 与 `.repo-sum` 位于 `x=63.19`，`sumCh` 容器宽仅 **33.2ch**。典型 2 行摘要项总高 **177.5px**，而桌面同类 1 行摘要项仅 **84.7px**；`desktop-interaction-layer` 一项高达 **208.6px**（其 `.repo-name` 实测 `nameLines` 为 1 行、`sumLines` 为 2 行，多出的 31.1px 来自 `.repo-head` 内语言标签被挤压折行）。
  - 177.5px 的精确构成（CSS 推导并与实测吻合到 0.02px）：顶边线 1 + 上 padding 15.2 + 标题行 **44** + `.repo-head` row-gap 8.8 + **链接行 `.repo-actions` 44** + `.repo-sum` 上 margin 3.2 + 2 行摘要（22.56? 注：`.repo-sum` 14.4×1.6=23.04×2=**46.08**）+ 下 padding 15.2 = **177.48px**。这证明 44px 的 `Demo →` / `repo ↗` 链接行被完整夹在标题与描述之间。原因是 DOM 顺序（`index.astro:90-105`、`zh/index.astro:91-106`）中 `.repo-actions` 在 `.repo-head` 内部、排在 `.repo-sum` 之前，而移动端 `.repo-actions { display: flex; flex-basis: 100%; }`（`global.css:1117-1123`）强制它独占一行横在标题下方。
  - 基线错位证据：`global.css:1094-1097` 将 `.repo-name` 设为 `display: inline-flex; align-items: center; min-height: 44px`，实测 `nameH=44px` 且 `nameY - itemY = 16.2px`；而 `.repo-num` 仍为普通块内文本并保留为 27.1px 行高设计的 `padding-top: 0.14rem`（2.24px，`global.css:505-510`）。结果 `01` 的行盒顶在 `itemY+18.44px`、高 20.99px，标题文字行盒顶在 `itemY+24.63px`——两者行盒顶错位 **6.19px**，基线视觉错位约 6–10px。
  - 狭窄摘要列还叠加了孤行：自跑实测 `zh-home-mobile` 的 `desktop-interaction-layer` 摘要折行为 `'桌面交互层：Tauri 2 + Rust 透明点击穿透窗'` / `'口。'`（末行仅 **3.1ch**，孤字「口」加句号）。
- **为什么这是审美问题**：瑞士网格的列表（index/table）依赖「编号—标题—说明」的稳定垂直阅读带。把链接按钮横插在标题与摘要之间，等于在每一行概念中间砌了一道由 22 组重复链接组成的横向噪音墙：读者必须先越过「Demo / repo」才能读到「这个项目是什么」，格式塔接近性 `[G01]` 被切断（标题离按钮 0–8.8px，离自己的说明文字反而 56px）。同时 `01` 与标题不同高、`01` 所在窄列与下方说明 63.19px 缩进互不对齐（见另一条 232/255/299 轴分析），让整段列表看起来松散、抖动且冗长，移动端滚动成本剧增。
- **修复建议（0 JS 约束内）**：不改 DOM、不加 JS，在 `@media (max-width: 640px)` 内用纯 CSS 重排视觉流并修正首行对齐：
  1. 让内层 `<div>`（`.repo` 第二个 grid 子项）改为 `display: flex; flex-direction: column;`，`.repo-head { display: contents; }`，使 `.repo-name`、`.repo-lang`、`.repo-actions` 直接参与该 flex 列排序；给 `.repo-sum` 设 `order: 2; margin-top: 0.35rem;`，`.repo-actions` 设 `order: 3; margin-top: 0.5rem;`，`.repo-name` / `.repo-lang` 保持默认 `order: 0` 并允许语言标签与标题自然基线排列（`.repo-name` 的 44px `inline-flex` 保留以维持触控热区）。
  2. 给移动端 `.repo-num` 加 `padding-top: 0; display: flex; align-items: center; min-height: 44px;`，使 `01` 与 44px 高的标题盒在同一水平带内垂直居中，消除 6.2px 行盒错位。
  - **副作用与可访问性说明**：`display: contents` 只改变盒生成、不改 DOM 顺序，因此**屏幕阅读器朗读顺序保持不变**（仍是 `名称 → 语言 → 链接 → 摘要`，与现状一致，无新增退化），视力用户的视觉顺序改善为 `标题 → 摘要 → 链接`，视觉与读屏顺序在该子项内轻微不同（非跨组件错位，风险低，需在验收时知悉）。链接行移到摘要下方后行数不变，单项高度不变或略降，若进一步消除 `.repo-head` 内语言标签折行（给 `.repo-lang` 设 `white-space: nowrap` 并允许与标题自然同行排列），长 slug 项可从 208.6px 回落至 ~178px。

### [P1] [实证确认] [G05, G06, G01, G04] 桌面网格「形似而轴散」：`.stats` 与 `.hero-copy` 副轴落进槽沟，列表与卡片副轴互不重合，卡片行宽 45ch→27.9ch 断层
- **位置与选择器**：桌面 `1440px` 下 `.wrap`、`.hero-copy`、`.stats`、`.cards`（`.card` / `.card-summary` / `.card-links`）、`.repos`（`.repo`）
- **证据**：
  - 对应状态截图：`en-home-desktop-settled-full.png`、`zh-home-desktop-settled-full.png`。
  - 自跑实测基础坐标：`.wrap` 内容区 `x=232, w=976, right=1208`（`.cards` 为 6 栏 + 16px `column-gap`，单轨宽 149.33px；`.card` 内边距 `padding: 20px 22px` + 1px 边框 → 卡内文字距卡片左外框 **23px**）。
  - **四条互不相让的正文级左轴**：① `x=232`（h1、tagline、stats 首列、`.idx` 黄块左缘、卡片外框、`.repo-num`）；② `x=255`（卡片 `.card-num` / `h3` / `.card-summary` 文字左缘；导航品牌字 `.brand` 文字经 `::before` 13.82px + gap 8.8px 推导亦在 **254.62px**）；③ `x=278.62`（`h2` 内文字 `Selected work` 左缘 = `.idx` 宽 33.02 + flex gap 13.6px + 232，CSS 推导）；④ `x=299.19`（`.repo-name` 与 `.repo-sum` 左缘 = 232 + `3.2rem` 51.2 + `1rem` 16）。其中③属于「黄块徽标 + 标题」自包含锁定组合，可视为同一主锚点，问题最大的是**卡片正文轴 255 与列表正文轴 299.19 相差 44.19px**——同为正文描述（15.04px 与 14.4px 灰色文字），一个缩进 23px，一个缩进 67.19px，没有任何网格理由。
  - **`.stats` 副轴掉进「无人区」**：`.stats` 使用 `grid-template-columns: repeat(3, minmax(0,1fr)); gap: 0`（`global.css:275-291`），3 个格盒起点为 232 / 557.33 / 882.67（推导，与文字实测值严格对应），后两格 `border-left: 1px` + `padding-left: 1.25rem`（20px）→ `dt`/`dd` 文字实测在 **x = 232 / 578.33 / 903.66**。而下方 6 栏精选第二行 3 张卡片外框在 **232 / 562.66 / 893.32**、卡内文字在 **255 / 585.66 / 916.32**（由实测 card 2 `x=232, w=314.66` + 16px gap 精确推导）。于是第 2 列数字轴 578.33 落在卡片边框 562.66 与卡内文字 585.66 **之间**，第 3 列数字轴 903.66 落在卡片边框 893.32 与卡内文字 916.32 **之间**——既不贴卡片外框，也不贴卡片文字，距两边各差 7–15px，形成典型的「差一点点对齐」（near-miss）网格噪音。
  - **`.hero-copy` 右栏直接落进卡片槽沟**：`.hero-copy` 用临时比例 `minmax(0,1.85fr) minmax(0,1fr)` + `column-gap: 40px`（`global.css:241-249`）。实测左栏 `.tagline` 宽 **607.58px**，右栏（`.tagline-sub` 与 `.tagline2`）左缘 CSS 推导为 `232 + 607.58 + 40 = 879.58px`。而精选第二行第 1 张小卡右缘为 `562.66 + 314.66 = 877.32`，第 2 张小卡左缘为 **893.32**——**879.58px 恰好落在这两张卡之间 877.32–893.32 的 16px 槽沟内部**，距 `.stats` 第 3 列文字（903.66）又差 24.08px。
  - **卡片摘要行宽断层与双重间距**：实测 5 张卡片 `.card-summary`（统一 15.04px / 行高 22.56px）的容器行宽 `sumCh` 为 **`[45, 45, 27.9, 27.9, 27.9]`**（移动端全为 **31.5ch**）。第一行 45ch 舒适，第二行骤降至 **27.9ch**（-38%），导致短促锯齿折行：如 `galgame-library`（第一行大卡）实测折行为 `'Galgame browser and play-log PWA with built-in Bangumi'` / `'entries.'`（末行仅 **5.7ch** 孤词），`zh-home-mobile` 的 `light-novel-library` 折出末行 `'条目。'`（**4.7ch**）。同时行间距实测 `sumToLinks`：card 0 为 **19.19px**，card 2 为 **41.75px**。19.19px 来自 `global.css:361` 父级 `gap: 0.6rem`（9.6px）与 `global.css:430` `.card-summary { margin: 0 0 0.6rem }`（9.6px）在 flex 中**不相消而叠加**（9.6+9.6=19.2px）；41.75px 则是第 2 行整体行高 247.67px（比第 1 行 225.11px 高出一行摘要 22.56px）被 `margin: auto 0 0`（`global.css:451`）吸收后多出的空隙——短摘要卡下方留白 41.75px，最高那张卡下方仍是 19.19px。
- **为什么这是审美问题**：瑞士网格的核心不是「左对齐了」，而是**所有纵向轴都来自同一套栏线系统**。当 3 栏统计带用「无 gutter 的三等分」、精选卡用「带 16px gutter 的六等分」、导语用「1.85:1 分数比例」时，横向标尺彼此相差 5–24px，人眼对近距平行线极敏感（差 7–15px 比差 40px 更显眼，因为它触发「是不是没对齐」的感知冲突而非「刻意分栏」的认知）。卡片组件内部同一字号出现 45ch 与 27.9ch 两种行宽，加上 19.19/41.75px 的随机呼吸差，直接破坏 `[G04]` 字阶工艺与 `[G05]` 对齐轴纪律，给人「用 CSS 拼出来但没过版式校样」的生硬感。
- **修复建议（0 JS 约束内）**：
  1. **统一 6 栏骨架**：`.stats` 改为 `grid-template-columns: repeat(6, minmax(0,1fr)); column-gap: 16px; row-gap: 0;`，`.stats > div { grid-column: span 2; }`，`.stats div + div` 的 `padding-left` 由 `1.25rem`（20px）改为 **`22px`**（保留 1px 左线）。推导结果：三格盒起点严格变为 **232 / 562.67 / 893.33**（与卡片外框 232 / 562.66 / 893.32 重合），后两格文字起点变为 **585.67 / 916.33**（与卡内文字 585.66 / 916.32 重合到 0.01px）！同样把详情页 `.facts`（`global.css:817-832`）的 `column-gap` 设为 `16px`、`grid-template-columns: repeat(6, minmax(0,1fr))` 并让每个 `.facts > div` `span 2`、`div + div` 的 `padding-left` 同步为 `22px`，顺带消除首页 20px 与详情页 24px 内缩不一致（实测 `.facts` 文字在 232 / 582.33 / 907.66，比 `.stats` 偏 4.00px）。移动端断点需保留现有 `repeat(1, minmax(0,1fr))` 覆盖并把子项 `grid-column` 重置为 `auto`。
  2. **`.hero-copy` 归入 6 栏**：桌面改 `grid-template-columns: repeat(6, minmax(0,1fr)); column-gap: 16px; row-gap: 24px;`，`.tagline { grid-column: span 4; }`、`.hero-copy > div { grid-column: span 2; }` → 右栏左缘变为 **893.33px**，与精选第二行第 3 列卡片左缘 893.32px 精确对齐。左栏 `.tagline` 宽增至 `4×149.33 + 3×16 = 645.33px`。**必须同步在 `@media (max-width: 860px)` 内加 `.hero-copy > * { grid-column: auto; }`**，否则单列网格下 `span 4` 会撑出 3 条隐式轨道造成横向溢出。
  3. **列表副轴与卡片副轴并轨**：既然卡片正文缩进为 23px（22 padding + 1 border），桌面 `.repo` 改为 `grid-template-columns: 25px minmax(0,1fr); column-gap: 0;`、卡片 `padding: 20px 24px`（内缩 = 1+24 = 25px）——两者正文文字统一落在 **x = 257px**（232+25），`01`（13.12px mono 宽约 15.7px）后仍留约 9.3px 光学间距。这样全页只剩「232 主结构轴」与「257 内容副轴」两条干净的水平锚轴（移动端同理统一为 25px：`.repo` 用 `grid-template-columns: 25px minmax(0,1fr)` 替代 `2.2rem + 0.5rem`，卡内左缘 45px = 列表文字左缘 45px）。
  4. **消除卡片间距叠加与短行孤词**：`.card-summary` 的 `margin` 改为 `0`（让 flex `gap` 单独控制 9.6px 或调至 `0.75rem`=12px，消除 9.6+9.6 的意外双倍间距），保留 `.card-links { margin-top: auto }` 维持跨卡 CTA 底线对齐。对 3 栏卡片固有的 27.9ch 窄行宽，先以 `text-wrap: pretty` 消解 `'entries.'` 式孤词；若希望所有精选卡行宽一致回到 ~45ch，可选替代方案是 4 张卡各 `span 3`（2+2）加第 5 张 `span 6` 通栏横卡（左侧标题右侧摘要的两栏内排），代价是第 5 个项目视觉上被加权为横幅，需确认是否符合作品集优先级。

### [P1] [实证确认] [G04, G06, N04] 中文版把拉丁负字距套在汉字上，hero 断词「表/格」「截/图」与寡行失控，CJK 字重回退不一致
- **位置与选择器**：`/zh/` 全站（重点 `.tagline`、`.section h2`、`.card-summary`、`.repo-sum`、`.eyebrow` / `.stats dt` 等 mono 标签），对应 `html[lang="zh-CN"]`
- **证据**：
  - 对应状态截图：`zh-home-desktop-settled-full.png`、`zh-home-mobile-settled-full.png`、`zh-detail-desktop-settled-full.png`、`dark-zh-home-desktop-settled-full.png`。
  - **汉字负字距实测**：`.tagline` 声明 `letter-spacing: -0.03em`（`global.css:256`），`.section h2` 声明 `-0.04em`（`global.css:326`），均未按语言区分。自跑实测 `zh-home-desktop`：31.2px 中文 tagline 字距 **-0.936px**，32px 中文 h2（`精选作品` 等）字距 **-1.28px**；`zh-home-mobile`：20.8px 中文 tagline 字距 **-0.624px**，23.2px 中文 h2 字距 **-0.928px**。汉字字身框（em square）自带设计好的左右留白，不像拉丁字母靠字偶距/负 tracking 收紧；-0.04em 会把相邻汉字左右轴承直接吃掉约 4%。（注：`.card h3` 与详情页 `h1` 虽也有 -0.03em/-0.05em，但其内容是英文仓库 slug，不在此批评之列。）
  - **hero 标题断词实测（逐字符 `Range` 按行聚类）**：
    - `zh-home-desktop` `.tagline` 折行为：第 1 行 `'面向动漫、Galgame、轻小说、游戏截图与表'`，第 2 行 `'格对比的本地优先工具。'`——双音节词**「表格」被拦腰拆成「表 / 格」**。
    - `zh-home-mobile` `.tagline` 折行为：第 1 行 `'面向动漫、Galgame、轻小说、游戏截'`，第 2 行 `'图与表格对比的本地优先工具。'`——**「截图」被拆成「截 / 图」**。
  - **摘要孤词与孤字寡行实测**：`zh-home-mobile` 卡片摘要 `'轻小说浏览与阅读记录 PWA，内置 Bangumi'` / `'条目。'`（末行 4.7ch）；列表摘要出现 `'…透明点击穿透窗'` / `'口。'`（末行仅「口。」2 个字符，3.1ch）。`.card-summary` 与 `.repo-sum` 均未设置 `text-wrap`（`global.css:429-434, 560-565`）。
  - **字重 500 在中文回退落空（推断风险，按 CSS 字体匹配规则推导）**：`.tagline` 设 `font-weight: 500`（`global.css:253`）。`--sans`（`global.css:59`）为 `"Space Grotesk", "Helvetica Neue", Helvetica, Arial, sans-serif`，**未显式声明任何中文字体族**，汉字直接落入系统 generic `sans-serif`（Windows 上为 Microsoft YaHei）。标准 Windows 的微软雅黑（`msyh.ttc`）通常只含 Regular(400) 与 Bold(700)、不含 Medium(500)——英文 tagline 吃到 Space Grotesk Medium 500，中文 tagline 在 Windows 上却回退匹配为 400 常规体，导致中英切换时副标题粗细气质不一致。同时 `.eyebrow`、`.stats dt` 等 `--mono` 标签（`global.css:58`）把 `PingFang SC` / `Microsoft YaHei` 排在 `Consolas` 之后，形成「拉丁/部分符号 IBM Plex Mono（等宽）+ 汉字系统比例黑体」的混排，并叠加 `letter-spacing: 0.04em`（实测 0.48px）作用到汉字字间，中文与两侧 `·` 的空格叠加后字间松紧不一。
- **为什么这是审美问题**：英文版好看的 `-0.03em/-0.04em` 紧排是无衬线展示字的风格化手段，搬到汉字上却是负资产——它让 `精选作品` 这类短标题笔画拥挤、失去汉字应有的端正呼吸。「表/格」「截/图」断词和「口。」寡行则破坏了中文阅读的词组完整性（眼动词组知觉被打断），而这些问题恰恰出现在首屏最显眼的 31.2px 副标题里。BRIEF 允许 CJK 用系统字体回退，但「允许回退字体」不等于「允许沿用拉丁 tracking 和任由断行」。
- **修复建议（0 JS 约束内）**：全部纯 CSS（`Base.astro:51` 已正确输出 `<html lang="zh-CN">`，可用 `:lang(zh)` 精确作用，不误伤英文页）：
  1. 追加：`:lang(zh) .tagline { letter-spacing: 0.01em; font-weight: 400; }`（若希望副标题更醒目可设 `700` 用真实 YaHei Bold / PingFang Semibold 匹配，避开无字体的 500 中间档；选 400 时靠 31.2px 字号与 `--ink` 色保持与正文的层级）以及 `:lang(zh) .section h2 { letter-spacing: 0.01em; }`。
  2. 给 `.tagline, .card-summary, .repo-sum` 增加 `text-wrap: pretty`（纯 CSS，渐进增强：支持的 Chromium/Edge/Safari 会自动避免单词/短尾寡行并优化末行长度，不支持的旧浏览器只是退回当前折行，零破坏；无 a11y 负面影响，不插入 U+2060 等隐形字符污染复制与搜索）。
  3. 对 `:lang(zh)` 下含中文的 mono 标签（`.eyebrow`、`.stats dt`、`.lede`）把 `letter-spacing` 降到 `0.02em` 或 `0`，缓解汉字被额外撑开导致的松散感。若还想微调中英文基线/字面大小差，可在 `--sans` 中显式补上 `"PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", "Noto Sans SC"`（纯字体族名、不打包字体文件，符合离线约束），避免落到未指定的 generic `sans-serif` 产生平台漂移。
  - **风险**：`text-wrap: pretty` 会让英文 tagline 三行断点重新分配（例如把末词上提或让前两行略短），需对比确认首屏高度变化（英文 tagline 容器高可能减少一行 39px，使 hero 更紧凑，通常是正向收益）。

### [P1] [实证确认] [G06, G04, G05] About 页排印双重失守：`.about-body` 死选择器让正文满栏 976px，且 152px「关于」下直接接 13.44px 负 margin 小字造成 11.3 倍字阶断崖
- **位置与选择器**：`/about/` 与 `/zh/about/` 的 `main .section > p`（`about_p1`、`about_p2`）与 `main > .hero + .lede`（`AboutBody` 首节点）
- **证据**：
  - 对应状态截图：`en-about-desktop-settled-full.png`（`zh-about` 无预拍截图，已自跑 Playwright 访问 `/zh/about/`）。
  - **死规则证据（源码逐行核对 + 容器实测）**：`global.css:972-974` 写有 `.about-body p { max-width: 70ch; }`，但 `AboutBody.astro:8-38` 的根节点是 `<p class="lede">` 与三个 `<section class="section">`，**没有 `.about-body` 包裹层**；`src/pages/about.astro:13-19` 与 `src/pages/zh/about.astro:13-19` 也都是直接把 `<AboutBody>` 放在 `<main id="main">` 里，无 `.about-body` 容器。因此该规则在 `/about/` 与 `/zh/about/` 上**匹配 0 个元素**。
  - **实际行宽**：自跑实测 `.wrap` 在 1440px 视口下内容宽固定为 **976px**，`.section` 为通栏块；于是失去 `max-width` 的 `about_p1`（`ui.json:51`）与 `about_p2`（`ui.json:52`）实际块宽均为 **976px**，字号为 body 默认 `16px`、行高 `1.6`（25.6px），外边距为浏览器默认 `margin: 1em 0`（16px，全局未重置 `p` margin）。换算容器行宽：976px 约合 **101.7ch**（按 16px Space Grotesk `0` 字宽 ≈9.6px 计算），即使按 G06 上限 75ch 也超出约 36%；中文版每行可容纳 `976 ÷ 16 ≈ 61` 个全角汉字（纯算术），远超中文舒适行长（约 28–40 字/行）。而在同一页面上方/下方的 `.principles dd` 却有 `max-width: 62ch`（`global.css:899-904`）——同一页里说明正文跑到 976px，紧随其后的定义列表却在约 62ch 处齐齐右折，右边界落差近 380px。
  - **首屏字阶断崖**：`about.astro:16` 与 `zh/about.astro:16` 的 `<h1>` 未做任何局部字号覆盖，直接继承全局 `h1 { font-size: clamp(4.2rem, 15vw, 9.5rem); line-height: 0.92; letter-spacing: -0.05em }`（`global.css:233-239`）→ 1440px 下字号 **152px**、字距 **-7.6px**（`metrics.json` 与自跑实测首页 h1 均为 152px / -7.6px）。英文是 5 字母 `About`，中文版则是两个汉字 **`关于`** 以 152px、-0.05em 紧排渲染。紧接着 `AboutBody.astro:8` 输出 `<p class="lede">`，`.lede` 样式为 `margin: -0.35rem 0 1.2rem`（负上 margin -5.6px，`global.css:342-347`）、`font-family: var(--mono)`、`font-size: 0.84rem`（**13.44px**，自跑实测）、`color: var(--muted)`——它本是为紧跟 `.section h2` 下方做的「表注」样式，却被直接放在了整页 152px 大标题下方，形成 **152px → 13.44px（11.3 倍落差）** 的字阶断层（对比首页 h1 152px → tagline 31.2px，仅有 4.9 倍且有 500 字重过渡）。
- **为什么这是审美问题**：正文行长是编辑排印的底线。100ch 以上的英文长行与 61 字/行的中文长行会让视线在折返下一行时极易串行，G06「阅读行宽 ≤75ch」形同虚设；而正文与 `.principles dd` 右缘忽宽忽窄，使 About 页失去网格列线的约束感。首屏 152px 巨字与 13.44px 灰色 mono 小注之间没有任何中间过渡层级（既没有 31px tagline，也没有 18px lede），让页面标题像海报残片、导语像页脚注释，`关于` 二字尤其头重脚轻。
- **修复建议（0 JS 约束内）**：
  1. 改 CSS 选择器（零 DOM 变动，最低风险）：把 `global.css:972` 的 `.about-body p` 改为 `main .section > p:not(.lede):not(.topics)`，`max-width` 设为 **`62ch`**（与 `.principles dd` 的 62ch 对齐）。62ch 对英文约 62 字符（≤75ch 达标）、对中文约 37 个汉字/行，两种语言都舒适，且右边界与上下 `.principles` 完全对齐。同时给这两段正文显式 `margin: 0 0 1em; line-height: 1.65;`，用可控段距替代浏览器默认 margin 折叠。已核对其他页面 `main .section > p:not(.lede):not(.topics)` 只可能命中首页 `.elsewhere p`（单行短链接，62ch 无影响），不会误伤详情页 `.topics` 或 `.lede`。
  2. 把 About 页导语升级为真正的 lede 层级：在 `AboutBody.astro:8` 把该 `<p class="lede">` 换成 `<p class="about-lede">`（或在 CSS 中针对 `.hero + .lede` 特指覆盖，零 DOM 改动），样式设 `margin: 1.25rem 0 0; max-width: 52ch; font-family: var(--sans); font-size: 1.2rem; line-height: 1.5; color: var(--muted); letter-spacing: 0;`；并让 About 页 `h1` 在中文下收敛（如 `:lang(zh) main > .hero h1 { font-size: clamp(3rem, 8vw, 5.5rem); letter-spacing: 0.01em; }`，英文可保留 152px 或同步降至 `clamp(3.5rem, 9vw, 6rem)`）。副作用：About 首屏从「巨字+小注」变成常规内页标题+导语，个性略收敛但可读性与专业感大幅提升。

### [P2] [实证确认] [G04, G06, N04] 「12px/13px 两档收敛」在级联中并未兑现：12–15.04px 内并存 8 档字号，统计大数字 faux-bold，徽标圆角与线条语言不统一
- **位置与选择器**：`.card-num`、`.card-lang`、`.card-links`（及 `a.demo` / `.src`）、`.site-nav`、`.repo-num`、`.lede`、`.tagline2`、`.footer`、`.stats dd`、`.idx`
- **证据**：
  - 对应状态截图：`en-home-desktop-settled-full.png`、`zh-home-desktop-settled-full.png`、`en-home-mobile-settled-full.png`、`dark-zh-home-desktop-settled-full.png`。
  - `global.css:1034` 注释明写「辅助字号收敛到 12px / 13px 两档，减少 0.3–0.6px 微差字阶」，随后 `1035-1048` 只把 9 个选择器改成 `0.75rem`。但同一首页上未覆盖/漏网的字号（括号内为来源与自跑实测/精确 rem 换算值）：
    - **12px**：`.card-lang`（实测）、`.stats dt`（实测）、`.eyebrow`（实测）、`.pill`、`.tag-archived`；
    - **12.48px**（`0.78rem`）：`.card-num`（`global.css:392`，未在 1035 覆盖列表内）、`.footer`（`global.css:602`）；
    - **13.12px**（`0.82rem`）：`.site-nav`（实测 13.12px，`global.css:177`）、`.repo-num`（`global.css:507`）；
    - **13.44px**（`0.84rem`）：`.lede`（实测 13.44px，`global.css:346`）、`.crumb`（实测 13.44px，`global.css:780`）；
    - **13.76px**（`0.86rem`）：`.card-links`（`global.css:453`），`.card-links` 内的 `.src` 与 `a.demo` 均未声明 `font-size`，继承 13.76px；
    - **14.08px**（`0.88rem`）：`.tagline2`（实测 14.08px，`global.css:271`）；
    - **14.4px**（`0.9rem`）：`.repo-sum`（实测，`global.css:563`）；
    - **15.04px**（`0.94rem`）：`.card-summary`（实测，`global.css:432`）。
    仅 12–15.04px 之间就有 **8 档**不同计算字号，G06「字号梯度 ≤5」全页更远不止 5 档（连 h1/h2/h3/stats 共约 18 档）。
  - **同一行内的亚像素错配**：`.card-top` 用 `display: flex; align-items: center`（`global.css:379-385`），左侧 `.card-num` 是 **12.48px**、`line-height: 1`（盒子高 21.46px），右侧 `.card-lang` 是 **12px**、`line-height` 继承 `1.6`（行盒高 19.2px）——两个字号的差只有 0.48px（低于感知阈值却迫使浏览器走不同的灰阶抗锯齿），且行高倍率 1.0 vs 1.6 让基线对不齐。
  - **64px 统计数字吃伪粗体**：`.stats dd` 声明 `font-family: var(--mono); font-weight: 700; font-size: clamp(...4rem)`（实测 64px，`global.css:301-309`），但 `@font-face` 只为 `"IBM Plex Mono"` 声明了 **400 和 500** 两个字重（`global.css:28-41`；700 只声明给了 Space Grotesk，`21-27`）。按 CSS Fonts 匹配规则，浏览器只能选中 500 字面并施加合成加粗（faux-bold），同时还给等宽数字加了 `letter-spacing: -0.04em`（64px 下 -2.56px）压缩固定字宽。`Base.astro:71-73` 预加载的字体里也没有实际用于 `.idx` 的 IBM Plex Mono 500。
  - **几何与线条方言混杂**：同样表示「序号」的 `.idx` 是无圆角锐利黄方块（`border-radius` 默认 0，`global.css:330-340`），`.card-num` 却是 `border-radius: 3px` 的藏青圆角块（`global.css:396`）；而全站所有主结构横线（`.hero-copy`、`.section h2`、`.stats`、`.facts`、`.pn`）都是 2px 藏青实线，唯独 `.footer` 用了 **`border-top: 2px dashed var(--line)`**（2px 虚线，`global.css:596-603`），像优惠券裁剪线。
  - 色彩可辩护项（避免误伤）：`.card-num` 藏青底黄字 vs `.idx` 黄底藏青字的颜色反相是合理的主次分层，应保留；`--muted`（`#46566e`）在 `--bg`（`#eef3fa`）上按 WCAG 相对亮度公式手算约 **6.67:1**，远超 AA 4.5:1（未跑 APCA 探针，不断言 `E01-APCA` Lc 值），小标签对比度不是缺陷。
- **为什么这是审美问题**：排印的「贵气」来自少而准的档位。12px 与 12.48px 并排不会让人觉得「层次分明」，只会让人眼觉得字体渲染发虚、基线发毛；伪粗体 mono 在 64px 这种展示尺寸上会糊掉字腔开口，与旁边 Space Grotesk 700 的干净轮廓形成质感落差。`.idx` 直角与 `.card-num` 3px 圆角、2px 实线与 2px 虚线混用，则把原本接近国际主义直角秩序的几何语言拉回「组件库默认 border-radius 随手拼」的习惯。
- **修复建议（0 JS 约束内）**：
  1. 真正收敛辅助字号：把 `.card-num`、`.footer`、`.lede`、`.crumb`、`.repo-num` 统一为 `0.75rem`（12px）或 `0.8125rem`（13px）中的一档（建议：标签/序号统一 **12px**，`.site-nav` 保留 **13px** 以保导航可读性；正文描述类收敛为 `.repo-sum` 与 `.card-summary` 统一 `0.9rem` 14.4px 或 `0.9375rem` 15px 一档）；`.card-lang` 显式设 `line-height: 1` 消除行盒差；`.card-links` 显式设为 `0.875rem`（14px）或 `0.8125rem`（13px）并明确 `a.demo` 字号。把清理后真正用到的两个 meta 字号定义成 `--fs-meta` / `--fs-nav` 变量，杜绝散写 `0.78/0.82/0.84/0.86/0.88rem`。
  2. `.stats dd` 把 `font-weight` 从 `700` 改为 **`500`**（直接调用已自托管的真实 IBM Plex Mono 500 轮廓），`letter-spacing` 从 `-0.04em` 改为 `-0.02em` 或 `0`。副作用：500 真实字面比伪粗体略细、字腔更通透，若觉得 64px 下不够重，应补声明自托管 IBM Plex Mono 700 woff2 文件（属字体资产补充，不违反自托管约束，但需评估多一个字体文件的加载体积）——优先试 500 真轮廓。
  3. `.card-num` 设 `border-radius: 0` 与 `.idx` 统一（或全站小徽标统一 2px，但直角最贴合 `.idx` 与藏青横线语言）；`.footer` 的 `2px dashed` 改为 `1px solid var(--line)` 或 `2px solid var(--line)`（因其内容只是次要版权信息，推荐 `1px solid var(--line)` 避免与上方 `.pn` 的 2px 主结构线争抢）。

### [P2] [实证确认] [G01, G04, N04] 页头语言开关与导航排印脱节，eyebrow 白条内两段元信息被拉开 866.9px
- **位置与选择器**：`.site-header` 内的 `.brand`、`.lang-switch`、`.site-nav`；`.hero > .eyebrow`（`/`、`/zh/`、`/about/`、`/zh/about/`）
- **证据**：
  - 对应状态截图：`en-home-desktop-settled-full.png`、`zh-home-desktop-settled-full.png`、`en-about-desktop-settled-full.png`。
  - **语言开关像品牌附件而非导航控件**：`SiteHeader.astro:15-24` 中 `.lang-switch` 在 `.site-nav` 外部，因此不继承 `.site-nav` 的 mono 字体（`global.css:171-178`）。自跑实测桌面：`.brand` 盒 `x=232, w=88.92`（右缘 320.92），`.lang-switch` 盒 `x=328.92, w=50`——两者间距仅 **8.00px**（`global.css:143` 的 24px column-gap 被 `global.css:1053` 的 `margin-left: -1rem` 抵消成 8px）；`.lang-switch` 字号实测 **16px**、Space Grotesk/YaHei、`font-weight: 500`，带 `1px solid var(--line)` 边框和 4px 圆角（`global.css:191-198`）；而右侧所有同级导航链接（含 `GitHub ↗`）在 `x=806.14–1208` 区间，统一为 **13.12px IBM Plex Mono 400**、无边框、`--muted` 色。语言切换在功能和层级上是导航的同类项，却穿着 16px 无衬线加框「标签」的衣服贴在 Logo 旁边，右边才是 13px mono 导航，头部左簇视觉上变成 `[黄块] Deckard [中文]` 三件套。
  - **eyebrow 白条内巨大虚空**：实测桌面 `.eyebrow` 盒 `x=232, w=976, h=36.75`（白底 `--card` + 1px 藏青边框 + `padding: 0.45rem 0.85rem`），`justify-content: space-between`（`global.css:212-231`）；左侧文字起点在左内边 `x=246.6`，黄色 `PORTFOLIO` 小标签实测位于 **`x=1113.5`（右缘 1193.41）**——黄色标签左缘距左侧内边起点达 **866.9px**。两段本属同一行元数据（`xyykmkefke · primary` 与 `PORTFOLIO`）被一个 976px 宽的白色细框拉到天各一方，黄色块悬在最右端像孤立的角标；在 152px `Deckard` 上方还额外加了一条通栏白框线（紧接着下面 `.hero-copy` 又是一条 2px 藏青线，再往下 `.stats` 又是一条 2px 线）。
- **为什么这是审美问题**：导航与元信息的字体家族/字号一致是编辑网格的基本语法。16px 加框的语言按钮插在 17.28px 粗体品牌右侧仅 8px 处，产生 `[G01]` 错误分组——它看起来属于品牌标识（像版本号徽章），而不属于右上导航。eyebrow 则是 `space-between` 在大容器上的典型副作用：两端对齐只在宽度适中时制造张力，拉到 976px 宽就成了中间 800 多像素的空白断裂，并让 1px 白框像搜索框/输入框，与下面无框巨字和 2px 重横线的层级语言打架。
- **修复建议（0 JS 约束内）**：
  1. 保留现有 DOM 顺序（`SiteHeader` 的 `brand → lang → nav` 是作者刻意维持的「DOM = 视觉 = Tab 顺序」，符合 `H06`，**不要**把语言开关移到导航最右侧破坏 Tab 视觉流），只统一排印：给 `.lang-switch` 设 `font-family: var(--mono); font-size: 0.82rem; font-weight: 500;`（与 `.site-nav` 13.12px mono 一致），或进一步与 `.site-nav a` 同色（`color: var(--ink)` 保持可识别即可，边框可保留细线以作切换入口提示），并将 `margin-left: -1rem` 改为 `-0.5rem` 或 `0` 让品牌与开关间距回到 12–24px 的明确分组距离。
  2. `.eyebrow` 去掉两端硬拉：改为 `width: fit-content; max-width: 100%; justify-content: flex-start; gap: 0.85rem;`（保留 `flex-wrap: wrap` 防窄屏溢出）。这样它缩成一个约 320px 宽的紧凑规格标签条，黄色 `PORTFOLIO` 紧挨 handle 标签右侧，消除 866.9px 断裂，也撤掉一条多余的全宽细框线，让 `.hero-copy` 的 2px 横线成为 h1 下方唯一的结构分隔。副作用：失去 eyebrow 与 `.wrap` 右缘 1208 的顶对齐，顶部少一条横向锚线，换来更干净的编辑留白（推荐，视觉更自由而非涣散；若坚持保留通栏框，至少改 `justify-content: flex-start` 让两段文字靠左聚拢）。

### [P2] [实证确认] [G04, G06, G01] 详情页与底部精修：`.claims` 容器行宽 95ch 且无悬挂缩进，移动端 `.evidence-src` 44px 内联盒撑爆段落行高，h2 行高继承 1.6 与规则前留白 96/64 不一
- **位置与选择器**：`/p/<name>/` 与 `/zh/p/<name>/` 的 `.detail-head h1`、`.claims li`（及 `::before`）、`.claims + .lede` 内 `.evidence-src`、全局 `.section h2`、首页 `.hero` 与 `.footer`、详情页 `.facts`（条件列）
- **证据**：
  - 对应状态截图：`en-detail-desktop-settled-full.png`、`zh-detail-desktop-settled-full.png`、`en-detail-mobile-settled-full.png`。
  - **`.claims` 行长与悬挂缩进**：自跑实测桌面 `.claims li` 盒宽 `w=976px`，按实测 `chU` 换算容器行宽达 **95.0ch**（16px / 行高 25.6px，无 `max-width`，`global.css:859-863`）。当前 `bangumi-anime-library` 两条 claim 较短（单行 57.6ch 与 43.6ch）未超 75ch，但容器余量高达 95ch，更长 README claim 会一路排到 85–95ch（超 75ch 部分为推断风险）。更严重的是移动端折行实测（`zh-detail-mobile`）：第一条 claim 折为 `'Built-in Bangumi seasonal anime data,'` / `'1990–2026 — no account, no backend'`；因 `li` 的 padding 为 `0.75rem 0`（左右 0）、无 `text-indent`，而标记 `■` 是行内 `li::before`（`global.css:867-873`），**第二行文字直接折回 `li` 左缘 `x=20`（`■` 正下方）**，而不是对齐到第一行正文起点。
  - **`.evidence-src` 撑爆行内行高**：自跑实测 `zh-detail-mobile` 的 `.lede`（13.44px / 行高 21.5px）折行为第 1 行 `'每一条均来自仓库 README 原文，于 2026-12-26 逐字'`、第 2 行 `'复核。 README ↗'`。而 `global.css:1091-1097` 把 `.evidence-src` 列进了移动端 `display: inline-flex; align-items: center; min-height: 44px` 列表——一个 **44px 高的 inline-flex 盒子**被塞进 21.5px 行高的段落第 2 行，迫使该行行框膨胀到 ≥44px（正常行距的 2 倍以上），且行内 `inline-flex` 以其首个基线对齐，旁边的 `复核。` 与 `README ↗` 基线/上下间距都被拽变形。
  - **详情 h1 字阶跨度与断行隐患**：实测 `en-detail-desktop` 的 `h1` 为 **86.4px**（`clamp(2.8rem, 8.5vw, 5.4rem)`，`global.css:795-799`），行高 0.92（实测盒高 79.48px）、字距 `-4.32px`，下面直接接 18.4px 的 `.tagline`（4.7 倍落差，中间没有任何小标题层级），其 `.facts dd` 也只有 16.8px。`.detail-head h1` 还带 `overflow-wrap: anywhere`（`global.css:798`）：移动端 clamp 下限 `2.8rem` = **44.8px**，在 350px 宽里遇到 20–25 字符的仓库 slug 时，除了连字符断点外允许任意字符间紧急断词（如 `libr` / `ary`），配合 0.92 行高（41.2px）多行挤排存在上下行字母升降部相碰风险（推断风险：基于 CSS 属性，未逐页实测所有 slug 断点）。
  - **h2 行高继承 1.6 与区块上留白 96 vs 64**：`.section h2`（`global.css:317-328`）没有声明 `line-height`，继承 body 的 `1.6`——`metrics.json` 实测 32px h2 的 `lh` 为 **51.2px**，自跑实测 h2 盒高 **66.78px**，`.idx` 黄块高仅 **26.42px** 却被迫距 2px 顶线 **27.97px**（`2px 边线 + 13.6px padding + (51.2-26.42)/2 半行距 = 27.99px`），黄块上方悬空 26px 空白；移动端同样盒高 52.72px、`.idx` 距顶线 20.93px。纵向节奏上，自跑实测首页 `stats` 底边（`y=672.92`）到 `#selected` `h2` 顶线（`y=768.92`）相距 **96px**（`.hero` 下 padding 32 + `.section` 上 padding 64），而精选卡底（`y=1344.48`）到 `#all` `h2` 顶线（`y=1408.48`）却只有 **64px**（`.section` 上 padding 64）——同样是「2px 结构横线之前的留白」，一条 96px、一条 64px（1.5 倍跳变）。另外详情页底部 `.pn` 顶线（`y=1243.56`）到 `.footer` 虚线顶（`y=1395.56`）相隔 152px，页脚前空间偏散。
  - **条件性缺列（推断风险）**：`src/pages/p/[name].astro:68-73` 用 `{r.language && ...}` 条件渲染第二格，而 `.facts` 固定 `repeat(3, minmax(0,1fr))`——若某个仓库 `language` 为空，只会渲染 2 格占 2/3 宽度、右侧空一格（未逐仓库核对 `snapshot.json` 空值数量，标推断风险）。
- **为什么这是审美问题**：悬挂缩进是列表排印的基本功，`■` 下面压着第二行文字会让标记符号像句首乱码而不是项目符号；95ch 容器余量违反 G06 的行长护栏。把 44px 触控按钮强行做成段落内的 `inline-flex` 是为移动端热区指标牺牲文字行盒的典型副作用，段落最后两行一疏一密，肉眼可见地「崴了一下」。h2 的 51.2px 大行高把 26px 黄块悬浮在离顶线 28px 的半空，削弱了「2px 粗线 + 编号黄块」本应紧咬在一起的锚点感；96px 与 64px 交替出现则让页面垂直呼吸像节拍不稳。
- **修复建议（0 JS 约束内）**：
  1. `.claims li` 增加 `max-width: 72ch` 并建立悬挂缩进：推荐 `display: flex; align-items: baseline; gap: 0.75rem;`，同时 `.claims li::before { margin-right: 0; flex: none; }`（flex 自动按项目文字列对齐第二行，无需手算 `em`；注意 `vertical-align: 0.15em` 对 flex item 不生效，若需小方块略上移可改 `position: relative; top: -0.12em;`）。若不想改 flex，也可用 `padding-left: 1.2em; text-indent: -1.2em;`（行内 `::before` 字号为 `0.65em`，其 `margin-right: 0.7em` 是相对自身 10.4px 计算约 7.28px，标记总推进约 17–18px，1.2em≈19.2px 接近对齐，需肉眼微调）。纯 CSS，0 JS，无 a11y 副作用。
  2. 移动端不要把 `.evidence-src` 留在段落行内硬撑 44px：在 `@media (max-width: 640px)` 给 `.claims + .lede` 设 `display: flex; flex-wrap: wrap; align-items: center; gap: 0.2rem 0.5rem;`（或让 `.evidence-src` 在移动段落中作为 `flex-basis: 100%` 的独立链接行）。这样说明文字保持 21.5px 正常行高，`README ↗` 链接独占一个 ≥44px 高的触控热区，**同时保住 44px 热区和文字行盒**（不建议简单粗暴把链接改回 `min-height: 0`，那会牺牲触控目标尺寸）。
  3. `.section h2` 显式加 `line-height: 1.25;`（32px 下行高 40px，h2 盒高由 66.78 缩至约 55.6px，黄块自然贴近顶线），移动端 23.2px 下同理收紧；把 `.hero` 的 `padding: 48px 0 32px` 下 padding 在存在后续 `.section` 时归零（如 `.hero:has(+ .section) { padding-bottom: 0; }`，或直接改 `.hero { padding-bottom: 0 }` 并检查无 `.section` 紧跟的页面），使 `stats` 底线到 01 顶线也变成 **64px**，与后续所有 section 之间的 64px 统一。`.detail-head h1` 移动端把下限从 `2.8rem` 降到 `clamp(2.1rem, 9vw, 5.4rem)` 并把多行时 `line-height` 提到 `0.98`，降低长 slug 折行挤压。`.facts` 若遇 `language` 缺失导致缺列，可在模板给 `.facts` 加一个按实际列数计算的类（纯服务端构建时计算，0 客户端 JS）或改用 `grid-template-columns: repeat(auto-fit, minmax(220px, 1fr))` 让两格均分整行。

---

## 4. 反方辩护：哪些批评是「矫情」或不应改的

1. **G03「禁止贯穿全屏 1px 线」在本站适用过度，绝不应据此删掉横线或改成圆角悬浮卡**。SKILL.md 自己注明该工具主要面向 PWA/Hash SPA 应用页，G03 反对的是仪表盘里割裂卡片海拔、压平层级的通栏灰线。本站是瑞士编辑型作品集，横线就是骨架本身：而且实测本站**没有一条线贯穿全屏（100vw）**——所有 `.hero-copy`、`.section h2`、`.stats`、`.facts` 横线全部收在 `.wrap` 的 976px 内（仅占 1440 视口宽度的 **67.8%**，左右各留白 232px），且结构主横线是 **2px 藏青实线（`var(--ink)`）**，不是 1px 浅灰线；1px `--line` 细线只出现在 `.repo`、`.principles`、`.claims`、`.stats` 内部做行/列分隔，具备清晰的 tabular 分组语义。删线或把 `.repos` 改成一堆分散圆角卡片，会直接毁掉本站最像瑞士网格的部分。
2. **精选区「第一行 2 张大卡、第二行 3 张小卡」（2+3）的不对称本身成立，不是「为了不对称而不对称」**。它在 `repeat(6, 1fr)` + 16px 等距 gutter 内用 `span 3 + span 3` 与 `span 2 + span 2 + span 2` 做复合栏，外侧左边界 232、右边界 1208 严格对齐， gutter 统一 16px——这是 Müller-Brockmann 网格教科书式的 6 栏组合。生硬感不来自 2+3 构图，而来自上面指出的 27.9ch 窄摘要行内孤词和上方 `.hero-copy`/`.stats` 没踩进这 6 条栏线。若为了「整齐」硬改成五张同宽卡，或在第二行右侧留一块空白格，反而会丢掉 2+3 的重心递进或留下难看的残格。
3. **卡片底部 `margin-top: auto` 让同一行 CTA 底边对齐是正确的瑞士公共基线，不应为了贴紧描述而取消**。在同排卡片高度不一的情况下，让 `Live demo` / `Source` 按钮底边落在同一水平线上，能把视线收束到干净的网格横线上。该改的只是 `.card-summary` 多出来的 `margin-bottom: 0.6rem` 与父级 `gap` 叠出的 19.2px 最小间隙，而不是底部对齐本身。
4. **详情页 `.tagline` 行长、英文移动端 tagline 断行、12px `--muted` 标签对比度都不该被误杀**。自跑实测详情页 `.detail-head .tagline` 容器宽 809.59px（**68.6ch**，`max-width: 44em` 生效，`global.css:805`），82 字符英文单行舒展、行高 1.45（26.68px）非常舒适，远好于首页窄栏，不应嫌它宽。英文移动端 tagline（20.8px / 行高 26px）实测三行为 `24ch / 18.8ch / 21ch`（`'Local-first tools for anime, visual'` / `'novels, light novels, game'` / `'screenshots, and table diffs.'`），无孤词、比例匀称，是好的移动端 ragging。`--muted #46566e` 在纸白底上 WCAG 对比度约 6.67:1，12px mono 大写标签配 `0.04em` 字距清晰可读，保留它与 `--ink` 之间的灰度阶梯反而有利于层级，不要一刀切全改深。
5. **移动端页头两行排布与「0 JS / 系统 CJK 回退 / 自托管双字体」硬约束应坚定保留**。移动端把 `.site-nav` 整体放到第二行并用 `space-between` 排开（实测导航右缘精确对齐 370px、语言开关右缘也在 370px），视觉干净且右轴对齐，绝不能被误判为 `navWrapped` 去推翻页头。中英文页面共用同一套骨架时，精选卡外框坐标完全逐像素一致（如桌面 `x=232 / 727.98`、第二行 `w=314.66` 等），这种跨语言几何稳定性正是自托管 Space Grotesk + 系统 CJK 回退策略的红利——要修的是字距与断词，不是去打包几 MB 中文字体文件。

---

## 5. 如果只能改 3 件事

1. **移动端 `.repo` 视觉流归位与首行对齐（纯 CSS）**：在 `max-width: 640px` 用 `.repo` 内层 `div` flex 列 + `.repo-head { display: contents }` + `order` 把 `.repo-sum` 提到 `.repo-actions` 之前，并让 `.repo-num` 按 44px 高居中——不改 DOM、不加 JS，消除「标题→按钮→描述」倒置撕裂和 `01`/标题基线错位，屏幕阅读器原有顺序不退化。
2. **一行 CSS 同时救回行宽、孤词与中文负字距**：把失效的 `.about-body p` 改为 `main .section > p:not(.lede):not(.topics)`（`max-width: 62ch`），给 `.tagline, .card-summary, .repo-sum` 加 `text-wrap: pretty`，并用 `:lang(zh)` 把 `.tagline` / `.section h2` 字距重置为 `0.01em`——投入极小，直接消灭 About 976px 百字长行、`diffs.`/`entries.`/`条目。` 寡行、「表/格」「截/图」断词、「口。」孤字和汉字被负字距挤压的问题。
3. **把 `.stats` 与 `.hero-copy` 锁进 6 栏网格并兑现两档 meta 字号**：`.stats` 改 `repeat(6, minmax(0,1fr))` + `column-gap: 16px`（子项 `span 2`、后两格 `padding-left: 22px`）、`.hero-copy` 改 `span 4 / span 2`（同步在 `≤860px` 重置 `grid-column: auto` 防隐式轨道溢出），并把漏网的 `.card-num` / `.lede` / `.repo-num` 等统一进 12px/13px、`.stats dd` 字重改真实自托管的 `500` 去 faux-bold——让三条横向数据/卡片区共享同一组垂直轴线，消除副轴落进 16px 槽沟与 12/12.48px 亚像素错配。
