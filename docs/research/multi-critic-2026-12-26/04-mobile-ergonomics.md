# 移动端与响应式人机工学批评报告（视角代号：mobile）

## 1. 视角与审查范围声明

我以移动端/窄屏/触控/视口适配为唯一审查视角，不评价桌面 6 列网格本身。审查过程中严格遵守隔离规则：只读了 `BRIEF.md`、`ui-commercial-critic/SKILL.md` 与本站源码/CSS，未读取旧单人审查报告或本目录下任何其他子代理产出，未修改站点源码、未停止 8766 服务。

- **用 `inspect_images` 读取过的既有截图（12 张）**：`en-home-mobile-top.png`、`zh-home-mobile-top.png`、`en-home-mobile-selected-natural.png`、`dark-en-home-mobile-top.png`、`en-home-mobile-settled-full.png`、`zh-home-mobile-settled-full.png`、`zh-browse-mobile-top.png`、`en-browse-mobile-settled-full.png`、`en-detail-mobile-settled-full.png`、`dark-en-detail-mobile-settled-full.png`、`en-about-mobile-settled-full.png`、`en-404-mobile-top.png`。诚实说明：其中 `zh-home-mobile-top.png`、`en-home-mobile-selected-natural.png` 等在本轮上下文中直接以像素呈现并逐区核对；部分早批图片像素在上下文压缩中被移除，为避免凭记忆编造视觉细节，本报告所有涉及位置、间距、折行、字号的结论均以我自跑的 Playwright 实测数据为最终依据。
- **自跑 Playwright 实测**（在 `ui-commercial-critic` 下用 `node` + `playwright` + Edge `msedge.exe` 连接 `http://127.0.0.1:8766`，脚本与原始 JSON 存于 `audit-io/multi-critic/tmp-mobile/`，产出 `part1.json` / `part2.json` / `part3b.json` / `part4.json` 及 40 余张自截图如 `se1-en-top.png`、`repos-en-320-list.png`、`repos-en-390-list.png`、`sub-zh-detail-390-top.png`、`sub-zh-browse-320-top.png`、`stress-font150-home-320-top.png`、`stress-textSpacing-home-320-top.png` 等）：
  - 首页 `/` 与 `/zh/` 在 **320 / 360 / 390 / 430px** 四档宽度下的顶栏各行盒模型、语言按钮、5 个导航项的 `Range.getClientRects()` 文本行数（区分“项内文字折行”与“导航整体换行”）、相邻热区间隙、hero 各子元素与 `.stats` 高度、首张 `.card` 顶边坐标、22 个 `.repo` 的子元素坐标/字距/折行与行高。
  - 补测短视口 `320×568`（iPhone SE 一代）、`360×640`、`375×667`（iPhone SE 二/三代），用于核验红线 A 的视口占比与导航折行临界点。
  - 子页面 `/zh/browse/`、`/zh/p/bangumi-anime-library/`（及多个长名称项目页）、`/about/`、`/404.html` 在 390/320px 的 `.facts`、`.browse-list`、`.detail-links`、`.pn`、`.topics .pill` 实测。
  - 压力与偏好抽查：根字号 150%（`html{font-size:24px}` 的 rem 弹性缩放，非整页像素缩放）、WCAG 1.4.12 文本间距覆盖、`prefers-reduced-motion: reduce`、暗色模式（`prefers-color-scheme: dark`）。

---

## 2. 总体审美判决

**本视角美学完成度：5.5 / 10。**

这套界面的移动端适配目前停留在“用 `min-height:44px` 把所有链接垫高、把多列网格全部压成一列”的初级响应式阶段：骨架没有横向崩塌，品牌三色和字体资产也保住了，但移动端的信息优先级和排印微工艺明显失控。在 390×844 首屏里，访客看完一整屏顶栏、眉条、巨大 `Deckard` 和三行重复“离线”文案后，屏幕下三分之一被 `25 / 8 / 2022` 三个左对齐大数字纵向铺满，**连 `01 Selected work` 标题都看不到**；气质上不像一个移动优先的作品集，更像把一张桌面海报等比收窄后硬塞进手机。导航在 375px 被挤到只有 4.5px 缝隙、在 ≤369px 英文页直接掉出一个孤零零的 `GitHub ↗` 第三行；22 条 All projects 拉到 5 屏多长，且语言标签与项目名基线错位 8.5px。好消息是它诚实、干净、不花哨，绝大多数问题用纯 CSS 就能外科修复，不需要推翻品牌骨架。

**4 条架构红线在移动端视角下的判定（逐条给证据）：**

| 红线 | 判定 | 证据与边界说明 |
| --- | --- | --- |
| **A 首屏失衡** | **基准视口 390×844 未命中；真实短视口（320×568、360×640 英文页）命中 `>30%` 分支** | 自跑 Playwright 用 `Range` 文本矩形实测：320/360/390/430px（中、英）**所有导航项内部文字均为单行**，`navWrapped = false`（320px 英文 `All projects` 宽 94.5px、单行未折）。390×844 下 header 高 140.4px，占视口 **16.63%**（<30%，无搜索/筛选区），故基准态不命中 A。但英文 `.site-nav` 在视口宽 **<369.7px** 时换成两行导航，header 总高 **192.4px**：在 **320×568（iPhone SE 一代）占视口高 192.4/568 = 33.87%（>30%，命中 A）**；在 **360×640 占 192.4/640 = 30.06%（>30%，临界命中）**。中文在 320×568 为 140.4/568 = 24.72%（未超）。 |
| **B 动线与空间撕裂** | **常规态未命中；150% rem 字体缩放压力态命中横向溢出** | 默认 100% 缩放下 320/360/390/430px 中英首页及所测子页 `scrollWidth === innerWidth`，`horizontalOverflow = false`，卡片内部未跨对角撕裂。但在 `html{font-size:24px}`（rem 150%）下，320px 首页 `scrollWidth = 386px`（横向溢出 66px），详情页 `scrollWidth = 327px`（溢出 7px），满足压力态 `horizontalOverflow` 条件（见 P1 `[A09]` 条目）。 |
| **C 控件平铺** | **未命中** | 移动端首屏筛选下拉框为 0、筛选状态按钮为 0；独立控件只有 1 个语言切换与全局导航。卡片底部为 1 实 1 文两个链接，远低于“>5 个筛选/状态按钮未经收敛平铺”的门槛。`/browse/` 的 24 个 `.pill` 实测是非交互 `<span>`，不计入筛选控件数量（但其“伪筛选”问题在 P1 另述）。 |
| **D 运行时缺陷** | **未命中（架构上不适用）** | 纯静态 Astro 输出，客户端可执行 JS 为 0（`Base.astro:89-90` 仅有 `type="application/ld+json"` 结构化数据），无 IndexedDB、无 Hash 路由、无水合闪烁，22 行列表为静态 HTML。不存在冷启动空状态闪烁与长任务阻塞的运行时土壤。 |

---

## 3. 分级缺陷清单（按 P0 > P1 > P2 排序）

### [P0] [实证确认] [红线 A, H06, G01] 英文导航在 ≤369px 折出“孤儿第三行”顶栏，短视口下顶栏占比突破 30% 红线
- **位置与选择器**：全站（英文页 `/`、`/browse/`、`/about/`、`/p/.../` 及 404）`.site-header`、`.site-nav`；移动端样式 `src/styles/global.css:1057-1075`，基础样式 `global.css:138-146, 171-178`。
- **证据**：自跑 Playwright（`part1.json`、`part2.json`）+ 自截图 `tmp-mobile/se1-en-top.png`、`home-en-320-top.png`：
  - `.site-header` 在 320/360px 英文页高度为 **192.4px**，精确构成：`padding-top 20 + 首行(brand/lang 均 min-height:44) 44 + row-gap 10.4 + .site-nav(两行 44+8+44) 96 + padding-bottom 20 + border-bottom 2 = 192.4px`。
  - 导航 5 项单行自然总宽实测为 `63 + 94.5 + 47.2 + 44 + 68.2 = 316.9px`，加上 `column-gap: 0.2rem`（3.2px）最小间隙 4×3.2=12.8px，单行所需 nav 宽度为 **329.7px**，对应视口宽度门槛 **369.7px**。
  - **320px 英文**：第一行 4 项（`Selected / All projects / Browse / About`，间距 10.4px，`About` 被 `min-width:44px` 撑到右缘 x=300），第二行 y=126.4 处**只剩一个 `GitHub ↗`（x=20，宽 68.2px）孤悬左端**，右侧空出 211.8px。每个链接内部文字均未折行（`navWrapped=false`），但视觉顶栏变成三行。
  - **360px 英文**（如 360×640 老安卓）：同样折成两行，第一行间距 23.8px、第二行只有一个 `GitHub ↗`；在 `360×640` 下 header 占比 **30.06%**，在 `320×568`（SE1）下占比 **33.87%**（`se1-en-top.png` 中首屏近 1/3 被顶栏吃掉，眉条刚从 y=224.4 开始）。
