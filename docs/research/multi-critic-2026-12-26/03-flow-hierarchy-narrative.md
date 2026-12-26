# 信息架构、视觉动线与首屏说服力批评报告（flow）

## 1. 视角与审查范围声明

我是受邀的「信息架构、视觉动线与首屏说服力批评家」（代号 `flow`），只关注「第一眼看什么、三秒懂不懂、往下滑顺不顺」，不逐像素纠缠字体微调，不推翻 0 JS / 自托管字体 / 藏青-黄-纸白色板硬约束，且全程未读取旧报告《审美审查-ui-commercial-critic-2026-12-26.md》及 `multi-critic-2026-12-26/` 下任何其他子代理文件。

- **亲自取得像素并原生查看的 12 张截图（均来自 `audit-io/multi-critic/shots/`）**：
  1. `en-home-desktop-top.png`
  2. `en-home-mobile-top.png`
  3. `zh-home-desktop-top.png`
  4. `zh-home-mobile-top.png`
  5. `en-detail-desktop-top.png`
  6. `en-detail-mobile-top.png`
  7. `en-detail-desktop-settled-full.png`
  8. `en-detail-mobile-settled-full.png`
  9. `en-about-desktop-settled-full.png`
  10. `en-about-mobile-settled-full.png`
  11. `en-404-desktop-settled-full.png`
  12. `en-404-mobile-settled-full.png`
- **证据边界（如实声明）**：我还调用 `inspect_images` 请求了 `en-home-desktop-settled-full.png`、`en-home-mobile-settled-full.png`、`en-home-*-selected-natural.png`、`dark-en-home-*-top.png`、`dark-en-detail-desktop-settled-full.png`、`zh-detail-desktop-settled-full.png` 与 `en-browse-*` / `zh-browse-*` 等图，但运行时对这些重复/后续请求只返回了「早前已检查」引用占位，未再把像素负载送入模型上下文。因此**本报告不对 browse 截图或首页暗色/全页截图声称亲眼所见**；凡涉及 `/browse/` 与首页全页几何的判断，均明确标注来自 `metrics.json` 几何字段或 Astro/CSS 源码实证。
- **实测与数据源**：读取了 `metrics.json`（文档顶为基准的 `y/h/w/fs/opacity` 等；其 `opacity` 为拍摄瞬间滚动动画状态，`scrollHeight` 为整页高度），核对了 `src/pages/index.astro`、`src/pages/p/[name].astro`、`src/pages/browse.astro`、`src/pages/about.astro`、`src/pages/404.astro`、`src/components/{ProjectCard,BrowseBody,AboutBody,SiteHeader,SiteFooter}.astro`、`src/data/{site.json,site.zh.json,ui.json}` 与 `src/styles/global.css`（带精确行号）。本轮未另跑 Playwright 探针（现有 `metrics.json` 与首屏截图已足以闭合首屏几何论证），下文实测数值凡未特别说明均注明 `metrics.json` 或 CSS 计算值。

---

## 2. 总体审美判决

**本视角美学完成度评分：5.0 / 10**（拆分看：色彩/字族/线条等视觉表皮工艺约 7 分；首屏 3 秒说服力与信息动线约 4 分，按本视角职责综合为 5.0）。

**总评（不客气版）**：这是一个「视觉表皮有编辑腔、信息内核像仓库 README 索引」的作品集——它看起来像一份克制、冷峻的独立软件杂志封面，却不是一个能在 3 秒内说服招聘方或合作方的作品集。首屏用 152px 的 `Deckard` 纪念碑和一个几乎全空的白色 `eyebrow` 试样条反复宣告代号，既不解释 `Deckard` 是谁、和 `xyykmkefke` 是什么关系，也不给出一个作品名：桌面首屏底部只露出 38px 高、透明度约 0.33 的幽灵卡边，移动端更是把三个统计格纵向堆叠到 `2022` 被视口底边裁切、第一张项目卡退到 y=1023。往下滑以后，5 个精选项目用逐字相同的摘要和链接在 22 行目录里原地复读一遍，`#all` 一个区块就吞掉移动端全页 61.4% 的高度；全站正文区域没有一张作品截图（`<img>` 数量为 0），视觉工具全靠文字自述。详情页的线性骨架比首页清爽，但内容只有一句话简介、5 个不可点的标签和 2 条 README 句子；`About` 页通篇在讲构建管线、字体许可证和原则，却找不到一句关于作者本人是谁、会什么、怎么联系的话——整站更像一份写给 CI 和镜像站看的构建证明，而不是写给「人」看的能力叙事。

**架构红线 A/B/C/D 判定（严格按 `ui-commercial-critic/SKILL.md` 铁律一）**：

- **红线 A（首屏失衡）：未命中。**
  - 证据：`metrics.json` 中 `en-home-mobile.navLinks` 与 `zh-home-mobile.navLinks` 五项链接全部位于同一行 `y=74, h=44`（英文 `Selected / All projects / Browse / About / GitHub ↗` 的 `x` 依次为 20 / 91 / 194 / 250 / 302，`w` 为 63 / 94 / 47 / 44 / 68），在 `en-home-mobile-top.png` 与 `zh-home-mobile-top.png` 像素图中可确认**每个导航项内部文字均未折成两行**（例如 `All projects` 是一整行文字）。移动端顶部确实把 `brand + lang-switch` 放在第一行、把 `.site-nav` 整体作为第二行换行（`global.css:1069-1075` `width: 100%`），但这属于「导航容器整体换行」，按 BRIEF 提醒**不是 `navWrapped`**。
  - 控制区占比：整个 `.site-header` 高 140px（`hero.y = 140`），且 `SiteHeader.astro:15-24` 内**没有任何搜索框或筛选控件**；即便把详情页面包屑 `.crumb` 也算入顶部控制区（移动端约 44px），合计约 184px / 844px ≈ **21.8% < 30%**。单纯按导航栏算是 140/844 ≈ **16.6%**。
- **红线 B（动线与空间撕裂）：未命中（严格按字面触发条件），但存在一处高风险的近 B 类接近性缺陷（列入 P1 第 5 条）。**
  - 未命中理由：① 移动端横向溢出未发生——桌面 `metrics.json` `scrollWidth=1440`（与视口同宽），移动网格均用 `minmax(0, 1fr)`（`global.css:351-355, 627-634`），长项目名与链接均有 `overflow-wrap: anywhere`（`global.css:417, 529, 959, 988`），已查看的 6 张移动端截图视口边缘均无横向裁切（如实说明：未单独打印移动端 `documentElement.scrollWidth`，故不编造该数值）。② 主卡片 `.card`（`ProjectCard.astro:18-33`）内部顺序为编号/语言 → 标题 → 摘要 → 底部左对齐按钮组，标题与摘要紧邻（`gap: 0.6rem`），**不存在**「标题在左上、评分/状态孤立在右下角」的对角撕裂。
  - 需警惕的近 B 现象：在移动端 `All projects` 的 `.repo` 行里，`.repo-actions` 被设为 `flex-basis: 100%`（`global.css:1117-1123`），而 `.repo-actions` 在 DOM 里位于 `.repo-head` 内、排在 `<p class="repo-sum">` **之前**（`index.astro:90-105`），导致手机用户看到「标题 → 44px 高按钮行 → 摘要」，把标题和自己的摘要拆开了。这是真实的 P1 动线缺陷，但属于垂直流顺序打断而非卡片对角空间撕裂，不夸大判为红线 B。
- **红线 C（控件平铺）：未命中。**
  - 证据：全站源码中没有 `<button>`、`<select>`、`<input>` 元素，也没有 `nativeControls`；`.repo-demo`、`.repo-repo`、`a.demo` 都是导航 `<a>`，不是筛选下拉框或状态筛选按钮。即便列表里出现了 22 个 `repo ↗` 键帽样式的链接，它们也分散在 22 个独立项目行内（每行一个），并非「>5 个筛选下拉框 / 状态按钮未经收敛直接平铺在主界面控制区」。把作品集的外链 CTA 机械计入筛选控件数属于该公理在编辑型站点上的过度套用（符合 BRIEF 第 28 行的提醒）。但 CTA 视觉噪音过载是真问题，下文用 `[N08]`/`[G02]` 单独论处。
- **红线 D（运行时缺陷）：未命中。**
  - 证据：纯 Astro 静态构建、客户端 0 可执行 JS（无 IndexedDB、无 Hash SPA 路由、无客户端水合），不存在 IndexedDB 冷启动空态闪烁、Hash 筛选丢失或 JS 长任务 `longTasks.max > 50ms` 的机制基础。`prefers-reduced-motion: reduce` 下所有动画和 View Transition 均被显式关闭（`global.css:754-773`）。首页卡片在初始视口处半透明（`metrics.json` 记录首排卡片 `opacity = 0.327626`）是 CSS `animation-timeline: view()` 在 `animation-range: entry 0% entry 60%`（`global.css:742-752`）下的设计内入场态，不是内容缺失或运行时故障，但作为首屏视觉问题在下面批评。

**铁律一决策结论**：A/B/C/D 一条未命中 → 执行**【局部外科精修】**，不需要也不应该推翻 Astro 静态骨架或 0 JS 范式；所有建议均在现有页面模板内重排区块顺序、改写文案、收敛链接层级与调整 CSS 网格/间距完成。

---

## 3. 分级缺陷清单（P0 > P1 > P2）

**P0：0 条。** 未命中红线 A–D，已查看截图中未发现文字严重重叠、不可读对比度或阻断性横向溢出。

---

### [P1] [实证确认] [G01, G05, N08] 首屏空间被元信息吃光：桌面只见 38px 半透明卡边不见项目名，移动端 `2022` 被底边裁切且首项目退到 1.2 屏之外
- **位置与选择器**：`/`、`/zh/` 的 `.hero`、`.hero-copy`、`.stats` 与紧随其后的 `#selected .cards .card`
- **证据**：
  - `metrics.json`（`en-home-desktop`，视口 1440×900）：`.hero` 位于 `y=73, h=632`（底边 705）；`h1` `Deckard` 位于 `y=182, h=140, fontSize=152px`；`.stats` 三格位于 `y=546, h=126`（底边 672，数字字号经 CSS `clamp(2.45rem, 5.6vw, 4rem)` 在 1440px 下达到上限 **64px**，`global.css:301-309`）；`#selected` 标题区在 `y=705`，而第一张卡片位于 `y=862, w=480, h=225`，拍摄时 `opacity = 0.327626`。
  - 截图 `en-home-desktop-top.png` 像素观察：900px 视口内能看到导航、白色 `eyebrow` 条、`Deckard`、三行 tagline、右侧两行小字、`25 / 8 / 2022` 和 `01 Selected work` 标题；卡片在 y=862–900 只露出 **38px** 高的上边框和淡淡的 `01` / `JavaScript` 小签，**0 个项目标题、0 句项目描述、0 个 CTA 按钮露出**，且这截卡边因 `view()` 动画呈半透明幽灵状，第一眼像渲染未完成的残影。
  - `metrics.json`（`en-home-mobile`，视口 390×844）：`.stats` 在 ≤640px 被改成单列三行（`global.css:641-643`），三格分别为 `y=555, h=101`、`y=656, h=102`、`y=758, h=102`（第三格底边 **860 > 844**）。`en-home-mobile-top.png` 中 `ON GITHUB SINCE / 2022` 紧贴并被视口下边缘裁切，**首屏内没有 `Selected work`（位于 y=892），第一张精选卡直到 y=1023 才出现**（需向下滚动 1023px ≈ 1.21 个视口才见第一个项目）。中文 `zh-home-mobile-top.png` 稍好（第三格底边 834px 勉强入画），但 `Selected work` 标题在 y=866、首卡在 y=997，首屏同样是 **0 个项目**。
- **为什么这是审美问题**：格式塔的第一印象由「最大最完整的图形 + 最先出现的语义组块」决定。当前页面把最昂贵的首屏注意力预算分配给了自我命名和仓库计数，而真正承载信息 scent 的「作品」被推到折叠线以下；移动端三行各约 101px 高的统计格为「一个 12px 标签 + 一个 39.2px 数字」支付了超大纵向成本（接近性组块内部空旷，组块之间却被迫串联成墙）。首屏底部那截 `opacity≈0.33` 的卡边还违背了「边缘截断要传达可继续探索」的 scroll affordance——一个半透明的空框边不会诱发下滑，只会让人怀疑页面没加载完。
- **修复建议（0 JS 约束内）**：
  - 移动端 `.stats` 不要单列堆叠：在 `@media (max-width: 640px)` 保持 `grid-template-columns: repeat(3, minmax(0, 1fr))`（350px 宽每列约 116px，12px mono 短标签足够，或将 `ON GITHUB SINCE` 简化为 `SINCE`），仅去掉竖线改为顶部对齐；更彻底的方案是把移动端 `.stats` 改为一行紧凑文本带（如 `25 public repos · 8 live demos · since 2022`，14px mono）。仅此一项即可省下约 180–210px 纵向高度，让 `01 Selected work` 与首张卡标题进入 844px 首屏。
  - 桌面端将 `.hero` 的 `padding` 从 `48px 0 32px` 收至 `28px 0 20px`，`.eyebrow` 的 `margin-bottom` 从 `1.5rem` 收到 `0.75rem`，`h1` 上限从 `9.5rem`（152px）降至 `clamp(3.6rem, 10vw, 7rem)`（桌面约 112px），`.stats` 的 `margin-top` 从 `2.75rem` 降到 `1.5rem` 并把 `dd` 上限从 `4rem` 降到 `2.75rem`（44px）——合计可为首屏让出约 110–140px，使首排精选卡完整露出标题与一句话简介。
  - 把 `.card` 的 `animation-timeline: view()` 限定在 `:nth-child(n+3)`（首排可见卡不做入场淡入），或将 `animation-range` 改为 `entry 0% entry 30%`，避免首屏底边出现 `opacity≈0.33` 的幽灵卡框（`prefers-reduced-motion` 降级逻辑保持不变）。

### [P1] [实证确认] [N02, N04, N08, G04] 3 秒叙事失焦：双代号 `Deckard` / `xyykmkefke` 无映射解释，eyebrow 三重重复，右侧过程黑话喧宾夺主且 tagline 与精选错位
- **位置与选择器**：`/` 的 `.brand`、`.eyebrow`、`.hero h1`、`.hero-copy .tagline`、`.tagline-sub`、`.tagline2`，及 `src/data/site.json`
- **证据**：
  - `site.json:3-5` 同时定义 `"name": "Deckard"`、`"handle": "xyykmkefke"`、`"title": "Deckard · xyykmkefke"`，但首页和 About 正文没有任何一处解释两者关系或 `Deckard` 的含义（`ui.json:47-52` 的 About 文案里甚至没有 `Deckard` 或 `xyykmkefke` 字样，只有匿名的 `I / myself`）。访客第一秒看到左上品牌 `Deckard`，紧接着 `.eyebrow` 左端写 `XYYKMKEFKE · PRIMARY`、右端黄标签写 `PORTFOLIO`（`index.astro:36`，实测文本为间隔号 `·` 经 `text-transform: uppercase` 转为大写），随后 h1 又是 152px 的 `Deckard`——`Deckard` 在 182px 内出现两次，账号名却以全大写无解释地插在中间，`PRIMARY`（主入口）更是仓库/镜像部署语境的内部黑话。
  - `.eyebrow`（`global.css:212-231`）是一条宽 **976px**（桌面实测容器宽）、高约 37px 的白底描边通栏，里面只有两端 12px 等宽小字和一个约 80px 宽的黄色 `PORTFOLIO` 块，中间约 700px 是纯空白。它占着 h1 正上方最醒目的第一落点，却传递了「品牌名重复 + 代号缩写 + 页面类型自报家门」三个零增量信号。
  - `en-home-desktop-top.png` 像素实测：左侧 `.tagline`（字号达上限 `1.95rem` = **31.2px**，`global.css:251-258`）折成三行：`Local-first tools for anime, visual novels,` / `light novels, game screenshots, and table` / **`diffs.`**——最后一个词 `diffs.` 单独孤行（typographic widow）。右栏 `.tagline-sub` 是 17.92px 的 `Offline, gate-checked, disk-saved.` 加 14.08px mono 的 `Snapshot-driven · rebuilt offline`（后者硬编码在 `index.astro:42`；中文页对应显示 `快照驱动 · 离线重建`，见 `zh-home-desktop-top.png`）。
  - 文案与证据错位：`tagline` 点名五类领域「anime, visual novels, light novels, **game screenshots**, and **table diffs**」（`site.json:7`），但精选 5 项（`site.json:10-16`）是 3 个动漫/ galgame /轻小说库 + `cs2-schedule`（CS2 电竞赛程，不在 tagline 领域清单里）+ `cyber-egg-memo`（AI 额度记账，也不在 tagline 清单里）；tagline 亲自点名的 `gameshot-vault`（游戏截图）和 `table-diff`（表格对比）反而被挤出精选，埋进下方 22 项长列表。