- **为什么这是审美问题**：格式塔接近性与对称性上，第二行孤零零一个左对齐 `GitHub ↗` 是典型的“孤行（orphan/widow）”，打破了上方 4 等距分布的节奏；它既不是左对齐列表（第一行被 `space-between` 拉满到右边缘），也不是右对齐工具组，看起来像排版溢出后没收拾的残行。加上 `header` 下方还有一条 2px 藏青粗线，三道横带（品牌行、四项行、单行 GitHub）把页头压成一块沉重的横匾。
- **修复建议（0 JS 约束内）**：
  1. 把断点 `≤640px` 内 `.site-nav` 改为 `flex-wrap: nowrap; column-gap: 0.5rem;`，并将 `.site-nav` 字号在窄屏从 `0.82rem`（13.12px）降到 `0.75rem`（12px）左右、释放 `About` 的冗余 `min-width:44px`（保留 `min-height:44px` 垂直触控高度）。注意实测约束：当前文字总宽 316.9px 超出 320px 可用宽 280px 共 **36.9px**，必须同时把 `font-size` 降到约 12px 并压缩 `GitHub ↗` 文案后缀（例如窄屏显示 `GitHub` 不带 `↗`，`ui.json` 纯文案微调、0 JS）才能稳进 280px 且保证相邻间距 ≥8px；改后须在 320 / 360 / 375 / 390px 重跑验证 `navRowCount===1` 且 `minGap>=8px`，不可只加 `nowrap` 硬压导致文字贴死。
  2. 若不压缩字号，备选纯 CSS 方案是把 `GitHub ↗` 在移动端用 `display:none` 从顶栏隐藏（页尾 `03 Elsewhere` 已有 `github.com/xyykmkefke ↗` 完整外链，`src/pages/index.astro:113-116`）。副作用：顶栏少一个直达 GitHub 入口、全站页面共享顶栏与页脚可见性不一致，需权衡；优先推荐方案 1 的紧凑单行。

### [P1] [实证确认] [N08, G05, H02, G01] 首屏信息架构头重脚轻：统计三格竖排吃掉 304px，首屏 0 项目、第一张卡片远在 1.2 屏之后
- **位置与选择器**：`/` 与 `/zh/` 的 `.hero`、`.eyebrow`、`h1`、`.hero-copy`（`.tagline / .tagline-sub / .tagline2`）、`.stats`，以及 `#selected`；源码 `src/pages/index.astro:35-62`、`src/pages/zh/index.astro:36-63`，样式 `global.css:208-309, 623-643`。
- **证据**：自跑 Playwright（`part1.json`）+ `metrics.json` + 亲眼核对 `zh-home-mobile-top.png` 像素：
  - 390×844 英文首屏可见序列：顶栏 `0–140.4` → `.eyebrow` 眉条 `y=172.4, h=36.8` → `h1` `Deckard`（`y=233.1, h=61.8, fs=67.2px`；因 `clamp(4.2rem, 15vw, 9.5rem)` 中 `4.2rem=67.2px` 下限在 448px 以下恒生效，320–430px 的 `h1` 全是 67.2px）→ `.hero-copy`（上边框在 y=331）内 `.tagline` `y=357, h=78`（**3 行**，20.8px/26px；320px 时 `h=103.9` 达 **4 行**）+ `.tagline-sub`（`Offline, gate-checked, disk-saved.`）+ `.tagline2`（`Snapshot-driven · rebuilt offline`）→ `.stats` `y=555` 起。
  - `.stats` 在 `≤640px` 被 `global.css:641-643` 强制 `grid-template-columns: minmax(0,1fr)` 单列：`25`（y=555, h=100.8）、`8`（y=655.8, h=101.8）、`2022`（y=757.5, h=101.8）**各占一整行，总高 304.3px**（`dd` 字号 39.2px）。在亲眼看到的 `zh-home-mobile-top.png` 里，屏幕下三分之一被 `公开仓库 25`、`在线演示 8`、`GITHUB 注册于 2022` 三行占据，`25` 和 `8` 右侧约 80%–90% 宽度全是空白纸面；首屏内**没有任何项目名、卡片或 `01 精选作品` 标题**（英文 `01 Selected work` h2 顶边 `y=940.3 > 844`）。
  - 首张项目卡片顶边 `y`（文档坐标）实测：英文 320/360/390/430px 分别为 **1117.0 / 1065.0 / 1013.0 / 1013.0px**；中文分别为 **1013.0 / 1013.0 / 987.0 / 430px→987.0px**。折算成 844px 视口，第一张卡片位于 **1.17–1.32 屏**处：访客需向下滚动 **143–169px（0.17–0.20 屏）**才能看到第一张卡片的顶边，滚动 **约 444px（0.53 屏）**才能看完第一张卡片。
  - 在 iPhone SE 一代（320×568）上更严峻：首张卡片顶边 y=1117，**需要滚动 549px（约 0.97 个 568px 屏幕）才能第一次看到卡片上边缘**；文案层还三次重复“离线”语义（眉条下方 tagline → `离线运行·门禁校验·数据落盘` → `快照驱动·离线重建`）。
  - 对照 inconsistency：同属数据条 `<dl>` 的详情页 `.facts` 在移动端保留了 **2 列网格**（`global.css:1139-1141`），唯独首页 `.stats` 被压成 1 列，策略自相矛盾。
- **为什么这是审美问题**：作品集移动首屏的第一职责是“展示作品证据”，而不是展示三个 vanity metrics。把三个数字各自拉成 101px 高的整行，制造了三条大面积水平空白带（违反 G05 留白质量与视觉密度节奏），并将真正的内容起点推到折叠线以下；用户必须先读完关于“离线”的三次近义重复，才配看到第一个项目，这是典型的编辑叙事压倒浏览效率。
- **修复建议（0 JS 约束内）**：
  1. 删除/覆盖 `global.css:641-643` 的单列规则，让 `.stats` 在移动端保持 **3 列横排**（与桌面一致的 `repeat(3, minmax(0,1fr))`），在 `≤640px` 下设 `.stats div { padding: 0.75rem 0.5rem 0.8rem 0 }`、`.stats div + div { padding-left: 0.6rem; border-left: 1px solid var(--line); border-top: 0 }`、`.stats dd { font-size: 1.75rem }`（28px 时 `2022` 宽约 67px，可稳放进 ~110px 列宽而无需折行；`.stats dt` 保持 12px）。仅这一项即可把 `.stats` 从 **304.3px 压到约 85px（省约 220px）**。
  2. `h1` 移动端下限从 `4.2rem` 调到 `clamp(3.2rem, 15vw, 9.5rem)`（390px 下仍受 `15vw=58.5px` 控制，320px 下为 51.2px），省约 12–16px 高度并缓解小屏压迫。
  3. 移动端隐藏或合并冗余的 `.tagline2`（`.hero .tagline2` 与 `.tagline-sub` 语义重叠；隐藏视觉行不影响信息完整性，因为它只是“快照驱动/离线重建”修饰语），`.hero` 上 padding 从 32px 收到 20px、`.section` 移动端 `padding-top` 从 48px 收到 36px。预计首张卡片可从 y=1013 上移到 **y≈680–720**（进入 390×844 首屏内）。副作用：统计横排后数字变小，牺牲了“大字报”气势，但换来首屏出现真实作品，收益远大于损失；改后需实测确认 `2022` 不换行。