- **为什么这是审美问题**：3 秒测试的核心是访客能否用一句人话回答「这是谁的站、他做什么厉害的东西」。这里第一视觉锚点（152px h1）回答的是一个无注释代号；第二锚点（黄标签）回答了一个不言自明的词（Portfolio）；真正讲领域价值的 tagline 被右栏同排「Offline, gate-checked, disk-saved」分走注意力——`gate-checked` 是作者自己的 CI 工程门禁流程，`Snapshot-driven · rebuilt offline` 是网站的构建方式，两者都是**生产过程的自我表扬**，而不是**用户能获得什么或作者会什么**（违背 `[N02]` 贴近真实世界、去技术黑话）。当首屏承诺的 5 个领域里有两个在橱窗里找不到对应代表、橱窗里又冒出 2 个首屏没提的领域时，信息 scent 在第一步就断了链。
- **修复建议（0 JS 约束内）**：
  - 取消通栏白盒 `.eyebrow` 或把它瘦身为无边框、无背景的副标一行（放在 h1 下方或品牌旁），直接写明映射关系：例如 `Deckard — independent local-first software by @xyykmkefke`（中文：`Deckard · @xyykmkefke 的本地优先工具集`），删掉 `PRIMARY` 和黄底 `PORTFOLIO` 标签；黄色强调色留给 `01` 序号块与主行动，不再浪费在重复标签上。
  - 改写 `tagline` 使其同时回答「对象 + 能力」并控制行长避免孤词：例如把领域收成两组并用不换行空格绑定词组（`&nbsp;` 绑定 `table&nbsp;diffs`，给 `.tagline` 加 `text-wrap: pretty` 或 `balance`），或收窄 `max-width` / 调整 `clamp` 中间值使桌面稳定为两行均衡行长。右栏 `.hero-copy` 右格建议改为「能力栈 / 交付形态」说明（如 `Offline-first PWAs, Tauri/Rust desktop & WebGPU experiments`），把 `gate-checked`、`Snapshot-driven` 这类构建自夸移回页脚或 About Colophon。
  - 对齐精选与承诺：若 tagline 继续点名 game screenshots 和 table diffs，应把 `gameshot-vault` 或 `table-diff` 纳入 `site.json` 的 `featured`（替换与主线较远的 `cs2-schedule` 或在 tagline 中纳入电竞/游戏工具）；若不替换，就收窄 tagline 的领域枚举，让「说的」和「先给你看的」一致。

### [P1] [实证确认] [N01, N04, G02] 统计三件套视觉修辞失真：`2022` 以 64px 巨数当政绩，且 `25` 与 `8` 统计分母口径不一致
- **位置与选择器**：`/` 与 `/zh/` 的 `dl.stats > div > dt + dd`
- **证据**：
  - `global.css:301-309`：`.stats dd` 统一使用 `font-family: var(--mono); font-weight: 700; font-size: clamp(2.45rem, 5.6vw, 4rem)`，在 1440px 桌面三者都是 **64px** 粗等宽大数字（见 `en-home-desktop-top.png`）。其中 `2022` 有 4 个字符，字形总宽度接近 `25` 的两倍（实测三格等宽各 325px，`2022` 墨迹横跨约半格以上），是统计条里**视觉体积最大、最抢视线**的元素。
  - 数据来源口径分裂（源码实证）：`index.astro:18` 先算 `projects = snapshot.repos.filter((r) => !site.exclude.includes(r.name))`（`site.json:17-21` 排除了 `xyykmkefke`、`.github`、`xyykmkefke.github.io` 三个仓库），第 22 行 `liveDemos = projects.filter((r) => r.has_pages).length`（`8`）用的是**排除后的子集**；而第 48 行 `<dd>{snapshot.user.public_repos}</dd>`（`25`）用的是 **GitHub 账号未排除任何仓库的公开仓库总数**，`since`（`2022`）来自第 23 行 `snapshot.user.created_at.slice(0, 4)`。于是同一组并列指标里，`25` 是全账号口径，`8` 是站内子集口径，而下文 `All projects` 的 lede（`index.astro:27` 的 `{active} active · {archived} archived`）又是基于排除后 22 项的口径——读者在首屏看到 `25`，往下滑却数不到 25 行，也没有任何脚注解释差额去向。
  - `site.json` / `snapshot.json` 具备或本该具备的作者能力信号（如精选项目、具体技术栈、已上线可用的 PWA 产品形态）没有被用来替代这个弱指标；现有 `8 LIVE DEMOS` 至少还能点进作品，而 `2022` 只说明「这个 GitHub 账号注册了多久」，并不区分这四年里是持续产出还是只有这几个仓库。
- **为什么这是审美问题**：数据可视化的第一条伦理是「视觉面积/字号编码的量必须与指标的重要性成正比」。把注册年份 `2022` 做成与成果数量 `25` 同字重、同字号且更宽的 4 位数纪念碑，是在用排印暴力给低信息量数据注水——格式塔相似性 `[G02]` 强迫观众把三者当成同一性质的「业绩 KPI」比较，一旦识破 `2022` 只是年份、`25` 又和下文列表数对不上，反而削弱了对 `25` 和 `8` 的信任（`[N01]` 状态/口径透明）。`25` 还是典型的「数量虚荣指标」：仓库多不等于作品好，尤其其中包含基础设施与实验仓库时。
- **修复建议（0 JS 约束内）**：
  - 首选：去掉 `stats` 巨数仪表盘形态，把关键计数压缩成 tagline 下方一行 15–16px 的事实性文字带，例如 `22 curated projects (19 active) · 8 installable PWAs live in browser`（具体 active 数由模板变量 `active.length` 自动计算，不手写），年份若要保留就并入 About 或页脚小字（`Building in the open since 2022`）。
  - 若保留三格视觉结构：把第三格 `since / 2022` 换成真正有说服力的**同质成果指标**（如自托管可静态统计的 `Featured case studies` 数、`0 JS pages / 51 static pages` 或精选集代表技术栈标签），并统一 `public_repos` 口径为 `projects.length`（或明确标注 `25 total on GitHub · 22 listed below`）。给 `dt` 补一句正常句式而非全大写压缩词（如 `GitHub since 2022` 用普通字号完整写出，避免 `ON GITHUB SINCE / 2022` 这种倒装标签），并将 `dd` 字号降至 `2–2.5rem`、字重 500–700，不再用 64px mono 制造虚假权重。

### [P1] [实证确认] [G02, H02, N08] Selected work 与 All projects 零增量复读：名称、摘要、链接 100% 重复，`#all` 吞掉移动端 61.4% 的页面高度
- **位置与选择器**：`/` 的 `#selected .cards` 与 `#all ol.repos > li.repo`（及 `/zh/` 对应区块）
- **证据**：
  - 源码实证（`index.astro:26, 65-75` 与 `index.astro:86-105`）：精选卡调用 `summary={summaryOf(r)}`，列表项又调用 `<p class="repo-sum">{summaryOf(r)}</p>`——**同一个函数、同一份字符串、一字不差**；精选卡 `detailUrl` / `repoUrl` / `demoUrl` 与列表行的 `.repo-name` / `.repo-repo` / `.repo-demo` 目标 URL 也完全相同。`ordered = [...active, ...archived]`（`index.astro:21`）并未排除 `featured`，因此 5 个精选项目在下方列表里按原序（活跃组前 5 位）**原样重播**。
  - `metrics.json` 高度实测：桌面 `en-home-desktop` 全页 `scrollHeight = 3904px`，其中 `#selected` 区块 `y=705, h=640`，`#all` 区块 `y=1344, h=2166`（占全页文档高度 **55.5%**），`#elsewhere` 在 `y=3511, h=188`。移动端 `en-home-mobile` 全页 `scrollHeight = 7181px`（844px 视口的 **8.51 倍**）：`#selected` 为 `y=892, h=1491`，`#all` 为 `y=2383, h=4408`（占全页 **61.4%**，相当于 5.22 个手机屏），首 5 个重复项就占了 `#all` 顶部约 950px 的滚动路程。中文移动端 `zh-home-mobile` 同样长达 **6780px**（8.03 屏）。
  - 卡片与列表行唯一的差异是「容器外壳」：卡片有白底、`1px` 边框、3px 藏青顶边和 22.72px 标题（`ProjectCard.astro:18-33`），列表行是 1px 分隔线加 17px 标题（`index.astro:87-106`）；**两者都没有图、都没有独特卖点、都没有项目内数据**。用户读完精选第 5 张卡后往下滑 64px，立刻看到刚才读过的 `01 bangumi-anime-library` 配同一句话又出现一次。
- **为什么这是审美问题**：用信息 scent（Pirolli & Card）理论看，冗余是否有价值，取决于第二次呈现是否带来**增量线索**（例如橱窗给视觉演示和故事，目录给紧凑检索维度）。这里的重复只有版式降格、没有信息增量，属于典型的「假分层」：格式塔相似性 `[G02]` 让观众把卡片和列表行识别为同类对象，但卡片数量、宽度（2+3）和位置又与列表序号（01–05 紧跟 01–05）对不齐，制造出「我刚才是不是看过了 / 页面是不是抽风重复渲染了」的顿挫感。同时它直接稀释了 `Selected work` 的筛选承诺——精选之所以是精选，在于它替用户挡住了未选内容；当页面把精选原封不动再塞回全量列表顶部，又把列表拉到 2166–4408px 长时，用户会领悟到「反正下面都有，上面的精选卡片也可以跳过不看」，橱窗与目录互相取消了对彼此的引导力。
- **修复建议（0 JS 约束内）**：
  - **保留完整目录、不要从列表删掉精选**（理由见第 4 节反方辩护），而是让两层承担不同信息职能：
    1. **橱窗层（精选卡）加独特信息**：每张精选卡增加一条与 `summary` 不重复的价值锚点（如「解决什么具体痛点 / 一个可量化结果 / 使用的核心技术」），或在构建期自托管一张项目界面缩略图（`<img src="/shots/<name>.webp" width="..." height="..." loading="lazy" alt="...">`，写死宽高保 0 CLS、离线自托管不违硬约束）；若暂时不加图，至少把卡片文案改为 2 行以内的「场景钩子」，而非与目录共用 `summaryOf`。
    2. **目录层收敛为高密度索引**：`All projects` 的 22 行保留全量，但把 `.repo-sum` 从完整句改成 4–8 个词的极短标签（新增 `shortSummaries` 映射字段），行内只保留一个主链接目标（推荐项目名进详情页，外链 `Demo`/`Source` 降为轻量文本小链接或仅保留一个），从而把单行桌面高度从约 95px 压到 48–56px，把 `#all` 从 2166px 压到约 1200px、移动端从 4408px 压到 2000px 以内。
  - 在 `.repo-head` 给属于精选的 5 项加一个不抢视线的轻量呼应标记（如 `★` 或 `Featured` 小字锚点 `href="#selected"`，纯静态 HTML 即可），让上下两个区块产生「索引互相定位」的关系，而不是平行复读。
  - 附带修正文案细节：`ui.json:19` 的 `lede_all` 写的是 `newest first`，而 `index.astro:21` 实际只是 `[...active, ...archived]`（依赖 `snapshot.repos` 的原始顺序做组内排序），若快照并非严格按 `pushed_at` 排序就会文不对题；建议模板内显式按 `pushed_at` 降序排序后再分组拼接，保证 scent 文案可兑现。

### [P1] [实证确认] [G01, G02, N01, N08] 行动链接视觉噪音过载与移动端顺序错乱：列表独占 52 个链接，桌面外链混进标题基线，移动端按钮插在标题与摘要之间，archived 外链权重不减
- **位置与选择器**：`/` 的 `#all .repo-head`、`.repo-actions`、`.repo-demo`、`.repo-repo`、`.repo.is-archived`，及全局 `<a>` 体系
- **证据**：
  - **链接数量实证计数**（基于 `index.astro` 与 `SiteHeader.astro` 模板枚举，非估算）：`All projects` 一个 `<ol>` 里，22 个 `.repo-name`（详情页）+ 22 个 `.repo-repo`（GitHub）+ `liveDemos = 8` 个 `.repo-demo`（在线演示，`index.astro:95-99` 仅在 `r.has_pages` 时渲染，而 `liveDemos` 正是 `projects.filter(r => r.has_pages).length`）= **精确 52 个 `<a>`**。加上精选 5 卡每卡 2–3 个链接（10–15 个）、`Elsewhere` 1 个、页头 7 个（品牌 + 语言切换 + 5 个导航），**全页共有 70–75 个 `<a>` 链接（`<main>` 内 63–68 个）**，其中指向站外（GitHub 与 Live demo）的链接多达约 35–40 个。首屏 hero 本身却一个链接/行动按钮都没有。
  - **实际样式核实（纠正任务提示中的预设）**：任务提示问列表里的 `Demo →` 是否为「黄底/黑字」。读 `global.css:552-558` 可确认 **`.repo-demo` 不是黄底黑字**：它没有背景色（透明，跟随纸白底或 hover 时的 `--tint`），文字继承藏青 `--ink`，下划线是 `2px` 的 `--decor: #a56d00`（赭石/深琥珀色，不是 `--accent: #f1b014` 亮黄）。真正的黄底只出现在 `.idx`、`.eyebrow` 黄标签、`.card-num` 悬停态以及暗色模式下的 `a.demo`（`global.css:472-476`）。`.repo-repo` 确实是键帽样式（`global.css:996-1008`：白底 `--card`、`1px solid var(--line)` 边框、`border-bottom: 2px solid var(--line)`、`12px` mono、`--muted` 字色；移动端字号统一为 `0.75rem` 见第 1038 行）。
  - **桌面混排**：`.repo-actions { display: contents }`（`global.css:519-521`）+ `.repo-head { display: flex; flex-wrap: wrap; align-items: baseline; gap: 0.2rem 0.9rem }`（`512-517`），把「项目名（17px 无下划线粗体）— 语言（12px 灰字）— archived 标签 — `Demo →`（带 2px 赭石下划线的 500 字重链接）— `repo ↗`（白底键帽盒）」全部平铺在同一条 flex 基线流里。`Demo →` 因为带有醒目的 2px 有色下划线且紧挨标题，横向扫读时的视觉跳点比无下划线的项目名还抢眼。
  - **移动端顺序插入**：`global.css:1117-1123` 把 `.repo-actions` 设为 `display: flex; flex-basis: 100%` 并把内部链接撑到 `min-height: 44px`（`1087-1088`），而 `.repo-sum` 在 DOM 中位于整个 `.repo-head` 之后（`index.astro:105`）。结果是移动端每个列表项的垂直阅读顺序变成：**项目名/语言 → 一整行 44px 高的 `演示 →` `仓库 ↗` 按钮 → 项目摘要**。每个项目行因此膨胀到约 190–200px 高（22 行共 4408px，平均约 200px/行含区块头尾）。
  - **archived 权重**：`.repo.is-archived .repo-name` 只把名称颜色从 `#102948` 改为 `--muted: #46566e`（`global.css:567-569`，两者在纸白 `#eef3fa` 上都是深暗色，明度差温和），外加一个 12px、`1px solid var(--line)` 细灰边框的小字标签 `.tag-archived`（`543-550, 1045-1048`）；但 `.repo-sum` 摘要颜色和 `.repo-demo` / `.repo-repo` 两个外部行动链接的对比度、下划线、键帽框**完全与活跃项目一致**（`index.astro:93-103` 没有针对 archived 做任何降级）。
- **为什么这是审美问题**：菲茨定律和格式塔接近性共同决定点击意图——当一行的目标是「了解并试用这个项目」时，用户需要清晰的主路径；而现在每一行同时给出 3 个平级去向（内部详情页、外部 Demo、外部 GitHub），其中两个外部链接还穿着比普通文字更显眼的「彩色下划线」和「按键边框」外衣，在 22 行里叠加出 **52 个视觉跳点**。把按钮排在标题和摘要中间，等于让读者先操作、后理解：破坏了「名称 → 它是什么 → 我要不要点」的最小认知闭环（`[G01]`）。对 archived 项目给予同等的 `Demo →` 强下划线可供性，则是在邀请访客去打开一个作者已标记停止维护的演示——一旦对方遇到失效 Pages 或过时界面，受损的是整个作品集的可信度（`[N01]`）。
- **修复建议（0 JS 约束内）**：
  - 调整 DOM 顺序（不改变模板结构体系，只挪子元素位置）：在 `index.astro` 的 `<li class="repo">` 中把 `<p class="repo-sum">` 移到 `<div class="repo-head">` 之后、`.repo-actions` **移出** `.repo-head` 放到 `.repo-sum` 之后（桌面端可用 grid 列定位让 actions 回到右侧或标题行，移动端自然落在摘要下方）。这样标题与摘要恢复紧邻，44px 触控热区依然保留。
  - 收敛列表行动层级：列表行主行动只突出一个（推荐让项目名进详情页承担探索，保留 `Demo →` 作为唯一带强调色的外链给有演示的 8 个项目），把 22 个 `.repo-repo` 键帽框降级为无框小号次要链接（去掉 `background` 和 `border`，仅保留 `repo ↗` 文字在 hover 时加下划线），或只保留 `repo ↗` 而藏掉重复键帽外观。卡片与列表的链接分工建议为：卡片保留「实心主按钮 + 细文本次按钮」，列表只保留「粗体项目名（无下划线）+ 1 个轻量外链」。
  - archived 降级：给 `.repo.is-archived` 整体加低强度处理（如 `.repo-sum { color: var(--muted) }` 已有，额外把 `.repo-demo` 在 archived 行内的 2px 赭石下划线降为普通 1px 灰下划线、字色改 `--muted`，或把 archived 行尾的 `Demo →` 改为文字 `Demo (archived)` 提示）；更清晰的结构做法是在 `02 All projects` 的 `<ol>` 末尾给 archived 段加一个不占编号的小分隔标题（如纯 HTML 的 `<li class="repo-group-label" aria-hidden="true">Archived (read-only)</li>` 或拆成第二个带 `h3` 的列表），让「22 项」中的 archived 在视觉上先被分堆、再被降权。