### [P1] [实证确认] [G01, H06, G04] 顶栏视觉结构松散：语言切换像孤立药丸/方钮飘在右上角，44px 隐形热区盒制造上下视觉落差与间距不达标
- **位置与选择器**：`.site-header` 内 `.brand`、`.lang-switch`、`.site-nav`；`src/components/SiteHeader.astro:15-24`，`global.css:148-198, 1057-1075, 1098-1107`。
- **证据**：自跑 Playwright（`part1.json`、`part2.json`）+ 亲眼核对 `zh-home-mobile-top.png` 像素：
  - 在 `zh-home-mobile-top.png` 中，右上角 `EN` 按钮是一个 **44×44px 的正方形边框盒**（1px 浅蓝灰 `#c3d3e6` 边框、4px 圆角、透明底、`padding:1.6px 8px`、字号 16px、字体为 sans Space Grotesk）；英文页是 `中文` **50×44px** 扁长盒。它与左侧品牌 `Deckard`（右缘 x=108.9）之间的水平距离高达 **211.1px**（390px 视口；320px 为 141.1px，430px 达 251.1px）——因为移动端 `.site-header .lang-switch { margin-left: auto }`（1066-1068）把它推到了最右端，而桌面端“紧跟品牌”的 `margin-left:-1rem`（1050-1055）在移动端被反转。
  - 字体系统打架：语言切换按钮用的是正文 **sans 16px / weight 500**，而正下方 5 个导航链接全部是 **IBM Plex Mono 13.12px**。同一个顶栏里出现两套字族、两套字号。
  - 垂直空间“空心化”：`.brand` 被 `min-height:44px` 撑到 `y=20–64`（文字本身约 20px 高，居中后上下各有约 12px 空白），导航 `.site-nav a` 也是 `min-height:44px`（`y=74.4–118.4`，13.12px 文字上下各约 11px 空白）。盒间距虽然只有 `row-gap:10.4px`，但**左侧品牌字形底部到导航字形顶部的实际光学空白约 34px**；而右侧语言按钮因为有可见的 1px 下边框（位于 y=64），**边框底部到导航字形顶部约 22px**。于是第一行下方左侧空 34px、右侧空 22px，横向上宽窄不一，视觉上语言按钮像一个贴了边框的小方块悬在角落，与下方无边框的 mono 文字导航格格不入。
  - **触控间距 H06（相邻边缘 ≥8px）实测违例**：
    - 375×667 英文（iPhone SE 二/三代、13 mini 宽度）：5 个导航项排成一行，但相邻盒间距实测仅 **[4.5, 4.5, 4.6, 4.5]px**（由 `316.9px` 文字总宽 + `space-between` 分配 335px 容器得出，严丝合缝）。
    - 320px 中文：5 项单行，相邻间距实测 **[6.8, 6.8, 6.9, 6.8]px**（<8px）。
    - 390px 英文：单行间距仅 **8.3px**（刚过 8px 及格线，余量极薄）。
- **为什么这是审美问题**：桌面端把 `中文` 放在品牌右侧并用 `margin-left:-1rem` 拉近，是一个“品牌 + 语言副标”的亲密组块（G01）；移动端改成 `margin-left:auto` 后，语言切换脱离了品牌语境，又因为没有实底填充、只有一圈浅灰细边，悬浮在 211px 空白之外，成为界面里的视觉孤儿。同时 44px 触控盒是为“触控指标”打的补丁，却没有用负 margin 或伪元素把**布局占位**和**热区**解耦，结果既撑高了 header（20+44+10.4+44+20+2=140.4px），又压窄了导航间距。
- **修复建议（0 JS 约束内）**：
  1. 移动端让 `.site-header .lang-switch` 回归品牌旁：覆盖为 `margin-left: 0.5rem`（删除 `margin-left:auto`），并给 `.site-header` 加 `justify-content: flex-start` 或保持 `space-between` 但通过 DOM/Grid 让语言键紧跟品牌（若不改动 DOM，可设 `.brand { margin-right: 0 }` 并将 `.lang-switch { margin-left: 0 }`、`.site-nav { width:100% }`，此时 `space-between` 仍会把 brand 与 lang 拉开——因此纯 CSS 最干净写法是在 `≤640px` 把 `.site-header` 改为 `display:grid; grid-template-columns: auto 1fr; column-gap: 0.75rem;`，`.brand` 放 col 1，`.lang-switch` 用 `order:-1` 不行会换 DOM 顺序；**最稳妥做法是保留 flex，把 `.lang-switch` 改为 `margin-left: 0.75rem; margin-right: auto`**——这样它紧跟在品牌右侧，而 `margin-right:auto` 吸收全部右侧余量，无需改 DOM！）。
  2. 视觉上去掉“孤立方框感”：`.lang-switch` 恢复紧凑视觉尺寸（如 `font-family: var(--mono); font-size: 0.78rem; min-height: 0; padding: 0.2em 0.55em; border-color: transparent` 或仅保留下划线），再用纯 CSS 伪元素扩展真实触控热区：`.lang-switch { position: relative } .lang-switch::after { content:""; position:absolute; inset:-8px }`（上下左右各扩 8px，使实际触控范围 ≥44px，而布局高度只占 ~28px）。同理 `.brand` 的 `min-height:44px` 也可视情况降到自然高度配合伪元素扩热区。副作用：伪元素扩热区超出元素盒模型，需检查与相邻链接的 `elementsFromPoint` 不重叠（品牌与语言键间距保持 ≥12px 即可安全规避），同时视觉行高下降可让顶栏从 140px 降到约 108–116px。
  3. 导航间距底线：将 `.site-nav` 的 `column-gap` 下限从 `0.2rem`（3.2px）提到 `0.5rem`（8px），配合本条缺陷 Top 1 的窄屏字号/文案收敛，保证 375px 不再出现 4.5px 挤压缝。

### [P1] [实证确认] [G06, G04, G01] All projects 列表：语言标签与项目名基线错位 8.5px，`archived` 灰标频繁孤占一行
- **位置与选择器**：`/ #all` 与 `/zh/ #all` 的 `.repo-head`、`.repo-name`、`.repo-lang`、`.tag-archived`；模板 `src/pages/index.astro:87-106`、`src/pages/zh/index.astro:88-107`，样式 `global.css:505-550, 652-655, 1078-1116`。
- **证据**：自跑 Playwright 用字符级 `Range.getClientRects()` 实测（`part4.json` `reposDetail-*`）+ 自截图 `tmp-mobile/repos-en-320-list.png`、`repos-en-390-list.png`：
  - **基线崩坏根因**：桌面 `.repo-head` 是 `align-items: baseline`（`global.css:515`），但移动端补丁 `global.css:1112-1116` 把它改成了 **`align-items: flex-start`**。同时 `.repo-name` 被设为 `display:inline-flex; min-height:44px`（1094-1097），盒子高 44px、文字垂直居中；而旁边的 `.repo-lang` 是普通 `span`（12px 字号、行高 19.2px、盒子高 19.2px），顶对齐后 `.repo-lang` 的字形顶边比项目名字形顶边**高出 8.4–8.5px**（四个宽度实测 `glyphOffsetLangMinusName` 全部稳定在 **-8.5 / -8.4px**）。例如 `evolve-compiler` 名字字形 y=2565.3，同行的 `Python` 字形却在 y=2556.8——语言标签像漂在标题左肩上方的小字，完全不在一条基线上。
  - **元信息折行**：语言标签掉到名称下一行（`langWrappedBelowName`）的数量：390px 为 0 个，360px 为 1 个（`ui-commercial-critic`），**320px 达 5 个**（语言字形比名称字形低约 44.4px，单独占一行，左侧对齐到 x=63.2）。
  - **`archived` 徽章孤行**：`.tag-archived`（12px、1px 灰边框、3px 圆角小胶囊）在 `.repo-head` 折行中被挤到**独立一行**（y 与名称、语言均不在同一行）的比例极高：430px 有 2 个、**390px 有 3 个、360px 有 5 个、320px 高达 8 个（13 个归档项目中占 8 个！）**。320px 掉单行名单包括 `gameshot-vault`、`eval-loop`、`local-sync`、`genart-runtime` 等。于是出现 `名称`（行 1）→ 孤零零一个小灰框 `[archived]`（行 2，独占约 25px 行高）→ 按钮行（行 3）→ 摘要 3–5 行（行 4–8）的 6–8 行碎块。
  - 缩进一致性核实（正面事实）：折行后的内容（语言、archived、actions、摘要）**确实保持一致的悬挂缩进**，统一从 x=63.2px 开始（`.repo` 网格列 `2.2rem`（35.2px）+ `column-gap: 0.5rem`（8px）= 43.2px，`src/styles/global.css:652-655`），没有掉到 `01` 编号（x=20）正下方。但代价是编号列在 320px 屏上吃掉了容器宽度的 15.4%（43.2 / 280px），导致内容列只剩 **236.8px**，进一步逼出了上述折行。