### [P1] [实证确认] [G01, N04, N08] 详情页骨架顺序比首页清晰，但「零视觉证据 + 重型章节框装微量内容」使其说服力反而单薄
- **位置与选择器**：`/p/<name>/`（如 `/p/bangumi-anime-library/`）的 `.crumb`、`.detail-head`、`.facts`、`.section`（Topics / Evidence）、`.claims`、`.pn`
- **证据**：
  - **先给公道话（比首页清晰的部分）**：从 `en-detail-desktop-top.png`、`en-detail-mobile-top.png` 与 settled 全页像素图看，详情页首屏顺序为：面包屑 `← All projects` → 86.4px（桌面，`metrics.json` `h1 fs='86.4px'`, `y=134, h=79`）项目名 `bangumi-anime-library` → 18.4px 一句话简介 → 实心藏青 `Live demo →`（约 32px 高，移动端 44px）+ 细下划线 `Source →` → 三格 `.facts`（Status / Language / Last push，`metrics.json` 桌面 `y=357, h=84`）。这条「是什么 → 能点哪 → 基本状态」的单线链条没有首页的 52 链接干扰，按钮主次也比首页列表清楚得多。
  - **但内容核极薄且零图像**：通读 `src/pages/p/[name].astro:45-110`、`ProjectCard.astro:18-33`、`index.astro:35-116`，**整个首页卡片、详情页主体没有任何 `<img>` 元素**（全站正文唯一的图形是 CSS 画的黄色小方块和 `■` 字符）。详情页紧接着 `.facts` 的两个区块：① `01 Topics` 用与首页完全同规格的 `.section`（`padding-top: 64px` + `2px` 藏青顶线 + 32px 黄色 `.idx` 块 + `clamp(1.45rem, 2.9vw, 2rem)` 即 32px 的 `h2`，`global.css:313-340`）包住了 **5 个不可点击的 `<span class="pill">`**（`[name].astro:83-87`），`metrics.json` 实测该区块高 **176px**；② `02 Evidence` 用同样隆重的章节框包住 **仅 2 条**列表项（`en-detail-desktop-settled-full.png` 中可见只有两条：`Built-in Bangumi seasonal anime data, 1990–2026 — no account, no backend` 和 `Service Worker cache-first — near-instant on repeat visits`），区块高 **289px**（`y=618, h=289`，底边 907，正好把 lede `Each line is a claim...` 挤到 900px 视口最底缘被截半，见 `en-detail-desktop-top.png`）。
  - 这两条 Evidence 本身也偏「实现机制自夸」而非「产品价值演示」：一句话简介已经说了 browse / search / keep a watchlist，往下滚动本想看「界面长什么样、怎么用、做得多好」，得到的却是缓存策略（`Service Worker cache-first`）和无后端声明。移动端 `.facts` 变成两列 + 第三格跨满整行（`global.css:1139-1147`），把第 3 格 `Last push` 孤零零放在横线上，其下紧接着又是 64px 间距的大章节头，头轻脚重。
  - 导航回环 scent 错位：`.crumb` 写死 `<a href="/#all">{t.breadcrumb_all}</a>`（`[name].astro:46-48`），文案是 `← All projects`——即使用户是从 `01 Selected work` 精选卡或 `/browse/` 点进来的，也被送回了首页下半部的 `All projects`（而且 `html { scroll-padding-top: 5rem }` 会落在 `#all` 锚点，精选上下文完全丢失，`[N03]`）。底部 `.pn` 只给两个裸 slug（`← cyber-egg-memo` 与 `level-forge →`，`[name].astro:106-109`），无「上/下一个项目」语境说明，若相邻项是 archived 也不提示。
- **为什么这是审美问题**：详情页的问题不是「乱」，而是「**层级通货膨胀与证据贫困**」——用章回体杂志的宏大开篇符号（黄编号、粗墨线、64px 留白）去装几枚标签和两句话，造成版面密度极低而视觉噪声很高的反差。对于工具型作品集，一张真实运行截图传达的可信信息 scent 胜过十条架构形容词；没有图、只有 2 条工程声明的 `Evidence` 章节标题反而拔高了用户的验证期待（期待测试报告或效果对比），点进去却只有两行自述，构成预期的反向落差。
- **修复建议（0 JS 约束内）**：
  - **内容先行、装饰让位**：把 `Topics` 从独立编号章节降级为紧跟 `.facts` 或简介下方的普通轻量标签行（去掉 `.section` 的 64px 顶距和黄色 `01` 块，直接一行小标题 `Topics` 或小字前缀），让 `Evidence` 提前进入首屏/半屏内；给没有 `claims` 或 `topics` 为空的仓库自动隐藏对应编号并重排剩余章节序号（模板里已经做了三元判断 `[name].astro:93`，保留此机制）。
  - 给有 Live demo 的项目在 `.detail-head` 下方加入一张自托管静态界面截图（构建期截图存 `public/shots/`、`<img>` 写死 `width/height`、默认纸白底卡框），0 JS 即可让详情页的说服力产生质变；若坚持不加图，则把 Evidence 文案从「Service Worker cache-first」类机制句换成 README 里描述**用户可感知结果**的原句（仍满足逐字复核约束，只需调整 `evidence.json` 的选取条目），并在 lede 中说明「共复核 N 条特性声明」。
  - 面包屑改为双出口或泛化文案：纯静态站无法读 `document.referrer`（不引 JS），最稳妥做法是把 `<nav class="crumb">` 改为并排两个轻量链接 `← Selected`（`/#selected`）与 `All projects`（`/#all`）或在非首页层级补 `Browse`，让从精选来的用户有一条 scent 连贯的回家路，而不必退回 `#all` 重看一遍刚读过的列表。

### [P1] [实证确认] [G02, N04, N06, H02] `/browse/` 三重索引无摘要重复、排序逻辑不一，且 24 枚带计数的 `.pill` 是伪装成筛选按钮的死标签
- **位置与选择器**：`/browse/`、`/zh/browse/` 的 `.browse-grid .browse-block`（By state / By language）与 `.topics > .pill`（By topic）
- **证据（基于 DOM/CSS 源码与组件逻辑实证；browse 截图像素未获运行时回传，见第 1 节声明）**：
  - `BrowseBody.astro:48-53` 与 `69-74` 两处 `.browse-list` 只渲染 `<a href="...">{r.name}</a>` 和语言/归档标签，**完全没有调用 `summaryOf` 或任何描述文案**。同一份 22 个项目先按状态（Active / Archived 两组）列一遍名字，再按编程语言分组把同样的名字**至少原样列第二遍**（22 项 × 2 = **44 个链接实例**铺在满屏白底卡片里），再加上按出现频次排序取前 24 个 topic 的 `<span class="pill">{topic} · {list.length}</span>`（`BrowseBody.astro:27-29, 86-88`）。
  - **假可供性**：`.pill`（`global.css:436-444`）有 `font-family: var(--mono)`、`border: 1px solid var(--line)`、`border-radius: 4px`、`padding: 0.18em 0.55em`，还带了数量角标（如 `pwa · 10`）——从外观上它就是一个典型的「标签筛选 chip」，与详情页 `.pill` 外观一致。但它在 DOM 里是 `<span>`，**不是 `<a>`，点击没有任何反应**，也无法用键盘 Tab 聚焦。而旁边 `.browse-block` 里长相相近的边框列表却是可点的，同一页内「像按钮的是文字、像文字列表的才是按钮」，违反可供性一致性。
  - **排序与文案顺序自相矛盾**：`langs` 用 `a.localeCompare(b)` 按**字母顺序**排序（`BrowseBody.astro:20`），意味着 `CSS`、`HTML`（若存在）或 `TypeScript` 会按字典序挤在主力语言 `JavaScript` 前面，而不是按项目数量降序；但紧接着 `topTopics` 却按数量降序排（`b[1].length - a[1].length`，第 28 行）——同一页相邻两节一套按字母、一套按频次。此外 `ui.json:39` 英文引导语写的是 `Every project, grouped by language, state and topic.`（语言 → 状态 → 主题），而 `BrowseBody.astro:40-83` 实际渲染顺序是 `01 By state` → `02 By language` → `03 By topic`（状态 → 语言 → 主题）。
  - 桌面 `.browse-grid` 为固定两列（`global.css:906-911`），`01 By state` 只有 2 个块（Active 含全部活跃项目、Archived 只有约 2–3 项），左卡极高、右卡极矮，右下方留出一整块空白；而 Archived 项目在 `01` 里刚被单独隔离出来，到了 `02 By language` 里又被打散混回各语言列表（只带一个小 `tag-archived`，`BrowseBody.astro:72`），用户在三个维度间反复遇到同一批名字。
- **为什么这是审美问题**：分类页（Browse）的存在理由是「当用户在首页 22 项里找不到时，给他一个**新维度**的捷径」。但当前 `/browse/` 给出的新维度主要是按语言分组——而每个列表项连一句简介都不给，只剩 `bangumi-anime-library` 这种带连字符的机器命名 slug，对不熟悉作者仓库的人而言信息 scent 几乎为零（slug 本身不包含「离线 PWA」「追番记录」等语义，甚至 `cyber-egg-memo` 字面是「赛博蛋备忘录」，没人猜得到它是 AI 额度账本）。24 枚带数字的边框胶囊则触发了人机交互中最破坏信任的行为之一：**暗示可交互却不响应**（用户会怀疑是不是没加载出来，但本站 0 JS 永远不会响应）。这恰好说明：0 JS 不等于不能做筛选导航，而是需要用正确的原生 HTML 元素来做。
- **修复建议（0 JS 约束内）**：
  - **修正假可供性（二选一，均 0 JS）**：若希望 topic 可点，把它改成真实的 `<a class="pill" href="...">`——最轻量的离线路由是链接到 GitHub 对应 topic 搜索页（如 `https://github.com/xyykmkefke?tab=repositories&q=...`），或在 `BrowseBody` 底部生成按 topic 分组的锚点小节、让胶囊 `href="#topic-pwa"` 纯锚点跳转（**不要用 `:target` 隐藏/显示面板**：`:target` 无键盘焦点同步、不支持 Escape 退出且刷新后状态混乱，可访问性风险高）；若不希望跳转，就去掉 `.pill` 的边框、圆角和胶囊内边距，改为纯文本逗号分隔的标签列表（如 `pwa (10) · anime (6)`），让它看起来像「统计注记」而非按钮。详情页 `[name].astro` 的 `.pill` 同理处理。
  - **消除无摘要双重复**：`01` 保留「按状态」两个卡（或精简为带一句话简介的 Active 列表），`02 By language` 不要再用大卡片把 22 个名字重抄一遍，改为一张紧凑的「语言 → 代表项目」二维映射表（每个语言一行：`JavaScript · 8` 后跟轻量锚点链接，点击直达 `01` 列表中的对应项目 ID `#repo-<name>`，给每个项目 `<li>` 加稳定 `id` 即可 0 JS 跨区定位且只写一次项目链接）；或者反过来，保留 `01` 按语言（带摘要）作为主索引，把 `By state` 收敛成顶部两行文字链（`Active (n)` / `Archived (n)` 锚点跳转）。总之让同一项目在 Browse 页上**只出现一次完整条目**，其余维度只做「指针跳转」。
  - **统一排序与引导文案**：`langs` 排序改为 `b[1].length - a[1].length || a[0].localeCompare(b[0])`（先按项目数降序，同数按字母），与 topic 的频次排序逻辑统一；把 `ui.json:39` 和 `ui.json:105` 的 `browse_lede` 改成与实际区块顺序一致（英文改 `grouped by state, language and topic.`，中文同样对齐「状态、语言与主题」）。