- **为什么这是审美问题**：排印的底线是“同一逻辑行的文字共享一条基线”。8.5px 的基线错位相当于把 12px 的小字硬生生往上提了半个字高，肉眼直接看到标题行是歪的；而 `archived` 标签单独掉一行，既不跟标题成组、也不跟摘要成组，形成一颗漂浮的灰色孤岛，破坏 G01 接近性。
- **修复建议（0 JS 约束内）**：
  1. 恢复 `.repo-head` 的基线对齐，并消除 44px 内联盒对基线的干扰：`global.css:1112-1116` 改回 `align-items: baseline`（或 `align-items: center`，但 baseline 更优），同时把移动端 `.repo-name` 的触控实现从 `display:inline-flex; min-height:44px` 改为正常 `display:inline`（或 `inline-block` + 垂直伪元素扩热区），让 `.repo-name` 的文字基线重新成为 flex 基线，`Python` 与标题即可严丝合缝对齐（字号差用 `font-size` 体现，而不是靠顶对齐错位）。
  2. 释放横向宽度：将 `.repo-num` 改为行内编号（例如 `.repo` 改单列，`.repo-num { display:inline; margin-right:0.5rem }`，`.repo-name` 与 `.repo-num` 同处一个标题行，摘要与操作行设 `padding-left` 或不缩进满宽 280px）。320px 下内容宽度立即从 **236.8px 增加到 280px（+18%）**，`ui-commercial-critic` 等长名称与语言标签同排率会显著提升，`archived` 也可与语言同行而不再孤行。
  3. 给 `.tag-archived` 加 `white-space:nowrap`（已有字体尺寸 12px）并减少 `.repo-head` 的 `column-gap` 到 `0.6rem`（9.6px），避免不必要折行。风险：编号内联后失去左侧整齐的 01–22 纵向数字轴；若偏爱编号轴，可保留窄编号列（`1.6rem` 列宽 + 6px gap = 31.6px）并把编号也设 12px。

### [P1] [实证确认] [G01, N08, H02] 22 条 All projects 拉出 4252px（5 屏）重复块，操作按钮插在标题与描述之间、链接视觉权重倒挂
- **位置与选择器**：`#all`、`.repos`、`.repo`、`.repo-actions`（`.repo-demo`、`.repo-repo`）、`.repo-sum`；`src/pages/index.astro:81-110`（`.repo-actions` 在第 94–103 行，位于第 105 行 `<p class="repo-sum">` 之前），`src/pages/zh/index.astro:82-111`，`global.css:486-569, 996-1014, 1108-1123`。
- **证据**：自跑 Playwright（`part1.json`、`part4.json`）+ 自截图 `repos-en-390-list.png`、`repos-en-320-list.png`：
  - **长度占比**：390px 英文全页 `scrollHeight = 7181px`（8.51 屏）。其中 `#all` 从 `y=2382.8` 开始，高 **4407.8px**（**5.22 屏**），内部 `<ol class="repos">` 高 **4252px（5.04 屏）**，占全页总高的 **61.4%**（中文 390px 下 `#all` 高 4100.1px / 总 6780px = 60.5%）。在 320px 英文下 `#all` 高 **5126.5px**（6.07 个 844px 屏，或 **9.03 个 568px SE1 屏**）。
  - 访客要看非精选的 17 个项目，必须先滑过 140px 顶栏 + 752px hero + 1491px 精选卡片区，**滚动约 1539px（1.82 屏）才能看到 `02 All projects` 标题**（y=2382.8）。
  - **每条多高**：390px 英文每条 `.repo` 高 **177.5–231.7px，平均 193.2px**；320px 英文平均 **224.9px、最高 254.7px**（最矮也有 177.5px）。一条普通文字列表项在 320px 下高达 255px——比一张精选卡片（252–275px）还几乎一样高，而它只是一行标题加两三行摘要。
  - **行内顺序与间距（标题—按钮—描述的夹心结构）**：移动端 `.repo-actions` 被设成 `flex-basis:100%` 独占一行（`global.css:1117-1123`），插在 `.repo-name` 和 `.repo-sum` 之间。实测项目名下方 **8.8px** 就是按钮行；按钮行高 **44px**（`.repo-demo` 宽 69.4px、`.repo-repo` 宽 74px、padding `6.4px 12px`）；按钮行底边到下方 `.repo-sum` 盒子顶边的间距实测仅 **3.2px**（`.repo-sum { margin: 0.2rem 0 0 }` = 3.2px）。
  - **链接比项目名更“像控件”**：项目名是 17px（1.06rem）粗体藏青无下划线纯文字；而 `Demo →` 是 mono 12.8px、weight 500 且带 **2px 粗琥珀色下划线（`--decor #a56d00`，`global.css:552-558`）**，`repo ↗` 则是**白底、带 1px 灰边框 + 2px 底边加粗的键帽方块**（`.repo-repo`，`global.css:996-1008`），高 44px、宽 74px。于是在每一行里，拥有硬边框、白色填充、2px 底边和 44px 高度轮廓的键帽按钮群，比无框的项目标题更像可点击主体。
  - **描述折行率**：320px 英文下 22 条摘要里 **16 条折成 3 行、3 条 4 行、2 条 5 行，只有 1 条是 2 行**（`sumLinesCounts: {"2":1,"3":16,"4":3,"5":2}`）；390px 下也有 8 条折成 3–4 行。13 个 `archived` 灰色条目因名称置灰（`.is-archived .repo-name { color: var(--muted) }`），标题本身就不突出，再叠加灰胶囊和键帽按钮，整屏看起来是“编号 + 灰字 + 按钮 + 灰段落”的 22 次机械复读。
- **为什么这是审美问题**：
  1. 违反格式塔接近性（G01）：读者自然的视线顺序是“项目名 → 它是什么（摘要） → 感兴趣再点链接”。现在的结构是“项目名 → 8.8px → 一排外跳按钮 → 3.2px → 项目摘要”，按钮条像一把楔子横插在标题和解释文字中间，摘要被挤到紧贴按钮底部的位置（3.2px 盒间距），归属感受到干扰。
  2. 信噪比与层级倒挂（N08）：外链跳转（Demo、GitHub）是离开本站的次要动作，却拿到了每行唯一实底边框容器和粗下划线的视觉特权；真正承载项目理解的内部详情页入口（项目名）反而没有按钮感。
  3. 列表疲劳（N08 / H02）：5 屏多长、每屏只能装约 4 条且结构完全同构的列表，没有任何折叠、分组锚点或节奏变化（active 9 条与 archived 13 条之间连一个分组小标题都没有，只有灰色字色突变，用户滑到第 10 条也不知道后面全是 archived）。