### [P1] [实证确认] [N02, N07, G04] `/about/` 是网站构建说明书而非作者介绍，且 `dt` 比 `dd` 更小更弱的字级倒挂、页尾零联系出口
- **位置与选择器**：`/about/` 的 `.hero`、`.lede`、`AboutBody` 的 `section`、`.principles dt`、`.principles dd`
- **证据**：
  - **亲眼查看 `en-about-desktop-settled-full.png` 与 `en-about-mobile-settled-full.png` 像素图**：整页由三个带黄编号大标题的章节组成——`01 Principles`（3 条：Local by default / Small tools / Gate-checked）、`02 About this site`（2 段，讲的是本站如何把 GitHub API 存进 `src/data/snapshot.json`、用 Astro 离线重建、每条声明与 README 逐字比对、无运行时 JS / 无外部字体）、`03 Colophon`（4 行：Runtime `Astro 7.5.3 · static · 0 JS`、Data、Fonts `Self-hosted Space Grotesk & IBM Plex Mono (OFL 1.1)`、Themes）。
  - **关键文本缺失**：`ui.json:47-63` 与 `AboutBody.astro:8-38` 全文没有出现 `Deckard`，也没有出现 `xyykmkefke`，更没有一句话说明「我是谁（开发者/设计师/同好）、擅长什么技术栈（例如 PWA、Rust/Tauri、WebGPU、数据工具）、目前在做什么或是否开放合作」。两段第一人称文字只写了 `Everything here began as a note to myself and became a tool I still open.`（`ui.json:51`）——一个陌生的第一人称「我」，却没有姓名/代号落点。eyebrow 左侧写着 `Deckard · colophon`，右侧黄色标签写 `ABOUT`，h1 写 152px 的 `About`（`about.astro:15-16`），连页面自己都搞不清到底是「关于人」还是「版权与构建说明」。
  - **排版字级倒挂**：亲眼查看桌面与移动像素图可见，`dl.principles` 每一行都是上方一行很小的等宽字 `dt`、下方一行明显更大的无衬线灰字 `dd`，整行通栏 `976px` 宽后紧跟一条 1px 细灰线，活像 Markdown 文档里插了 `<hr>` 的列表。CSS 实证：`.principles dt` 为 `font-size: 0.9rem`（**14.4px**）mono `font-weight: 500`（`global.css:893-898`），而 `.principles dd` 为 `font-size: 0.94rem`（**15.04px**）sans 且 `max-width: 62ch`（`899-904`）——**被解释的术语（dt）在字号上比它的解释（dd）还小**。顶部承接 h1 的 `.lede`（`AboutBody.astro:8`）则用了 `.lede` 全局样式（`global.css:342-347`：`font-family: var(--mono); font-size: 0.84rem` 即 **13.44px**、`margin-top: -0.35rem` 负边距、`--muted` 色），在 152px 巨标 `About` 正下方像一行被挤扁的终端日志（负边距本是为紧贴 `.section h2` 下方设计的，放在 `.hero` 外就成了尴尬的间距补丁）。
  - **页面终点无出口**：`03 Colophon` 最后一行 `Themes` 下方直接接 88px 空白和页脚虚线，没有任何指向 GitHub、邮箱、项目或首页精选的链接（`AboutBody.astro` 与 `about.astro` 正文区 `<a>` 数量为 **0**，全页只有页头导航里有链接）。
- **为什么这是审美问题**：`[N02]` 与信任心理学——作品集里「About」的本质是**人的信用背书**。当招聘方对某个工具产生兴趣、点进顶部导航 `About` 想了解作者背景时，看到 3 个原则、2 段 Astro 构建说明和 4 行字体许可证，他的结论不是「这个作者工程严谨」，而是「这个作者在回避谈自己」或「这个页面还没写完」。同时 `dt < dd` 的字号倒挂破坏了排印最基本的「标签服务正文」契约（`G04`）：每一组里读者先注意到的是下面那句长灰字，上面的标题词反而像脚注注释，组块层级倒置。0 正文链接则制造了一个纯死胡同。
- **修复建议（0 JS 约束内）**：
  - 把 `About` 的内容重心从「站怎么建的」改成「人是谁、能做什么、怎么联系」：在 `AboutBody.astro` 顶部增加 `01 About the author`（或直接把 `about_lede` 升级为正常无衬线正文 `1.25rem` 的 2–3 句自我介绍，明确写出 `Deckard` 与 `@xyykmkefke` 的关系、核心栈与代表方向）；保留现有 `Principles`（体现工程审美）但压缩为 3 列卡片或短横排；把 `About this site` 两段和 `Colophon` 合并收进最后的 `Colophon` 一节（网站构建细节放在版本说明里是恰当的，放在 About 主体就是喧宾夺主）。
  - 修复字级倒挂与桌面结构：`@media (min-width: 861px)` 下把 `.principles div` 改成两列定义网格 `display: grid; grid-template-columns: minmax(10rem, 16rem) minmax(0, 1fr); column-gap: 2rem; align-items: baseline;`（术语左栏、释义右栏，经典编辑排版），`.principles dt` 用 `font-family: var(--sans); font-size: 1rem; font-weight: 700; color: var(--ink)`（或保留 mono 但提到 `0.95rem` 以上），`.principles dd` 保持 `15px–16px` 正文；去掉单列通栏细线堆叠的 Markdown 感。
  - 页面末尾加一个轻量行动行（无需新组件，复用 `.detail-links` 并在主链接上加 `class="demo"`）：`View selected work →`（`/#selected`）+ `GitHub ↗` + 联系邮箱（若有公开邮箱），把 About 导回作品或对话。

---

### [P2] [实证确认] [N04, G04] 非首页 eyebrow 黄标签与 h1 逐字复读，装饰性巨标挤压索引页首屏
- **位置与选择器**：`/browse/` 与 `/about/` 的 `.hero .eyebrow` 和 `.hero h1`；`/404.html` 的 `.eyebrow`
- **证据**：
  - 源码实证：`browse.astro:15-16` 为 `<p class="eyebrow"><span>Deckard · index</span><span>{t.browse_title}</span></p><h1>{t.browse_title}</h1>`——右侧黄色标签变量 `{t.browse_title}` 与正下方 152px 的 `h1` **是同一个字符串**（英文都是 `Browse`，中文都是 `分类`）。`about.astro:15-16` 同理：黄标签 `About` 与 h1 `About` 逐字重复（亲眼见 `en-about-desktop-settled-full.png`：上方黄底小字 `ABOUT`，下方 100px 处巨大黑字 `About`）。
  - 这些功能性子页原样套用了首页的 `.hero`（`padding: 48px 0 32px`）和 `h1` 全局 `clamp(4.2rem, 15vw, 9.5rem)`（桌面 **152px**），使得 `/browse/` 这个工具型索引页在讲第一个分组规则之前，先让访客看完一条白框 + 一个黄色 `BROWSE` 标签 + 152px 的 `Browse`。
  - 404 的 `.eyebrow`（`404.astro:15`）左侧放 `404`、右侧放黄标签 `DECKARD · PORTFOLIO`：错误码 `404` 反而被压在 12px 小字里，而最亮的品牌黄块给了毫无信息量的「Deckard · Portfolio」（见 `en-404-desktop-settled-full.png` 和 `en-404-mobile-settled-full.png`）。