- **修复建议（0 JS 约束内）**：
  1. **理顺 DOM 顺序（推荐直接改 Astro 模板，仍 0 JS）**：把 `<span class="repo-actions">…</span>` 从 `.repo-head` 内移到 `<p class="repo-sum">` 之后，并在 CSS 中让 `.repo-actions` 正常参与块级/网格排布（不再需要 `display: contents` 或 `flex-basis:100%` 这种 hack）。这样 DOM 顺序 = 视觉顺序 = 读屏顺序 = Tab 顺序（标题 → 摘要 → 操作），彻底消除按钮夹心。若坚持不改模板纯 CSS 重排，可用 `.repo > div { display:flex; flex-direction:column }` + `.repo-sum { order:1 } .repo-actions { order:2 }`，但这会造成视觉顺序与读屏 DOM 顺序不一致（摘要无焦点元素故 Tab 顺序仍正常，但读屏先读按钮再读简介），需注明取舍。
  2. **压缩行高**：`.repo` 移动端上下 padding 从 `0.95rem`（15.2px）降到 `0.7rem`（11.2px）；`.repo-sum` 设 `margin-top: 0.35rem; margin-bottom: 0.45rem` 并可选用 `-webkit-line-clamp: 2`（两行截断，完整简介保留在详情页——属于视觉截断，需权衡 H05，但详情页一按即达）；按钮行紧凑化（`min-height:40px` 或通过伪元素保 44px 热区、视觉高度 32px）。预计每条行高可从 ~193px 降到 **~125–140px**，整段从 4252px 压到约 **2700–3000px**（改后需实测复核，不作为已测承诺）。
  3. **用原生 `<details>` 折叠归档项（需评估取舍）**：当前 `ordered = [...active, ...archived]` 已经保证第 1–9 条是 active、第 10–22 条全部是 archived（实测 `archivedFirstIndex = 10`，`archived` 共 **13 条**）。在构建期（Astro 模板，`index.astro:21` 已分别算出 `active` 和 `archived` 数组）把 9 条 active 直接渲染，把 13 条 archived 放进 `<details class="archived-group"><summary>已归档项目（13）</summary><ol class="repos">…</ol></details>`：
     - **收益（0 JS）**：原生支持键盘 Tab 聚焦 `<summary>`、Enter/Space 展开收起，读屏器自动播报展开/收起状态；静态 HTML 依然包含全部 13 条内容，SEO 爬虫照常索引；现代 Chromium/Edge/Safari 的页内查找（Ctrl+F）命中折叠内容时也会自动展开。列表首屏立减约 **60% 高度**（archived 行因多徽章最高，13 行折叠后只剩一个 44–56px 的 summary 条）。
     - **风险与默认可见性取舍**：默认收起会让“只看不点”的用户和屏幕阅读器虚拟光标浏览者默认忽略这 13 个仓库；`<summary>` 默认三角箭头样式需要自定义（去掉或美化 `::marker`），并设 `min-height:44px` 与清晰的数量说明（避免只写“Archived”让人不知里面有 13 个项目）；若项目主人很看重老项目曝光，可改为默认 `<details open>` 仅提供一键收起，但那样首访高度没省。**折中建议：默认收起（`open` 不加），但 summary 文案明确写出“Archived projects (13) · click to expand”**，既不丢数据又收敛了列表疲劳。
  4. **修正链接权重倒挂**：移动端 `.repo-demo` 去掉 2px 琥珀粗下划线，改与全站一致的 1px `--blue` 下划线（或字号保持 12px muted）；`.repo-repo` 去掉白底键帽边框，改成和 `Demo` 并列的轻量 mono 文字链接（`padding:0.4rem 0; min-height:44px`），让项目名重新成为每行唯一的强字重锚点。

### [P1] [实证确认] [G02, N01, H02, G05] `/browse/` 在移动端是 5.3 屏重复清单，24 个主题胶囊长得像筛选按钮却完全点不动，首屏项目被大标题推出屏幕
- **位置与选择器**：`/zh/browse/` 与 `/browse/` 的 `h1`、`.eyebrow`、`.section h2`、`.browse-grid`、`.browse-list`、`.topics .pill`；模板 `src/components/BrowseBody.astro:40-90`（第 86–88 行 `<span class="pill">{topic} · {list.length}</span>`），样式 `global.css:233-239, 313-340, 436-444, 906-971, 1045-1048`。
- **证据**：自跑 Playwright（`part2.json` `sub-zh-browse-*`）+ `metrics.json`（`en-browse-mobile` / `zh-browse-mobile`）+ `zh-browse-mobile-top.png` / `sub-zh-browse-320-top.png`：
  - **总长与重复**：`/zh/browse/` 在 390px 下 `scrollHeight = 4510px`（**5.34 屏**），320px 下 **4735px**。`01 By state / 按状态` 从 h2（y=432）到 `02`（y=2042）占 **1610px**，列出 Active 9 + Archived 13 共 22 个项目；`02 By language / 按语言` 从 y=2042 到 `03`（y=3934）又占 **1892px（2.24 屏）**，把几乎同一批 22 个项目按语言**再完整列一遍**。
  - **伪筛选控件（可供性欺诈）**：`03 By topic` 下 24 个主题标签全部渲染为 `<span class="pill">topic · count</span>`（`BrowseBody.astro:87`），没有 `href`、不可点击。它们有边框（1px `--line`）、圆角 4px、`padding` 和等宽数字，视觉上与全站其他胶囊标签/按钮高度相似（`global.css:436-444`）。实测 `.pill` 高 **25.5px**、水平间距 7.2px。在一个标题就叫“Browse / 分类浏览”的页面上，移动端用户拇指最自然的动作就是去点 `bangumi · 4` 或 `pwa · 5` 来筛选——**点了之后毫无反应**（无 `:active` 反馈、无跳转、无筛选）。这是纯静态站常见的“拿标签样式冒充筛选器”失误。
  - **首屏被仪式性大标题挤满**：`/browse/` 和 `/about/` 沿用了首页同款 `h1`（67.2px，`global.css:236`）、全宽 `.eyebrow` 横幅（37px 高 + 24px 下外边距）和 `.section` 48px 顶 padding。实测 `01 按状态` h2 顶边在 **y=432px**；第一个可点的项目链接（如 `bangumi-anime-library`）盒顶在 **y=572.4px**（li 顶边 y=564.2）。在 390×844 裸视口里它只勉强露在中下部（考虑 iOS Safari 底部工具栏遮挡 visual viewport 底部约 100–120px，首项链接已贴近浏览器底栏危险区）；在 **320×568（SE1）下，首个项目 `li` 位于 y=585.7–645.1，完全落在 568px 首屏之外**——用户点进“分类浏览”页，第一屏竟然看不到任何一个可浏览的分类结果。
  - 触控尺寸正面数据（避免误批）：`.browse-list a` 移动端高均为 **44px**，相邻链接边缘垂直间距实测最小 **15.3px**（li 总高 59.4px），符合 H01/H06，单列无横向溢出，这部分做得合格。
- **为什么这是审美问题**：G02 相似性原则要求“长得像一类东西的元素应当有共同的行为”。当 24 个带框胶囊长得像筛选芯片却全是死标签时，界面就在对用户的触控意图撒谎；而 5.3 屏里前 3.4 屏把 22 个项目换两个维度重复罗列、最后给一堆点不动的标签，既没有渐进式披露（H02），也让 Browse 页沦为信息效率最低的长页面。
- **修复建议（0 JS 约束内）**：
  1. **让主题标签能跳、或看起来不像按钮**（二选一，均 0 JS）：
     - 方案 A（推荐，真跳转）：把每个主题做成真实锚点链接 `<a class="pill" href="#topic-...">`，下方按主题分组渲染静态小节（或复用现有语言分组思路，但避免全量重复：可将主题小节默认包在原生 `<details>` 中）。改动只发生在构建期模板，不引入任何客户端 JS；锚点跳转受 `html { scroll-padding-top: 5rem }` 保护（`global.css:79`），落点不被遮挡。若怕页面更长，可只给 `.pill` 链接到详情页聚合视图，或直接去掉无链接的 03 区。
     - 方案 B（最省事）：保留 `<span class="pill">` 纯统计标签，但去掉按钮式边框和背景感（改成无框 mono 文字 `bangumi(4)` 用 `·` 分隔排成段落），并在上方 `.lede` 写明“以下为主题出现频次统计（非筛选器）”。彻底消除假按钮可供性。
  2. **子页面 `h1` 与眉条分级**：在 `.browse-page` / `body` 子页标识（或给 `main` 加 class）下覆盖 `h1 { font-size: clamp(2.4rem, 10vw, 3rem) }`（38–48px 而非 67.2px），眉条 `.eyebrow` 在子页面收窄 margin（`margin-bottom: 1rem`），`.section` 首个区块 `padding-top: 28px`。把第一个项目链接从 y=572 上移到 **y≈360–400px**，让 SE1（568px 高）首屏也能直接看到 2–3 个可点项目。
  3. `01 按状态` 与首页 All projects 高度重叠（都是 Active/Archived 平铺 22 项），可将 `01` 默认用 `<details>` 收起 Archived 子列表，缩短前两屏的重复感。

### [P1] [实证确认] [A09, I07] 150% 根字号缩放与 WCAG 1.4.12 文本间距覆盖下，320px 出现横向溢出与 `.facts` 内边距吞噬
- **位置与选择器**：全局（`.elsewhere a`、`h1`、`.site-nav`、`.facts div`、`.repo-name`、`code` 等 `rem` 尺寸与固定内边距组合）；`Base.astro:54`（viewport 未禁缩放，这点合规），`global.css:236, 573-589, 795-799, 817-844, 996-1014, 1139-1147`。
- **证据**：自跑 Playwright `addStyleTag` 压力实测（`part3b.json`，截图 `stress-font150-home-320-top.png`、`stress-font150-detail-320-top.png`、`stress-textSpacing-home-320-top.png`）。说明测试口径：这里测的是**根字号 `html{font-size:24px}`（rem 放大 150%）**，不是浏览器整页像素缩放（整页 150% 缩放会把 390px 物理屏的 CSS 视口缩到约 260px，本次最小实测视口为 320px）：
  - **150% rem（`html` 24px）+ 390px 宽**：首页与详情页均无横向溢出（`scrollW=390`），中文 5 个导航仍单行（`textLines` 全 1，间距约 9.2px），通过。
  - **150% rem（`html` 24px）+ 320px 宽**：
    - 首页 **`scrollWidth = 386px`（横向溢出 66px）**；详情页 **`scrollWidth = 327px`（横向溢出 7px）**，超出容器元素右缘越界。宽元素扫描直接定位到 `.elsewhere a`（`github.com/xyykmkefke ↗`）实测宽 **325.3px**、`x=20, right=345.3`，超出 300px 的内容右边界 **45.3px**（因其 `display:inline-block` 包裹 mono 不间断 URL 字符串，`global.css:578-589` 未设 `overflow-wrap`）。
    - 顶栏 `header` 高升至 **201.6px**，英文/中文 5 项在 320px 下导航区高 **100px**（5 项换两行，`GitHub ↗` 落到第二行）。
    - `.facts` 在详情页仍是 2 列网格（每格宽 140px），但 `.facts div` 的 `padding: 1rem 2rem 1.1rem 0` 与 `.facts div + div { padding-left: 1.5rem }`（`global.css:826-832`）按 rem 同步放大：**右 padding 48px + 左 padding 36px = 84px 横向内边距**，留给 140px 格内文字的内容宽度只剩 **140 − 84 = 56px**，而 `.facts dd` 字号 `1.05rem` 已放大到 **25.2px**（`JavaScript` 在此字号下约需 130px 宽），被迫剧烈折行或撑破。
    - `.stats` 总高从 304px 涨到 **458.5px**，首张卡片被推到 **y=1558px**（320px 下，1.85 屏）/ **y=1434.2px**（390px 下）。
  - **WCAG 1.4.12 文本间距覆盖**（`line-height:1.5; letter-spacing:0.12em; word-spacing:0.16em; p,li,dd,dt{margin-bottom:2em}`）：
    - 390px：首页与详情页均无横向溢出、导航未折行（`textLines=1`），但内容高度显著膨胀——`.stats` 涨到 **652.9px**，首张卡片从 y=1013 跌到 **y=1515.2px**。
    - **320px 首页：`scrollWidth = 344px`（横向溢出 24px）**。实测所有非 absolute 块级元素自身 `getBoundingClientRect().right` 均未超视口，说明是不可断行内联内容从容器内向右凸出所致（具体溢出文本节点未逐一枚举定位，诚实标注为残余定位缺口），但 `scrollWidth` 超宽是实测事实。详情页 `.pn` 上一项/下一项链接在 320px 下也换成两行左对齐（y=1691.7 与 y=1743.7，均 x=20），失去左右对照。
- **为什么这是审美问题**：A09 明确要求“150% 字体弹性缩放（rem）不溢出”，I07 要求文本间距弹性后不溢出。窄屏 + 字体放大恰恰是最需要单手近距离阅读的人群场景，此时出现 66px 的横向滚动条，整页会左右晃动、对齐轴全部错位；`.facts` 用 rem 写死 36–48px 内边距更是“盒子没放大多少、内边距先吃掉 60% 宽度”的典型弹性失效。
- **修复建议（0 JS 约束内）**：
  1. 给所有 `inline-block` / mono 链接与代码补断行规则：`.elsewhere a, .crumb a, .pn a, code { overflow-wrap: anywhere; word-break: break-word }`（`.elsewhere a` 尤其要加，当前 `display:inline-block` 让长 URL 不可断）。将 `<code>src/data/snapshot.json</code>`（`SiteFooter.astro:14`）也纳入检查。
  2. `.facts div` 的横向内边距改用**固定 px 或 clamp 上限**而非纯 rem：例如 `padding: 14px 12px 16px 0`，`.facts div + div { padding-left: 14px }`，使根字号放大时 24px 左右内边距只占总格宽的小头，不再吃掉 84px。`.repo-head`、`.card-links` 同理优先用 `px` 小间距而非 `rem` 大间距。
  3. 在 `@media (max-width: 360px)` 下给 `.facts` 设 `grid-template-columns: 1fr`（三行横排标签-值或自然换行），避免 140px 窄格在字体放大后硬塞两列。副作用：平时 320px 下 `.facts` 会变成 3 行稍高（但每格内不再拥挤，日期 `2026-12-24` 也有完整一行可放）。

### [P2] [实证确认] [H01, G06] `.evidence-src` 句内链接被强行撑成 44px 高 inline-flex，撑爆正文段落的行距节奏（H01 误伤内联文本链接）
- **位置与选择器**：详情页 Evidence 段落 `.claims + .lede` 内的 `<a class="evidence-src">README ↗</a>`；`src/pages/p/[name].astro:99-102`（中文件同理），`global.css:875-879, 1091-1097`。
- **证据**：自跑 Playwright 实测（`part4.json` `evidenceLede`）：390px 下该段文字为 `Each line is a claim from the repo README, re-checked verbatim on 2026-12-26. README ↗`，段落 `.lede` 总高被撑到 **65.5px**；`Range` 实测段落内普通文字行盒高为 **18px**（和 15px），而链接 `.evidence-src`（`README ↗`，宽 59.4px）因为 `global.css:1091` 把它列进了 `min-height:44px; display:inline-flex` 清单，矩形高度达到 **44px**，直接插在句尾把那一行的行高从 ~22px 撑到 44px，行高序列变成 `18px → 18px（跨 32px 行距跳跃）` 的畸形阶梯。
- **为什么这是审美问题 & 对 H01 适用边界的澄清**：
  - **这里必须区分“独立控件”与“正文句内链接”**：工具 H01 的 ≥44px 热区源自 Apple HIG 独立触控控件与 WCAG 2.5.5（AAA 级 Target Size Enhanced），而 **WCAG 2.2 AA 的 2.5.8 Target Size (Minimum) 底线是 24×24px，且明确豁免“句子或段落中的内联文本链接”（inline exception）**。用 H01 去批判详情页 `.claims` 里出现的句内小链接“不足 44px”属于公理误伤（若用 WCAG AA 看，甚至 24px 都不必强制于句内链接）。
  - 真正的缺陷是**开发者为了机械通过 44px 检查，把 44px 强塞给了句内链接**，结果毁掉了段落内部的垂直韵律（baseline rhythm），在正文里凿出一个 44px 高的大坑。
- **修复建议（0 JS 约束内）**：把 `.evidence-src` 从 `global.css:1091` 的 `min-height:44px` 选择器组里移除，让它恢复 `display: inline; min-height: 0`（保留 1px 下划线与 `--decor` hover/focus 态），让它与前后文字共享自然行盒（`.lede` 本身 12–13px mono，行高约 19–21px）。它的点击区域约为 60×20px，满足桌面与移动浏览惯例；若担心误触，可在段尾用空格或 `white-space: nowrap` 保证链接本身不折行即可。无风格副作用。