- **为什么这是审美问题**：同一字符串在 100px 内以小黄标签和大黑标各出现一次，是模板复用未经语义审校的典型痕迹（`[N04]`），暴露了「所有页面共用一个装饰 hero 模子」的机械感。黄色作为全站最稀缺的强调色，反复被用来标注章节名本身而非行动或状态，稀释了它在序号块和悬停反馈上的引导价值。
- **修复建议（0 JS 约束内）**：子页 `.hero` 增加修饰类（如 `<section class="hero hero-sub">`），将 `.hero-sub` 的 `h1` 限定为 `clamp(2.6rem, 6vw, 4.5rem)`（42–72px），padding 收为 `24px 0 16px`；`eyebrow` 右侧黄标签改为承载**补充信息**而非复读 h1（Browse 可放 `22 projects` 计数，About 可只保留左侧一行小字 `Deckard · colophon` 并删掉黄标签，404 左侧黄标签直接放 `404`、右侧放 `Page not found` 或去掉右侧黄块让主按钮拥有唯一的黄色强调）。

### [P2] [实证确认] [N04, G03, G06] 404 恢复行动无主次按钮、中文提示同义反复且桌面页脚悬空一截
- **位置与选择器**：`/404.html` 的 `.notfound`、`.detail-links`、`.notfound .tagline[lang="zh-CN"]`、`.footer`
- **证据**（亲眼核对 `en-404-desktop-settled-full.png`、`en-404-mobile-settled-full.png` 并结合 CSS 计算）：
  - **无主次按钮**：`404.astro:18-22` 和 `24-27` 给链接容器加了 `.detail-links`（在详情页里它里面有一个 `a.demo` 实心按钮），但 404 里的 `<a href="/">`、`<a href="/#all">`、`<a href="...">GitHub ↗</a>` **全都没有 `class="demo"`**，于是全是长相一样的细灰蓝下划线文字链接。截图里它们比上方黄标签 `DECKARD · PORTFOLIO` 还不起眼。
  - **中文同义反复**：`404.astro:23` 拼接 `{tz.notfound_h}——{tz.notfound_p}`，代入 `ui.json:130-131` 得到「**页面不存在——这个页面不在这里。项目都在首页。**」——「页面不存在」和「这个页面不在这里」是完全同义的两句话，中间却用了表示递进解释的双破折号。
  - **CJK 二字链接光学右缩**：移动端 `global.css:1104-1106` 给 `.detail-links a` 设了 `min-width: 44px; justify-content: center`。在 `en-404-mobile-settled-full.png` 中，中文「首页」文字只有约 30px 宽，被居中塞进 44px 盒子里后左右各内缩约 7px，导致它的左边缘明显比上方正文「页面不存在…」的左边缘向右缩进了一截（英文 `Home` 约 36px 宽，内缩较小，因此中英两块看起来左边线不在一条轴上）。
  - **桌面页脚悬空**：`en-404-desktop-settled-full.png`（高度 900px）中，页脚两行小字 `Built with Astro · MIT` 结束在页面约 79% 高度处，**页脚下方还留着约 180px 的纯背景色空白**（`metrics.json` 记录 `en-404-desktop` `scrollHeight=900` 是视口高度兜底值，而正文实际高度不足一屏）。原因是 `body` / `.wrap` 没有 `min-height` flex 吸底布局，内容不足一屏时页脚悬在半空，底部没有封口线，看起来像页面底部被裁掉了一块。
- **为什么这是审美问题**：404 页唯一的设计任务就是「安抚 + 立刻送回正轨」，它的视觉焦点应该在恢复按钮上，而不是品牌标签和两条样式一样的文本链。排版上，左对齐文本块中的任何一处莫名缩进都会破坏垂直对齐轴（`G06`）；而页面底部悬空一条灰色虚线、线下面又是大块空白，违背了闭合原则（格式塔 closure）——读者无法判断页面到此结束还是下方加载失败。
- **修复建议（0 JS 约束内）**：① 给 404 的 `Home` / `首页` 链接加 `class="demo"`（`404.astro:19, 25`），让它复用现成的实心藏青主按钮（暗色自动变黄底，已有样式），其余保留文本链，形成唯一明确的恢复动作；右侧黄标签按上一条建议去装饰化。② 中文文案改为单独不重复句式，例如直接显示 `{tz.notfound_p}` 或改写 `ui.json:131` 的 `notfound_p` 为 `你访问的地址可能已变更。项目都在首页。`，这样拼接 `页面不存在——你访问的地址可能已变更。` 才构成解释关系。③ 在移动端对短文本链接取消居中内缩：`@media (max-width: 640px) { .detail-links { justify-content: flex-start; } .detail-links a { justify-content: flex-start; padding-inline: 0; min-width: 0; } }`（注意 `.detail-links a` 若内部是单文本节点，`justify-content` 对纯文本无内缩作用，真正造成内缩的是行内元素宽度——可给 404 的中文链接统一 `padding-left: 0` 并实测确认；保留 `min-height: 44px` 不伤触控）。④ 吸底布局纯 CSS 三行解决：`body { min-height: 100vh; min-height: 100dvh; display: flex; flex-direction: column; } .wrap { flex: 1; display: flex; flex-direction: column; width: 100%; } .wrap main { flex: 1; }`，让页脚稳稳落在 900px 桌面视口底部（风险：需回归检查 `.wrap` 宽度与现有 `max-width` 居中表现，加 `width: 100%` 即可保持原宽）。

### [P2] [实证确认] [G03, N07, N08] 收尾仓促：`03 Elsewhere` 花 188px 重复一个 GitHub 链接，页脚以构建日志虚线收场
- **位置与选择器**：`/` 的 `#elsewhere`、`.elsewhere a`、`SiteFooter` 的 `.footer`（所有页面共用）
- **证据**：
  - `index.astro:113-116` 的 `<section id="elsewhere" class="section elsewhere">` 只有 `<h2><span class="idx">03</span> Elsewhere</h2>` 和**唯一一行** `<p><a href={site.github}>github.com/xyykmkefke ↗</a></p>`。`metrics.json` 实测该区块 `y=3511, h=188`（桌面高 188px，移动端 `h=165`）。
  - 这一个链接指向的 `https://github.com/xyykmkefke` 已经在页头导航出现 1 次（`GitHub ↗`，`SiteHeader.astro:23`），在 22 个列表项里以 `repo ↗` 各出现 1 次，在精选卡里以 `Source →` 出现多次。也就是说一个网站最需要铺垫的「别处/联系/外部世界」章节，把全站重复次数最多的同一个域名又包了一层白底键帽框（`.elsewhere a`，`global.css:578-589`）放在了大章节号 `03` 下面。中文对应文案是 `03 别处`（`ui.json:84`），中文访客看到孤零零的「别处」两个字很难立刻理解语义。
  - 页脚 `SiteFooter.astro:13-16` 只有两行 `12.48px`（`0.78rem`）mono 灰字：`Snapshot collected 2026-12-25 · rebuilt offline from src/data/snapshot.json.` 和 `Built with Astro · MIT`，顶部分隔线是 `2px dashed var(--line)`（`#c3d3e6` 浅蓝灰虚线，`global.css:596-603`）。没有 `©` / 作者署名、没有联系方式、没有回到顶部链接，也不链接到语言切换或 Sitemap。
- **为什么这是审美问题**：长篇滚动页面的收尾和首屏同样重要——最后一屏决定了用户带着「这很完整」还是「仓促烂尾」离开。`03` 编号的视觉重量暗示这里有第三章的丰富内容（前面 `01` 是 5 张卡、`02` 是 22 项列表），结果章内只有一枚孤零零的重复链接，形成虎头蛇尾的落差；紧接着页脚用一条几乎看不清的浅虚线和内部文件路径 `src/data/snapshot.json` 收尾，把作品集最后一句话留给了数据快照管线，而不是留给「作者是谁、如何与我合作」。
- **修复建议（0 JS 约束内）**：取消独立的 `03 Elsewhere` 空壳章节，把「找作者 / 联系 / 外部入口」合并成页脚上方一条有分量的横向收尾带（`border-top: 2px solid var(--ink)`，左侧一句行动号召如 `More experiments and source code on GitHub`，右侧并排 2–3 个真实不同目标的链接：GitHub 主页、邮箱/联系（若有）、About 页；若确实只有 GitHub 一个外部链接，就不配叫「Elsewhere / 别处」，直接写 `Open source on GitHub` 并入页脚顶行，不再单列章节号 `03`）。页脚改为实线 `1px solid var(--line)`（上方收尾带已有 2px 实线定锚），第一行放身份署名（如 `Deckard · xyykmkefke` + 语言切换链接），把 `Snapshot collected … src/data/snapshot.json` 与 `Built with Astro · MIT` 合并缩成一行次要小字注脚（或只留在 About Colophon），并可加一个纯锚点 `Back to top ↑`（`href="#main"`，`html` 加 `id="top"` 或直接指 `/#` 顶部元素）。