### [P2] [实证确认] [G01, G06, N04] 404 移动端标题与导语零间距紧贴、子页面 64px 顶留白未收敛，链接呈现“伪按钮尺寸”
- **位置与选择器**：`/404.html` 的 `.notfound`、`.notfound h1`、`.notfound .tagline`、`.detail-links a`；`src/pages/404.astro:14-27`，`global.css:251-258, 1018-1030, 1098-1107`。
- **证据**：自跑 Playwright（`part4.json` `nf404-390/320`、`part2.json` `sub-en-404-*`）+ `en-404-mobile-top.png` / `sub-en-404-390-top.png`：
  - `.notfound` 保持桌面 `padding: 64px 0 24px`（`global.css:1019`），未纳入 `≤640px` 媒体查询收敛；在 140.4px 顶栏下方又叠加 64px 空白 + 眉条（`y≈204–241`，下外边距 24px），把 `h1` 推到 **y=265.1**。
  - `.notfound h1` 字号 48px，`line-height: 0.92`（盒高 **44.16px**，`y=265.14–309.30`），紧跟其后的英文 `.tagline`（`global.css:252` 设定 `margin: 0`）盒顶**正好等于 h1 盒底（y=309.30，间距 0px）**。用 `Range` 测字形行盒：`h1Text.bottom = 317.1`、`pText.top = 309.3`，范围重叠 **-7.8px**（`glyphGap = -7.8px`）。尽管 `Not found` 没有下伸字母（g/j/p/q/y），不至于真正笔画相叠，但 48px 大标题与 20.8px 粗体导语之间的视觉间隔被压到近乎粘连，与上方眉条 24px、下方按钮行 1.5rem 的宽间距形成怪异的“上松下紧”。
  - `.detail-links` 里的 `Home`（文字实宽约 37px）和 `首页`（实宽约 32px）被 `min-width:44px`（`global.css:1106`）撑成 44px 宽的盒子（高 44px），但背景透明、只有下划线，触控盒比可见文字向左右各多伸出 3–6px。链接间距本身为 **22.4px**（无碰撞，H06 合格）。
  - 页长：390×844 下 `scrollHeight` 恰好 844px，320×844 下 938px（略超一屏）；`中文` 按钮在 404 页指向 `/zh/` 首页而非对应中文路径（`SiteHeader.astro:12` 默认回退），属于可接受的兜底。
- **为什么这是审美问题**：0.92 的行高本是给超大号展示标题（如首页 67.2px `Deckard`）设计的紧排参数，用在 48px 页面标题且 `margin:0` 紧贴正文时，会把标题的基线下沿空间吃光，看起来像上下两行字忘了加段落间距（G01 组内过紧、层级粘连），同时顶部 64px 留白又显得头重脚轻。
- **修复建议（0 JS 约束内）**：在 `≤640px` 中补 `.notfound { padding: 28px 0 24px }`，并给 `.notfound h1` 加 `margin-bottom: 0.75rem`（12px）或 `.notfound .tagline { margin-top: 0.75rem }`；去掉 `.notfound h1` 在小字号下的极端 `line-height:0.92`（改 `1.02`）。中文段（`lang="zh-CN"`）已有 `margin-top:2rem; border-top:1px dashed` 分隔（`global.css:1025-1030`），保持即可，风格完全统一。

### [P2] [实证确认] [G03, E01-APCA, N08] 暗色模式下卡片底色与页面底色几乎无差（1.04:1），却顶着一条刺眼的亮白 3px 顶边，卡片边界退化成“白条”
- **位置与选择器**：暗色 `@media (prefers-color-scheme: dark)` 下的 `.card`、`.browse-block`、`.tag-archived`、`.lang-switch`、`.repo` 分隔线；`global.css:62-71`（暗色 token）、`357-368`（`.card`）、`912-918`（`.browse-block`）。
- **证据**：自跑 Playwright 暗色上下文实测（`part3b.json` `darkHome`）与 `dark-en-home-mobile-top.png` / `dark-en-detail-mobile-settled-full.png`：
  - 实测颜色：页面背景 `rgb(16, 41, 72)`（`#102948`），卡片背景 `rgb(18, 38, 60)`（`#12263c`），常规边框 `--line` 为 `rgb(40, 72, 107)`（`#28486b`），而 `border-top: 3px solid var(--ink)` 在暗色下取 `--ink = #eef3fa`（实测 `cardBorderTop: "rgb(238, 243, 250)"`）。
  - 按实测 RGB 计算 WCAG 相对亮度比：
    - **卡片底 vs 页面底 = 1.04 : 1**（`#12263c` 甚至比 `#102948` 还略暗一点点，人眼几乎分辨不出卡片“面”的存在）。
    - **卡片侧/底边框 `#28486b` vs 页面底 = 1.55 : 1**（`.lang-switch` 边框、`.tag-archived` 边框、`.repo` 之间的 1px 分隔线同样只有约 **1.55:1**，在暗色移动端列表里几乎隐没）。
    - **卡片顶边亮纸白 `#eef3fa` vs 页面底 ≈ 13.4 : 1**。
    - 文字对比度良好（正面）：导航/次级文字 `#a8b8cf`（实测 `rgb(168,184,207)`）在 `#102948` 上约 **7.30 : 1**，主文字 `#eef3fa` 更高；`a.demo` 在暗色下切换为黄底藏青字（`#f1b014` / `#102948`，`global.css:472-482`），对比清晰。
- **为什么这是审美问题**：桌面宽屏里卡片之间有 16px 间距和左右网格对齐辅助定位；到了移动端纵向单列叠放 5 张精选卡和 3 列 Browse 卡时，每张卡片的“面”与页面底色融成一片（1.04:1），左右细框又只剩 1.55:1，唯独顶部横着一条 13.4:1 的高亮白杠。结果纵向滚动时视线捕捉到的不是 5 张完整卡片，而是 5 条互不相连的发光白横线悬在深蓝背景上，下方压着一团没有轮廓的暗块（G03 材质与边界层级断裂）。22 条 All projects 在暗色下也因为没有足够可辨的横向分隔线而更加连成一片。
- **修复建议（0 JS 约束内，不破坏品牌色板）**：在 `prefers-color-scheme: dark` 内单独覆盖卡片与列表边界 token：
  - 将暗色卡片 `--card` 适度提亮为 `#16314f`（当前 `--tint` 色值）或在暗色下统一把 `.card, .browse-block` 的 `border` 四边设为 `1px solid #35577d` 并把顶边降为 `border-top: 2px solid #6fa3e6`（或保留品牌黄 `border-top: 3px solid var(--accent)`，让“黄条 + 藏青卡面”取代“刺白粗条”，品牌黄在暗色下本就是强调色且已有 `a.demo` 呼应）。
  - `.repo` 分隔线在暗色下可略提亮至 `#315375`（对比度约 2.6:1，仍克制但能分辨行界）。
  - 保留现有文字色 `#eef3fa` / `#a8b8cf` 和黄底 `a.demo` 不动——它们已经达标，不要为了改边框去动文字对比度。副作用：提亮 `--card` 会同时影响 `--tint` 若共用变量，建议只改 `.card` 背景或新增局部值，避免 hover 态失去层次。

### [P2] [推断风险] [G02, I06, H01] 精选卡片的滚动驱动淡入区间偏长，触屏慢滑时卡片在下半屏长时间处于半透明状态；详情页 CTA 触控区不可见
- **位置与选择器**：`.card`（`animation-timeline: view()`）、`.card-links`（`.card h3 a`、`.card-links a.src`）；`global.css:717-752, 1083-1097`。
- **证据**：Playwright 实测计算样式（`part3b.json` `normalMotionCard`）：`.card` 的 `animationTimeline` 为 `"view()"`、`animationRange` 为 `"entry entry 60%"`，未进入动画区间时 `initialOpacity` 实测为 `"0"`；关键帧 `rise`（`global.css:660-669`）从 `opacity:0; transform:translateY(10px)` 到 `opacity:1`。同时已验证 `prefers-reduced-motion: reduce` 下 `.card` 的 `opacity = 1`、`animationName = none`（[I06] 降级完全到位）。
  - 按 CSS Scroll-driven Animations 的 `entry` 区间定义推算：一张高 275px 的卡片从顶边接触视口底边（`entry 0%`）到其底边接触视口底边（`entry 100%`），总行程等于卡片自身高度（275px）。`entry 60%` 意味着卡片要**向上走进视口 165px（占据屏幕底部约 20% 高度）后才达到 `opacity:1`**；在它刚露出顶边和项目名时，opacity 仍处于很低的半透明状态（0–0.3 区间）。本次未做连续慢滑逐帧录屏，故标为 `推断风险`。
  - 热区可见性（实证几何）：卡片标题链接 `.card h3 a` 与 `Source →` 均被 `min-height:44px` 撑高到 44px，但它们没有背景、没有边框，`Source →` 可见字形高仅约 18px（宽 64px），用户肉眼看到的可点区域和实际触控矩形不一致。
- **为什么这是审美问题**：触屏用户浏览作品集常用的手势是“轻推一下屏幕，停住看下半屏刚露出来的卡片”。在卡片已经露出标题和摘要上半部时仍半透明，会让纸白卡片看起来像没加载完或蒙着一层雾（尤其在暗色模式下，半透明卡片叠在 `#102948` 背景上字色发灰）。而一旦触控热区大于可见图形，点在标题下方空白处也会触发跳转，破坏用户对界面物理边界的直觉（H01 的正确本意是“看得见的按钮要好点”，不是“看不见的地方也能点”）。
- **修复建议（0 JS 约束内）**：将 `global.css:749` 的 `.card` `animation-range` 从 `entry 0% entry 60%` 缩短为 **`entry 0% entry 25%`**（或 `entry 5% entry 30%`）——卡片顶边进入视口 25%（约 65px）时即达到完全不透明，既保留“升起淡入”的设计语言，又避免用户阅读卡片时它还在雾化；`.idx`、`.card-num` 可维持原区间。风险极低，纯 CSS 数值调整，`prefers-reduced-motion` 逻辑不受影响。对 `Source →` 可增加浅底色 `--tint` 或细边框使其与 44px 触控盒轮廓一致（但注意反方辩护第 1 条：不要做成和 `Live demo` 一样重的实心按钮）。

---

## 4. 反方辩护：哪些批评是「矫情」或不应改的

1. **「精选卡片里 `Live demo →` 和 `Source →` 像两根粗笨的黑条/药丸，毁了精致感」——前提与实测不符，不该按这个方向改。**
   实测 `en-home-mobile-selected-natural.png` 与几何数据：卡片底部只有**一颗**藏青实心按钮 `Live demo →`（109.8×44px，`#102948`，圆角 4px），旁边的 `Source →` 是**完全透明背景、1px 蓝色下划线的纯文本链接**（64×44px，`global.css:90-97` vs `456-465`），两者水平间距 20px。这是标准的“主行动实心 CTA + 次行动文本链接”层级，一实一虚非常清楚，根本不存在两根黑条。若为了消灭“黑条”把 `Live demo` 改成描边胶囊，或者把 `Source` 也加重成胶囊，只会毁掉目前还算干净的主次对比。真正该微调的只是 `Source` 的触控可见性或 `Live demo` 对内部详情页入口的压制，不是砸掉这对按钮关系。
2. **「按 H01 规则，全站凡是高度不到 44px 的链接/标签都该判 P0 热区太小」——公理误伤，必须区分控件与内联文本。**
   WCAG 2.2 AA 的目标尺寸硬指标是 24×24px（2.5.8），且明确豁免段落内文字链接；44×44px 是 AAA（2.5.5）与 HIG 针对**独立控件**的建议。本站独立控件的盒高实测已全部达到 44px（`.site-nav a`、`.lang-switch`、`.browse-list a`、`.card-links a`、`.pn a` 均 h=44px，`.browse-list` 相邻垂直净距还有 15.3px），这部分补丁是有效的，不该被骂“按钮太小”。反过来，像 `.evidence-src` 这种句内文字链接被强撑到 44px 反而伤了行距（已列 P2），`.topics .pill`（25.5px 高）根本不是交互控件、不该用 H01 批它热区小——该批的是它长得像按钮却不能点（G02 可供性问题，而非热区尺寸问题）。
3. **「顶栏 140px 太大，赶紧改成 sticky 吸顶导航方便随时跳转」——前半句对，后半句会让移动端更糟。**
   实测 `.site-header` 的 `position` 为 **`static`**（非 fixed/sticky）。这意味着那 140.4px 顶栏只在页面最顶部出现一次，用户向下滑动浏览 22 个项目时它早已滚出屏幕，**不会全程侵占视口**。如果为了“移动端方便切换页面”把它改成吸顶，不仅会把 140px（窄屏甚至 192px）变成**每一屏都被扣掉的常驻成本**，还会挡住锚点跳转与滚动内容。因此顶栏该做的是压缩首屏初次占高、消除 320/360px 孤儿折行，**绝不应该顺手改成吸顶**。
4. **「`metrics.json` 里一堆卡片 `opacity: 0`，说明移动端精选卡片全是透明空白/内容缺失；`prefers-reduced-motion` 也没做好」——测试时序误读，且 reduced-motion 实测满分。**
   BRIEF 已说明 `metrics.json` 是在 `scrollY=0` 时采集的，未进入视口的卡片命中 `view()` 动画起点 `opacity:0` 是预期初始态，不是内容缺失（`en-home-mobile-selected-natural.png` 中滚动停稳后卡片 01–03 均完整清晰呈现）。我用 Playwright 实测 `prefers-reduced-motion: reduce` 下 `.card` 的 `opacity` 为 `"1"`、`animationName` 为 `"none"`、根元素 `scrollBehavior` 为 `"auto"`，视图过渡也在 `global.css:770-772` 关闭，完全符合 WCAG 2.3.3 与 [I06]。这套零 JS 的动效降级体系应当完整保留，只需按 P2 建议把 `entry 60%` 区间缩短即可。
5. **「详情页 `.facts` 在移动端第二行跨满整行、T 形分割线很难看，必须改回三列或整齐两列」——矫枉过正，现有处理是合理取舍。**
   `.facts` 在数据只有 3 项（状态、语言、最近提交）时，移动端改 2 列并让第 3 项跨满整行（`grid-column: 1 / -1`）清掉多余左缩进与竖线（`global.css:1142-1147`），避免了“第二行右侧留一个带竖线边框的空格子”或“半截竖线悬在半空”的典型网格残次。实测 390px 与 320px 下 `dd`（含 `JavaScript`、`2026-12-24`）均无折行溢出。它在语言缺失时（只有 2 个 `div`）还能自然落回标准两列，逻辑自洽。不该为了“三列对称”在 320px 窄屏硬塞三列（那样每列只有约 93px，日期必折行）。

---

## 5. 如果只能改 3 件事（按投入产出比排序）

1. **移动端取消 `.stats` 三行竖排（恢复 3 列紧凑横排）并合并冗余 `.tagline2`、收紧 `.hero` 间距**：只改 `global.css` 里 `≤640px` 的 3 处数值（`.stats` 改 `repeat(3,minmax(0,1fr))`、`.stats dd` 降到约 28px 防 `2022` 折行、隐藏重复的 `.tagline2` 行），0 JS、不改 DOM，即可从首屏省下约 **260–280px** 高度，把第一张项目卡片顶边从 y=1013 拉进 390×844 首屏之内，直接治愈“首屏全是自我介绍和数字、没有作品”的最大硬伤。
2. **重排 `.repo` 移动端结构并修复基线错位**：在 `index.astro` / `zh/index.astro` 中把 `.repo-actions` 移到 `.repo-sum` 之后（0 JS 的模板顺序调整），恢复 `.repo-head` 的 `align-items: baseline` 并去掉 `.repo-name` 的 44px `inline-flex` 占位（改用伪元素扩热区），`.repo` 行 padding 收到 `0.7rem`、链接去键帽粗框，再把 13 条 archived 包进原生 `<details><summary>已归档项目（13）</summary>…`（评估默认收起对可见性的取舍后选用）：一次解决 -8.5px 基线歪斜、按钮夹心割裂标题与摘要、以及 4252px（5 屏）列表疲劳三大问题，预计列表段长度压缩 50% 以上。
3. **收敛顶栏与伪筛选、补上窄屏弹性兜底**：移动端让 `.lang-switch` 紧跟品牌右侧（`margin-left:0.75rem; margin-right:auto`）、字号字体统一为 mono 并缩小视觉框（用伪元素保 44px 热区），`.site-nav` 通过 12px 字号与去 `↗` 冗余后缀实现 **320–430px 全档位单行且间距 ≥8px**（消除 375px 4.5px 拥挤、320/360px 孤儿第三行以及 320×568 红线 A 的 33.87% 超标）；同时给 `/browse/` 子页 `h1` 降字号、把 24 个假按钮 `.pill` 改成真锚点 `<a>` 或去边框统计文字，并补上 `.elsewhere a` 等 mono 文本的 `overflow-wrap:anywhere` 与 `.facts div` 固定 px 横向内边距，堵住 150% rem 与文本间距下的横向溢出。