### [P2] [实证确认] [G02, N04] 键帽阴影与标签/按钮材质语言不一致，进一步模糊可点与不可点的边界
- **位置与选择器**：`.repo-repo`、`.elsewhere a`、`.pill`、`.tag-archived`
- **证据**：
  - `global.css:996-1008` 的 `.repo-repo` 键帽样式为 `border: 1px solid var(--line); border-bottom: 2px solid var(--line)`——它的「厚度底边」用的是和四周边框几乎一样的浅灰蓝 `#c3d3e6`；而同为键帽意图的 `.elsewhere a`（`global.css:584-587`）却是 `border: 1px solid var(--line); border-bottom: 2px solid var(--ink)`（深墨藏青底边，悬停变黄底）。前者没有立体感像普通输入框残片，后者像按键，两种「键帽」材质不统一。
  - 非交互标签 `.pill`（`global.css:436-444`）用 `border: 1px solid var(--line); border-radius: 4px`，可点击链接 `.repo-repo`（`1002-1006`）用 `border: 1px solid var(--line); border-radius: 4px`，连 `font-family`（均 `--mono`）都几乎一样；不可点的状态签 `.tag-archived`（`543-550`）也是 `1px solid var(--line)` 小方框。结果是页面上同时存在三种长得差不多、点击行为却完全不同的「小方框」。
- **为什么这是审美问题**：格式塔相似性（`[G02]`）要求「相同视觉语法 = 相同交互行为」。当标签（`.pill`）、状态徽章（`.tag-archived`）和按钮（`.repo-repo`）共享同一套描边圆角胶囊语言时，用户只能靠试错去分辨哪个能点；而键帽底边一深一浅的差别则削弱了工艺细节的精密感（尤其 `global.css` 注释第 4 行明确把 `<kbd>-style keycap links` 列为核心设计母题 Layer-1 motif，母题本身却不统一）。
- **修复建议（0 JS 约束内）**：明确区分三种材质角色，只动 CSS 不动 DOM：① 链接型按钮（`.repo-repo`、`.elsewhere a`）统一键帽语言：`border: 1px solid var(--ink)`（或边框保持 `--line` 但底边统一 `2px solid var(--ink)`）并保留 hover 填 `--accent` 黄底；② 非交互元数据标签（`.pill`、`.tag-archived`）去掉实心白底盒和硬边框，改为浅底色签（`background: var(--tint)`、无边框或仅左侧 2px 色条）或纯文本加细点分隔，使「有框/有厚度 = 可点，无框/浅底色 = 只读信息」成为全站唯一规则（若采纳 P1 第 7 条把 Browse 的可交互 topic 变成 `<a class="pill">`，则给 `a.pill` 单独的链接态下划线/hover 样式，与 `span.pill` 彻底分开）。

---

## 4. 反方辩护：哪些批评是「矫情」或不应改的

1. **双语 404 同页、三色品牌板与自托管双字体不应推翻，也不该为此加 JS 语言嗅探。**
   GitHub Pages 的自定义 404 只认站点根目录的 `404.html`，无论用户访问 `/p/xxx/` 还是 `/zh/...` 下的死链都返回同一个文件——因此 `404.astro` 同时放英文与中文两组内容（并用虚线分隔，`global.css:1024-1030`）是静态托管约束下的理性设计，不是「页面混乱、没做双语路由」。同理，藏青 `#102948`、纸白 `#eef3fa`、黄 `#f1b014` 的品牌色板，以及 Space Grotesk + IBM Plex Mono 的自托管组合（不用系统默认 Arial/Times，也没有外链 Google Fonts 的隐私与离线隐患）构成了本站最扎实的识别度。首屏说服力不足是因为信息取舍和文案内容不对，**绝不能**用加紫蓝渐变、毛玻璃卡片、JS 打字机或轮播去「治」，那会毁掉现有的编辑排印气质。
2. **Selected work 的 2+3 非对称网格和卡片内的「实心 Demo / 细字 Source」两级按钮本身就是好设计，不要改成五张等大卡或全部统一按钮样式。**
   `global.css:369-372` 让前两张卡跨 3 列（实测 480px 宽）、后三张卡跨 2 列（315px 宽），在格式塔上形成清晰的 `2 + 3` 主从分组（第一梯队 2 个代表作，第二梯队 3 个补充代表作），比五张一模一样的等宽大条更有策展呼吸感；2+3 在第二行收缩宽度、让摘要折成 3–4 行（第二排卡高 248px vs 首排 225px）也完全在可接受范围，`.card-links` 用 `margin: auto 0 0` 把每行按钮对齐在卡片底部（`global.css:451`）的工艺是对的。同样，卡片与详情页 `a.demo` 的实心藏青底配浅色字（暗色模式翻成黄底藏青字，`global.css:456-482`）对照朴素下划线 `Source →`，是干净明确的「主行动 vs 次行动」范例——问题不在卡片按钮层级，而在 404 没用上它、列表把外链样式做得太吵。修复应当**推广这套主次关系**，而不是推倒它。
3. **All projects 把 5 个精选项目保留在 22 项完整目录里，本身是合理的信息架构，不该为了「去重」把精选从目录里删掉。**
   这是最容易被误杀的「看似重复其实合理」的一点：如果 `02 All projects` 只列剩下的 17 个非精选项目，那么当用户从导航直接点击 `All projects`（或从详情页 `← All projects` 返回）时，看到的就不是「All（全部）」而是「The other 17」——想找 `bangumi-anime-library` 的用户会被迫往回滚到 `01`，违背了用户对「All」二字的契约（`[N04]` 一致性与标准、`[N07]` 快捷路径）。真正的问题不是「同一项目出现在两个章节」，而是**两次出现的文案 100% 相同、没有增量 scent、且列表体量臃肿**。所以正确处方是保留完整 22 项目录，但让目录行更短、更轻、与橱窗文案分工（见 P1 第 4 条），而不是机械删行。
4. **0 JS 下不用 JS 筛选器/搜索框是边界自律；`view()` 滚动淡入在视口外透明也不是内容缺失 bug。**
   审查工具面向工具型 PWA/SPA，常见建议是「加搜索框、加多选筛选、加排序下拉」，但本站 51 页纯静态、承诺 0 运行时 JS，为了一个 22 项的短列表引入客户端筛选脚本属于得不偿失——22 个项目远没到需要搜索过滤的认知负荷阈值（22 行本身 30 秒就能扫完）。同样，BRIEF 已说明 `*-full.png` 拼接时视口外卡片因 `animation-timeline: view()` 呈半透明/透明是入场区间的真实机制而非内容缺失，且 `prefers-reduced-motion: reduce` 已做彻底降级（`global.css:754-773`）。我们批评的只是**首屏折叠线边缘露出 `opacity≈0.33` 卡边**这一具体观感瑕疵（局部调整首排卡动画区间即可），不应扩大成「删除全站滚动动效」的粗暴处方。

---

## 5. 如果只能改 3 件事

1. **重塑首屏「身份映射 + 价值一句话 + 作品露出」的 3 秒动线（纯文案 + CSS 尺寸微调，0 JS）**：删掉 `.eyebrow` 黄底 `PORTFOLIO` 与 `PRIMARY` 黑话、改为一行直白副标点明 `Deckard` 与 `@xyykmkefke` 的关系，收敛 `h1` 与 `.hero` 纵向尺寸并消除 tagline 孤词 `diffs.`、把右栏构建黑话换成能力栈说明；同时把移动端 `.stats` 从三行 101px 巨数改回紧凑三列或单行事实文字，去掉 64px 的 `2022` 政绩化大数字并统一 `25/8` 统计口径——**预期收益**：桌面首屏完整露出首批精选卡标题与 CTA、消灭半透明卡边残影，移动端不再裁切 `2022` 并在首屏底部露出 `Selected work` 入口，访客 3 秒内能说出「这是谁、做什么工具」。
2. **在不删目录项的前提下消除橱窗/列表零增量复读与 52 链接噪音（模板重排子元素顺序 + 精简文案，0 JS）**：精选卡增加不重复的钩子文案或自托管静态截图（写死 `width/height` 保证 0 CLS），`All projects` 保留完整 22 项但把 `.repo-sum` 换成极短标签、去掉 22 个 `repo ↗` 键帽外框只留单一轻量外链，并把 `.repo-actions` 在 DOM 移到 `.repo-sum` **之后**（archived 行外链同步降权）——**预期收益**：`#all` 区块高度与外链视觉跳点减少一半以上，修复移动端「标题→按钮→摘要」的断裂阅读顺序，让 `Selected` 重新具备筛选价值、中段滚动不再原地打转。
3. **补齐详情/关于/404 的信任内核与闭环行动，修掉假可供性与收尾烂尾（纯 Astro/HTML/CSS 小改，0 JS）**：详情页把 `Topics` 降为无编号轻量行或真实锚点链接、让有结果的 `Evidence` 前置（有条件下放一张自托管运行截图），返回链接提供 `Selected` 与 `All` 双出口；Browse 的 `.pill` 改为真链接/锚点跳转或去掉胶囊边框，语言按数量降序排列并对齐 lede 顺序；About 首屏补上一段真正的作者自我介绍与联系方式、修正 `dt`/`dd` 字级倒挂；给 404 的 `Home/首页` 套上现成的 `class="demo"` 主按钮并修正中文同义反复；最后把空壳 `03 Elsewhere` 与构建日志页脚合并成带作者署名和联系链接的实线收尾带——**预期收益**：在不触碰 0 JS 与品牌色板的前提下，让访客从「点开作品 → 看懂价值 → 了解作者 → 联系或继续浏览」形成完整闭环，消除全站一致的半成品收尾感。
