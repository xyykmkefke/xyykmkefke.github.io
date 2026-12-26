# 多视角独立审美审视 · 动效、微交互与状态反馈（motion）

## 1. 视角与审查范围声明

**独立视角与隔离声明**：本报告由「动效、微交互与状态反馈审美批评家」（代号 `motion`）视角独立产出。审查过程中严格遵守隔离规则：仅读取共享简报 `BRIEF.md`、`ui-commercial-critic/SKILL.md` 规则条文、站点样式源码 `src/styles/global.css` 以及本视角自产草稿与实测数据；**从未读取**上一轮单人旧报告《审美审查-ui-commercial-critic-2026-12-26.md》，也**从未读取**本目录下其他视角（01/03/04/06 等）的任何报告。审查对象为 `xyykmkefke.github.io`（`HEAD = e0b320b`，v0.5.11，本地服务 `http://127.0.0.1:8766`），遵守 0 可执行 JS、自托管字体、品牌色板与双语静态站四项既定工程边界。

**实测与成文过程（诚实说明）**：
- **全部浏览器实测与截图采集均由 `motion` 子代理本人在中断前完成**：本人在 Microsoft Edge（Chromium 内核，支持 `animation-timeline: view()` 与跨文档 View Transitions，`hasViewTimelineSupport: true`）上用 Playwright 跑了完整实测，落盘了 **9 份实测结果 JSON** 与 **94 张自产过程截图**。本报告核心引用其中 8 份主要 JSON：`scroll-results.json`、`scroll2-results.json`、`vt-results.json`、`vt-freeze.json`、`extra1-results.json`、`extra2-hover.json`、`hover3.json`、`extra4-results.json`（均位于 `C:\Users\ASUS\Desktop\project\ui-commercial-critic\audit-io\multi-critic\tmp-motion\`）。本人还在审查当日（2026-12-26）核对了 Mozilla 官方 `mdn/browser-compat-data` 仓库中 `animation-timeline` 与 `@view-transition` 的浏览器支持版本。
- **超时中断与收尾整理**：本人最后一次批量截图落盘后进程未按时退出触发超时（5 张冻结/测试截图已写入磁盘，另有首轮 `extra2` 悬停测试因鼠标落点选在父卡中心未命中子链接且超时，后已由 `hover3.json` 补测修正），未来得及亲自撰写报告。**本报告由收尾代理依据本人 70,447 字符的分析与目视笔记（`tmp-motion-thinking-notes.md`）、上述实测 JSON 原始数值及 `global.css` 行号核对整理成文。收尾阶段未重新启动浏览器、未运行任何 Node/Playwright 探针、未调用 `inspect_images`**；文中截图的画面现象均如实引自本人草稿中已完成的目视观察记录，以及与 JSON 同步记录的 `file` 字段和实测数值。本报告未做 `PerformanceObserver('longtask')` 长任务专项压测汇总（JSON 中无 `longTasks` 字段），相关处明确标注为证据缺口，不编造数据。

**主要实测项与查看/引用的关键截图文件**：
1. **滚动驱动与 `view()` 轨迹审计**（`scroll-results.json`、`scroll2-results.json`）：EN/ZH × 桌面 1440×900 / 移动 390×844 的几何与 `entry0Y`/`entry60Y`/`rangePx` 扫描、初始加载进度、滚轮上下双向回滚追踪、`Selected work` 自然滚动落点复现、`#all` 平滑滚动与锚点直跳、卡片半透明关键帧定位、`/browse/` 动画清单。关键截图（位于 `tmp-motion\shots\`，另含共享目录 `shots\` 中的文件）：
   - `en-desktop-initial-settled-normal.png`、`zh-desktop-initial-settled-normal.png`、`en-mobile-initial-settled-normal.png`（初始加载静置态，非过渡中帧）；
   - 共享底图 `en-home-desktop-top.png`、`en-home-mobile-top.png`、`en-home-desktop-selected-natural.png`、`zh-home-desktop-selected-natural.png`（位于 `audit-io\multi-critic\shots\`）；
   - `en-ghost-card-0.2.png`、`en-ghost-card-0.4.png`、`en-ghost-card-0.6.png`、`zh-ghost-card-0.2.png`；
   - `en-desktop-card3-ghost-0.15.png`、`en-desktop-card3-ghost-0.35.png`、`en-desktop-card3-ghost-0.55.png`、`zh-desktop-card3-ghost-0.35.png`；
   - `en-mobile-card1-ghost-0.15.png`、`en-mobile-card1-ghost-0.35.png`、`zh-mobile-card1-ghost-0.15.png`；
   - `en-desktop-selected-natural-repro.png`、`zh-desktop-selected-natural-repro.png`、`en-mobile-selected-natural-repro.png`；
   - `en-jump-all-0ms.png`、`en-jump-all-60ms.png`、`en-jump-all-200ms.png`、`zh-jump-all-0ms.png`。
2. **冷启动时间轴与 CLS**（`extra4-results.json` 的 `coldFrames` / `coldFinal`）：截图 `cold-en-home-50ms.png`、`cold-en-home-150ms.png`、`cold-en-home-300ms.png`、`cold-en-home-500ms.png`、`cold-en-home-800ms.png`、`cold-en-home-1100ms.png`。
3. **跨文档 View Transitions 逐帧冻结与实走导航**（`vt-results.json`、`vt-freeze.json`）：通过 `pagereveal` + `viewTransition.ready` 暂停全部伪元素动画，按 p=0 / 0.25 / 0.5 / 0.75 冻结采样，并做真实点击导航。关键截图：`vt-freeze-home-about-freeze-0pct.png` / `-25pct.png` / `-50pct.png` / `-75pct.png`、`vt-freeze-home-detail-freeze-0pct.png` / `-25pct.png` / `-50pct.png` / `-75pct.png`、`vt-freeze-home-zh-freeze-25pct.png`、`vt-home-to-about-t50ms.png`、`vt-about-to-home-t50ms.png`、`vt-about-to-home-t100ms.png`、`vt-about-to-home-t160ms.png`、`vt-home-to-detail-t60ms.png`、`vt-lang-switch-t60ms.png`、`about-to-home-hash-selected.png`。
4. **Hover 微交互与过渡属性审计**（`extra1-results.json`、`extra2-hover.json`、`hover3.json`）：对 `.card`、`.card h3 a`、`a.demo`、`a.card-src`、`.site-nav a`、`.lang-switch`、`.repo`、`.elsewhere` 按钮在 hover 后 16–400ms 逐帧读取 `rect`、`background-color`、`border-top-color`、`color`、`text-decoration-color`、`text-decoration-thickness`，并全量扫描计算样式中的非零 `transition` 属性。截图：`hover-card-settled.png`、`hover-demo-btn-settled.png`、`hover-nav-a-settled.png`、`hover2-card-h3-a.png`、`hover2-demo-btn.png`、`hover2-card-src.png`、`hover2-repo-row.png`、`hover2-elsewhere-btn.png`。
5. **键盘焦点 `:focus-visible`**（`extra1-results.json`）：桌面与移动端各连续 Tab 10 次，记录焦点矩形、`outline`、`outline-offset`、下划线样式、视口边缘裁切与命中测试，并对 `a.demo` 单独采样。截图：`focus-desktop-tab1.png`、`focus-desktop-tab4.png`、`focus-desktop-tab6.png`、`focus-desktop-demo.png`、`focus-mobile-tab1.png`、`focus-mobile-tab4.png`、`focus-mobile-demo.png`。
6. **`prefers-reduced-motion` 降级验证**（`extra4-results.json` 的 `rm`、`vt-results.json` 的 `vtReducedMotion`）：模拟 `reduce` 后在页面顶部/中部/底部检查动画数、过渡数、`opacity≠1` 元素数、`scroll-behavior` 及跨页 `pagereveal` 是否携带 `viewTransition`。截图：`reduced-motion-bottom.png`，以及共享目录下 22 张 `*-settled-full.png` 静态底图。

---

## 2. 总体审美判决

**本视角美学完成度评分：5.5 / 10**

**总评（毫不客气版）**：
这是一套底子干净、却被滚动驱动参数亲手拖垮的作品集动效。它的 hover 反馈、键盘焦点和 `prefers-reduced-motion` 降级做得相当规矩——零布局抖动、焦点清晰、降级彻底，看得出作者懂工程纪律。但核心滚动编排把「按时间播放的设计意图」错植进了「按滚动像素硬绑定的 `view()` 时间轴」：桌面首屏底部的两张卡片在 `scrollY = 0` 时永久冻在 **32.8% 不透明度**（中文首屏冻在 **61.6%**）的半成品鬼影状态，用户不滚动它就一辈子不播完。注释里标榜的 Studio Feixen「双轴落位盖章」既没有 `rotate` 也没有回弹过冲，子徽章的横向滑入区间只有 **12.87px**——不足一格滚轮行程的九分之一——只剩子块提前横跳、父卡慢爬的双轴相位脱节。跨页 View Transitions 更把 `h1` 单独拎到 `root` 快照之上叠加位移，再叠上新页面自己的延迟淡入，造出三重残影、眉标撞标题和落地后半秒正文空白。它现在不像瑞士网格的精密机械，更像一台行程开关没调好、停在半路还反复复位的幻灯机。

**四条架构红线 A / B / C / D 逐条判定**（判据严格依据 `SKILL.md:42-45` 铁律一原文）：

| 红线 | 本视角判定 | 证据与理由 |
| --- | --- | --- |
| **A · 首屏失衡**（同一导航项内部文字折行，或导航+控制区高度占移动视口 > 30%） | **未命中** | `scroll2-results.json` 的 `en-mobile_nav` 与 `zh-mobile_nav`（390×844）：`headerH = 140.4px`，`percentVp = 16.63%`（远低于 30%）；`.site-nav` 5 个链接 `distinctTops = 1`（5 个链接整体处于同一行；顶部 header 整体换成两行布局不等于同一导航项内部折行），每个链接 `clientRects = 1`、`rangeLines = 1`（内部行数均为 1，无一折成多行），`horizontalOverflow = false`。截图 `en-home-mobile-top.png` 可佐证。注：JSON 中 `navTop` 为负值（-64.6 / -38.6）是脚本采样时页面已向下滚动的视口坐标，不影响 `rangeLines` 与 `headerH` 判定。 |
| **B · 动线与空间撕裂**（卡片内强关联信息被拆散，或移动端横向溢出） | **未命中**（但存在动态相位撕裂，记 P1） | EN/ZH 移动端 `horizontalOverflow` 均为 `false`（`en-mobile_nav` / `zh-mobile_nav`），卡片标题、编号、正文、链接按钮的静态盒模型关系未被拆散。本视角发现的 `.card` 与 `.card-num` 动画进度不同步属于「运动时间轴相位撕裂」而非 DOM 空间撕裂，归入下方 P1 缺陷，不升格红线。 |
| **C · 控件平铺**（>5 个筛选下拉框或状态按钮未经收敛直接平铺） | **未命中** | 本站首页与内页均无筛选下拉组或 >5 个平铺状态按钮（22 条 `.repo` 是项目列表行而非筛选按钮）。本视角审计的交互选择器均为内容链接与卡片容器，无控件平铺问题。 |
| **D · 运行时缺陷**（IndexedDB 冷启动空态闪烁、Hash 路由丢失筛选/滚动位置、万级数据全量挂载 `longTasks.max > 50ms`） | **未命中（严格按原文判据），但冷启动存在高严重度「纯 CSS 半完成冻结」缺陷，已列 P0** | **① 冷启动空窗/空白核查（`extra4-results.json` `coldFrames` + `coldFinal`）**：本站无 IndexedDB，不存在数据库空态闪烁。`FCP = 124ms`、`DOMContentLoaded = 10.4ms`、`load = 16.6ms`、累计 `CLS = 0.00477`（仅 `t=75.8ms` 一次 0.00477 位移，远低于 0.1 阈值）。`coldFrames` 实测（`targetMs → actualMs`）：`eyebrow` opacity 在 144/196/337/538/848ms 依次为 `0.633 → 0.806 → 0.973 → 1 → 1`；`.hero-copy` 为 `0.087 → 0.427 → 0.879 → 0.996 → 1`（延迟 0.08s）；**`.stats` 为 `0 → 0 → 0.678 → 0.98 → 1`（延迟 0.16s，前 196ms 内完全不可见，截图 `cold-en-home-50ms.png`、`cold-en-home-150ms.png` 中指标区确实空白，337ms 才过半）**；而 **`card1.op` 从 144ms 到 1135ms 全部 6 帧恒为 `0.328`**（`tf` 恒为 `translateY(6.72374px)`，截图 `cold-en-home-800ms.png`、`cold-en-home-1100ms.png` 依旧如此），永不随时间自愈！结论：hero 区有约 0.3–0.5s 的短暂入场空窗（848ms 后全稳，故不算永久空白故障），但底部卡片存在「不滚动就无限期冻结在 32.8% 半透明」的类故障观感，属 P0 可读性问题。**② Hash/锚点位置核查**：`vt-results.json` `aboutToHomeHash` 从 `/about/` 点击跳 `/#selected`，`pagereveal` 后落点 `y = 625`、`selTop = 79.9px`（精确吻合 `scroll-padding-top: 5rem` = 80px，`global.css:79`）、`cardOps = [1,1,1,1,1]`，未丢滚动位置（截图 `about-to-home-hash-selected.png`）。**③ 长任务核查**：JSON 未落盘 `longTasks` 统计（证据缺口），但全站为纯静态 HTML、主页 `.repo` 仅 22 行且未挂任何动画，无万级 DOM 挂载场景。综上，红线 D 字面判据不触发【架构级推翻重做】；上述缺陷全部可用局部 CSS 外科精修解决。 |

---

## 3. 分级缺陷清单（按 P0 > P1 > P2 排序）

### [P0] [实证确认] [N01, A05, H04] `.card` 整卡 `opacity: 0→1` 绑定 `view()` `entry 0% entry 60%`：首屏卡片永久冻结在 32.8%（中文 61.6%）鬼影态，停顿阅读与向上回滚时在底缘反复消隐至 0

- **位置与选择器**：英文首页 `/` 与中文首页 `/zh/` 的精选作品卡 `article.card`（以及共用该规则的 `.section h2`），样式位于 `src/styles/global.css:727-730`（`animation: rise 0.45s linear both`）与 `global.css:742-750`（`@supports (animation-timeline: view())` 内给 `.section h2, .card, .idx, .card-num` 设置 `animation-timeline: view()`、`animation-range: entry 0% entry 60%`）。`html { scroll-behavior: smooth }`（`global.css:78`）影响平滑滚动过程中的时间轴轨迹。首页实测共 **20 个动画元素**：4 个时间轴 hero 动画（`.eyebrow`、`.hero-copy`、`.stats`、`.hero .eyebrow span:last-child`）+ **16 个 `view()` 元素**（3 个 `h2`、3 个 `.idx`、5 个 `.card`、5 个 `.card-num`）。`/browse/` 仅 6 个 `view()` 元素（3 `h2` + 3 `.idx`）。**特别澄清**：22 条 `.repo` 列表行**完全没有挂任何动画**（`tl: "auto"`、`initOp: 1`、`initTf: "none"`），并非「22 个列表行同时挂 `view()`」。
- **证据**：
  1. **区间几何模型（经实测数值反推验证）**：`view()` 默认 `view(block)` 下，`entry 0%` 发生在元素**布局顶边**抵达视口底边时（对应 `scrollY = docLayoutTop - vpH`），`entry 60%` 发生在顶边进入视口 `0.6 × 元素高度` 时。**因此区间像素长度是 `0.6 × 元素自身高度`，而不是视口高度的 60%**。由于 `rise` 为 `linear`（`global.css:729`），在区间内严格有 `opacity = p`、`translateY = 10 × (1-p)` px。实测数据精确吻合：如 `zh-mobile` 目标 0.35 鬼影帧 `op = 0.416` 时 `translateY ≈ 5.84px`（草稿记录 `op=0.218` 对应 `ty=7.82276px`，`10×(1-0.218)=7.82` 完全吻合）。
  2. **首屏初始加载即冻结（`scroll-results.json` `en_inventory` / `zh_inventory`、`scroll2-results.json` `*_geom`）**：
     - 桌面 EN（1440×900）：`h2`（"01 Selected work"）`docTop = 768.92px < 900px`，**首屏加载时它已经完整处在视口内**！其 `entry0Y = -131.08`、`entry60Y = -91.01` 均为不可达的负滚动坐标，故 `h2.initOp = 1`、`.idx.initOp = 1`（永不播放任何入场动画）。而第 1、2 张卡 `docTop = 862.43`（h = 225.11），`entry0Y = -37.57`、`entry60Y = +97.49`、`rangePx = 135.07`，在 `scrollY = 0` 时实测 **`card.op = 0.327626`（约 0.328）**、`transform = translateY(6.72374px)`。用户若不向下滚动 **97.5px**，这两张卡就永远停在 32.8% 透明度。
     - 桌面 ZH（`/zh/`）：中文 hero 更紧凑，卡片 `docTop = 820.54`（`zh_h2EntryScan` 显示初始 `card.op = 0.616381`、`ty = 3.83619px`），初始即冻在 **61.6%** 透明度，需滚动至 `y ≈ 55.6px` 才到 1。
     - 移动端（390×844）：`h2` `docTop = 950.3`（EN）/ `924.31`（ZH）在视口外，`initOp = 0`，首屏无初始鬼影卡；但 `h2` 的 `rangePx` 仅 **31.63px**（桌面 `40.07px`），一拂过屏就闪完。
     - **文字对比度塌陷**：正常藏青字 `#102948` 在白卡 `#ffffff` 上对比度为 **14.66:1**（对纸白 `#eef3fa` 为 13.15:1）。按 sRGB alpha 合成换算，`opacity = 0.328` 时卡片文字有效色约为 `#b1b9c3`、合成卡底约为 `#f4f7fc`，**有效文字对比度跌至约 1.85:1**（不足正文可读标准 4.5:1 的一半）；`opacity = 0.616` 时约为 4.13:1，仍低于 4.5:1。
     - **冷启动 6 帧实证与截图**：`extra4-results.json` `coldFrames` 在 `actualMs` = 144 / 196 / 337 / 538 / 848 / 1135ms 六个时间点测得 `card1.op` **恒为 0.328**、`card1.tf` 恒为 `matrix(1,0,0,1,0,6.72374)`。截图 `en-desktop-initial-settled-normal.png` 与 `zh-desktop-initial-settled-normal.png`（均静置等待 600ms 以上后拍摄，绝非动画中途帧）显示：上方粗体标题 "01 Selected work" /「01 精选作品」100% 实黑，下方两张卡片整体发白灰淡、像骨架屏没加载完。共享底图 `en-home-desktop-top.png` 同样可见底缘两张淡卡。
  3. **回滚与二次入场（`scroll2-results.json` `*_reversibility.wheelUpTrace`、`scroll-results.json` `*_reverseAndExit`）——精确回答「回滚后 opacity 是否回到 0」**：
     - **会退回 0 的条件**：`view()` 是纯双向 scrub（擦除）时间轴，`both` 填充只在「超过 `entry 60%` 之后」保持终态 `opacity: 1`，而在 `[entry 0%, entry 60%]` 区间内，进度随滚动位置增减实时正放/倒放。实测桌面 EN 滚轮轨迹：向下滚时 `y` 从 187→277，卡片 `cardTop` 从 919.8 升到 824.4，`op` 依次 `0 → 0.001 → 0.069 → 0.17 → 0.27 → 0.405 → 0.54`；紧接着**向上回滚**，`y` 从 277→247→227→207→192，测得 `op` 倒退回 `0.338 → 0.203 → 0.069 → 0`（`cardTop` 回到 899.1 → 914.8，卡片顶边仅露出底缘十几像素时完全变透明）。中文移动端同样实测：下行 `0 → 0.066 → 0.165 → 0.264 → 0.396 → 0.528`，上行回滚 `0.33 → 0.198 → 0.066 → 0`。
     - **不会消失的区域**：一旦卡片越过 `entry 60%`（即卡片顶边高于视口底部往上 `0.6H` 的位置，桌面约 `900 - 135 = 765px` 一线以上），继续向上或向下滚动，只要它不再掉回底部那条约 135–149px（移动端 151–165px）的入场带，`both` 填充就保持 `opacity = 1`。实测 `opacityWhenScrolledAboveCards = [1,1,1,1,1]`（回滚到卡片上方远处）、页面底部 `bottomState.cardsOpacity = [1,1,1,1,1]`（`y = 3004`）。
     - **真实体验后果**：① 用户用鼠标滚轮往下滚半格（约 40–60px）就松手开始读卡片，若此时卡片顶边停在视口底部 `0.6H` 带内，卡片会**无限期保持 opacity 0.2–0.5 的半透明鬼影**（无时间轴补完机制）；② 非线性对照阅读时（往下看过项目 C，又往上滚回项目 A 查看，再往下滚回项目 C），下方的卡片每次退到屏幕底缘入场带都会重新「溶解」回 `opacity: 0`，下次往下滚又重演一遍淡入——像一块反复拉合的半透明窗帘。
  4. **鬼影关键帧与自然阅读位截图核对（`cardGhosts` / `selectedNaturalState`）**：
     - 鬼影帧实测（`getComputedStyle` 值）：桌面 `en-desktop-card3-ghost-0.15.png`（目标 0.15，`y=229`，实测卡 `op=0.217`、`cardTop=875.6`、`ty=7.83px`）、`en-desktop-card3-ghost-0.55.png`（`y=289`，`op=0.62`）；移动端 `en-mobile-card1-ghost-0.15.png`（`op=0.212`，`cardTop=816.9`）、`zh-mobile-card1-ghost-0.15.png`（`op=0.218`，`ty=7.82px`）。笔记目视记录 `en-desktop-card3-ghost-0.35.png` 中底缘 03/04/05 卡及编号呈明显灰淡半透明。注意：JSON 里的 `cnumOp`（如 `0.995` / `1`）是 `.card-num` **自身的** computed `opacity`，屏幕上徽章的最终像素不透明度是 **父卡 opacity × 子元素自身 opacity 连乘**（约 `0.22 × 1 = 0.22`），并非徽章独立以 100% 浓度浮在 22% 的卡片上。
     - 自然阅读位与锚点落点（为公平起见，证明阅读主区不残影）：当 `Selected work` 标题滚到视口顶部下 24px 时（`en-desktop_selectedNaturalState`），5 张卡 `op` 全为 `1`（前两张 top=110.7，后三张 top=351.8），截图 `en-desktop-selected-natural-repro.png`、共享 `en-home-desktop-selected-natural.png` 均为全实色。移动端 `en-mobile_selectedNaturalState` 前 3 张卡（top 87 / 377.7 / 645.9）`op=1`，第 4、5 张（top 924 / 1214.7 > 视口高 844）在视口外故 `op=0`——**这正是共享 `*-full.png` 长截图下半部空白的原因，属视口外时间轴状态，不是内容缺失或阅读区遮挡**。锚点跳转 `#all`（`en-jump-all-0ms.png` / `60ms` / `200ms`）在 0/60/200ms 测得 `allH2=1, idx=1, repo0=1, y=1264`，落点处完全无残影。
     - **但平滑滚动过程把 h2 动画浪费在底缘**：`en_anchorSmoothScroll` 追踪点击 `#all` 平滑滚动（`scroll-behavior: smooth`）全程：`y=0 (h2Top=1418.5, op=0)` → `y=197 (h2Top=1221.5, op=0)` → `y=593 (h2Top=815.5, op=1)` → 最终 `y=1264 (h2Top=144.5, op=1)`。`h2` 仅在探入视口最底部约 40px 区间（`h2Top` 从约 860px 升到 820px）内完成 0→1，**在平滑滚动行程的前段一闪而过，随后还有约 670px 的滚动行程它早已是 `opacity: 1`**，用户根本感知不到标题的「滚动入场编排」。
- **为什么这是审美问题**：格式塔的「共同命运（common fate）」与「完整性」原则要求：同一组块内的标题、边框、编号、正文应当作为同一个完整物体被感知，而明度/透明度是用户对「已就绪 vs 未加载」的第一直觉编码（`[N01]` 状态可见性）。把整卡 `opacity` 交给 `view()`，等于让「页面加载状态」受制于用户手指停在哪一格像素：用户停下来想读，界面却举着一张 32.8% 浓度的「未加载完成」牌子给他看；往回翻查资料，下方的卡片又当面「融化」消失。此外，`global.css:729` 写的 `0.45s linear` 在 `view()` 生效后是**死参数**——CSS 规范规定非 `auto` 的 `animation-timeline` 下动画进度由 `animation-range` 决定，`animation-duration` 不再控制时间长度（`en_inventory.summary` 虽在 computed `dur` 读到 `"0.45s"`，但 `range` 为 `"entry entry 60%"`，实际由 135px 滚动距离决定快慢），作者对节奏的预设根本没有生效。
- **修复建议（0 JS 约束内）**：
  1. **根治方案（强烈推荐）**：将 `.card`（建议连同 `.section h2`）从 `global.css:744-747` 的 `view()` 选择器列表中删掉，**不让正文卡片和标题的 `opacity` 随滚动 scrub**。最稳妥的做法是让 `.card` 默认无入场动画、恒为 `opacity: 1`（纯编辑排版的笃定感最强）；若仍想保留一点点「升入」体感，可为 `.card` 单独写一个**只动 `transform`、不动 `opacity`** 的 `@keyframes card-drift { from { transform: translateY(10px) } to { transform: none } }` 配合 `view()`。这样无论停在哪个滚动位置、首屏加载还是回滚，文字永远是 100% 黑度（14.66:1），只可能有最多 10px 的纵向位置差。
  2. **不要天真地以为「删掉 `view()`、保留 `global.css:727-729` 的 `0.45s` 时间轴 `rise`」能保留滚动入场**：在 0 JS 下没有 `IntersectionObserver` 一次性触发器，退回纯时间轴 `rise` 意味着页面加载后 0.45s 内所有卡片（包括视口外第 2、3 屏）都在用户看不见的地方播完动画，用户往下滚时看到的全是静态终态。这是 0 JS 的物理边界，必须接受（要么静态清晰，要么接受 `view()` 双向 scrub 位移，**唯独不能要 scrub 文字透明度**）。
  3. 若坚持保留卡片滚动淡入，最低限度也应把 `entry 0% entry 60%` 改成更短的底缘区间（如 `entry 0% entry 30%`）并给初始视口内卡片兜底，但这**无法解决「滚一半松手就冻在中间透明度」的根本缺陷**，不建议作为正文卡片的方案。
  4. **副作用评估**：去掉 `.card` 的透明度渐变后，页面少了一层「渐次浮现」的装饰性氛围，全页拼接截图（`*-full.png`）将第一次变得完整可读；若保留 `translateY` 位移，位移量在文档流内 transform 实现、不撑高盒模型，CLS 仍为 0，也不会产生横向溢出或遮挡焦点环（无 `overflow: hidden`）。

### [P1] [实证确认] [N04, G02, A05] 父子双 `view()` 时间轴相位脱节：`.card-num`（12.87px）与 `.idx`（15.85px）不足一格滚轮的 1/9 就「弹」完，`stamp` 无旋转无回弹、名不副实

- **位置与选择器**：`.section h2` 内的 `.idx` 编号块与 `article.card` 内的 `.card-num` 编号块，对应 `@keyframes stamp`（`global.css:671-680`）、`.idx, .card-num` 时间轴规则（`global.css:732-735`）与 `view()` 覆盖规则（`global.css:746-749`）。另有仅用于 hero 的 `@keyframes stamp-right`（`global.css:682-691`，作用于 `.hero .eyebrow span:last-child`，`global.css:736-738`）。`global.css:731` 注释原文：`/* Studio Feixen 式双轴落位：标题/卡片纵向升入，黄块与编号横向盖章 */`。
- **证据**：
  1. **「盖章旋转」核查——源码与产物均无 `rotate`、无回弹**：本人对 `src/` 与构建产物 `dist/` CSS 全文检索，`rotate(` 命中 **0 次**，也不存在任何 `scale()` 冲击或弹性关键帧。`stamp`（`global.css:671-680`）只有 `from { opacity: 0; transform: translateX(-12px) }` 到 `to { opacity: 1; transform: none }`；`stamp-right` 只有 `translateX(10px) → none`（`682-691`）。缓动函数 `cubic-bezier(0.22, 1, 0.36, 1)` 的控制点纵坐标为 `1` 和 `0.36`（均 ≤ 1），是单调递增的 ease-out 曲线，**没有任何过冲（overshoot）或回弹**。悬停状态下也完全没有调用 `stamp`（hover 实测 `transform` 恒为 `none` / 矩阵平移 0）。因此，「旋转盖章角度歪斜与瑞士网格冲突」这一假设在实证上**不成立**——真正的问题是命名与体感的严重脱节，以及下面的区间错配。
  2. **父子区间量级差 10.5 倍（`scroll2-results.json` `en-desktop_geom` / `en-mobile_geom`）**：
     - `.card`（第 1–2 张 h = 225.11px，`rangePx = 135.07px`；第 3–5 张 h = 247.67px，`rangePx = 148.6px`；移动端卡 h = 252.14–274.7px，`rangePx = 151.28–164.82px`）。
     - `.card-num`（h = 21.45px）的 `rangePx` **恒为 12.87px**！而且它位于父卡顶边下方约 23px 处（如卡 3 `docTop = 1106.81`，`card-num03` `docTop = 1129.81`；`entry0Y` 分别为 `206.81` 与 `229.81`）。
     - 这意味着：当 `.card-num` 自己刚进入视口底边（`cardTop` 约在视口底往上 23px 处）开始它的横向 `-12px → 0` 动画时，父卡 `.card` 的透明度才爬到 `23 / 148.6 ≈ 15.5%`；随后 `.card-num` 只用 **12.87px** 的滚动行程就完成全部横向位移与自身 `opacity: 0→1`，此时父卡透明度仅从 ~15.5% 升到 ~24%；接下来长达 **120–152px** 的滚动里，编号块横向早已「定死」不动，只被动地跟着半透明父卡继续上浮、变淡。
     - 同样地，`.section h2`（桌面 h = 66.78px）`rangePx = 40.07px`，而子元素 `.idx`（h = 26.42px）`rangePx = 15.85px`；`.idx` 横滑 12px 的完成行程只有父标题淡入行程的 39.5%。
  3. **相对真实输入设备的速度**：Windows 下 Chromium/Edge 鼠标滚轮默认一格 `wheel deltaY` 为 **120px**（或按行滚动约 100–160px）。`12.87px` 不足一格滚轮的 **1/9**，`15.85px` 约为一格的 1/7.5，甚至不到一行正文的高度。真实用户用滚轮滚动时，`.card-num` 和 `.idx` 的横向位移基本在一帧内跳变（snap/pop）完成，`cubic-bezier(0.22,1,0.36,1)` 精心设计的减速曲线根本没有像素行程可供展开；移动端触控一次惯性滑动往往一帧滚 50–100px，`.idx` 的 15.85px 行程更是只能闪现结果。
  4. **截图佐证**：`en-desktop-card3-ghost-0.35.png`、`en-mobile-card1-ghost-0.15.png`、`zh-mobile-card1-ghost-0.15.png` 可见编号块在整体低透明度的卡片框架内提前结束横向位移、与仍在纵向爬升的卡片文字处在不同的运动状态；首屏桌面由于 `.card-num` 的 `entry0Y/entry60Y`（`-14.57` / `-1.7`）同样在负滚动区，`initOp = 1`（`global.css` 时间轴早已走完），所以首屏鬼影卡里的编号块是横向静止的，更谈不上入场盖章。
- **为什么这是审美问题**：瑞士网格与 Studio Feixen 式排版的「双轴落位」之所以高级，前提是**两个轴向在同一节奏结构里协同收口**——纵轴与横轴在同一拍点落定，产生机械咬合的精密感。而当前实现让编号块在父容器才走了 10%–16% 行程时就提前「交卷」，随后父卡拖着已经很清晰的内部位移终态继续慢吞吞往上爬。观者不会觉得那是精心设计的双轴对位，只会觉得「小组件和大卡片没对齐节拍」，产生一种微妙的装配松散与卡顿感。同时代码注释承诺「盖章」却没有任何压印的重量语言（无角度、无缩放、无短促阻尼行程），属于设计叙事与最终像素表现的落差。
- **修复建议（0 JS 约束内）**：
  1. **最简且最符合瑞士秩序的方案（推荐）**：直接删除 `.idx, .card-num` 的独立 `stamp` 动画（`global.css:732-735`），或在 `view()` 规则（`744-747`）中去掉 `.idx, .card-num`。让编号块与父容器严格共享同一个几何变换与透明度（**同一物体、同一命运**），编号块始终清晰、稳在网格轴线上，只随父卡整体移动。同时把 `global.css:731` 注释改为符合实际行为的描述，删去「盖章」暗示。
  2. **若一定要保留横向滑入且让父子同步**：利用 CSS 命名视图时间轴的作用域规则——在父元素上声明命名时间轴（如在 `.card` 上加 `view-timeline: --card block` 或 `view-timeline-name: --card`），子元素 `.card-num` 写 `animation-timeline: --card`（`.section h2` 声明 `view-timeline-name: --h2`，`.idx` 用 `animation-timeline: --h2`）。**`view()` 匿名函数会把子元素自己的高度当初始化区间基准（所以才只有 12.87px），而引用祖先的命名 `view-timeline` 则按父容器高度计算区间（135–148px）**，后代元素天然在祖先命名时间轴作用域内，0 JS 即可实现严格同相。同时把 `stamp` 的 `from` 里的 `opacity: 0` 去掉、只保留 `translateX(-8px) → none`，避免子元素自身再叠一层透明度衰减。包在现有 `@supports (animation-timeline: view())`（`global.css:742`）内即可安全回退。
  3. **副作用**：方案 1 会失去几乎不可察觉的 12px 横向滑入，但对整体观感零负面损失；方案 2 增加少量 CSS 命名管理成本，且只要父卡还在用 `view()` scrub 位移，就要配合 P0 第 1 条保证父卡文字 `opacity` 恒为 1。

### [P1] [实证确认] [A05, N01, N08] 跨页 View Transitions 三重问题：`page-title` 层级提升引发标题位移撞眉标、位移与透明度插值曲线错配、`plus-lighter` 叠影与新页 `rise` 复合变淡

- **位置与选择器**：全站多页应用（MPA）跨文档导航。涉及 `global.css:693-715`：`@view-transition { navigation: auto }`（693-695）、`.site-header { view-transition-name: site-header }`（696-698）、`.footer { view-transition-name: site-footer }`（699-701）、`h1 { view-transition-name: page-title }`（702-704）、`::view-transition-old(page-title), ::view-transition-new(page-title)`（705-709）、`::view-transition-old/new(site-header, site-footer) { animation: none }`（710-715）；以及 `global.css:717-726` 新页面加载时 `.eyebrow`（0.5s）、`.hero-copy`（0.55s，delay 0.08s）、`.stats`（0.55s，delay 0.16s）的时间轴 `rise` 动画。
- **证据**：
  1. **触发范围实测（`vt-results.json`）**：以下跨文档导航全部真实触发了 View Transition（`pagereveal` 事件记录 `hasVT: true`）：`/` → `/about/`（`homeToAbout`）、`/about/` → `/`（`aboutToHome`）、`/` → `/p/bangumi-anime-library/`（`homeToDetail`）、详情页 `/p/bangumi-anime-library/` → `/zh/p/bangumi-anime-library/` 语言切换（`detailLangSwitch`）、甚至 **`/about/` → `/#selected` 跨页锚点跳转也 `hasVT: true`**（`aboutToHomeHash`，意味着页面一边全屏交叉淡化一边瞬移滚动到 `#selected`）。唯一例外是 `prefers-reduced-motion: reduce` 下 `vtReducedMotion` 的 `hasVT: false`。
  2. **几何基础（`h1HomeBefore` / `aboutH1After` / `homeToDetail`）**：首页与 About 页 `h1` 都是块级大标题（Deckard / About，`x=232, y=181.53, w=976, h=139.83, fontSize=152px`），详情页 `h1`（`bangumi-anime-library`）`top = 134.3`（字号更小、`new(page-title)` 高度仅 `79.4844px`，`vt-freeze.json`）。首页 `.eyebrow` 位于 `y = 120.78, h = 36.75`（占据垂直区间 120.8–157.5px，`coldFrames` 稳态值）。
  3. **`page-title` 悬浮位移与眉标叠撞（`vt-freeze.json` 伪元素实测 + 目视记录）**：`vt_home_detail` 冻结采样显示，`::view-transition-group(page-title)` 的位置 `tf` 从 p=0 的 `matrix(1,0,0,1,232,182)` 变化到 p=0.25 的 `y = 162.391`、p=0.5 的 `y = 143.485`、p=0.75 的 `y = 135.898`（终态约 134.3）。在 p=0.5 时其顶边 `y = 143.49px` **已经侵入首页旧 `.eyebrow` 所在的 120.8–157.5px 区间**。由于带 `view-transition-name` 的元素会被独立分组绘制在 `root` 快照层之上，而 `root` 快照中保留着旧页面的眉标、卡片等其他元素（新页面自己的面包屑 `.crumb` 等非命名元素也在 `new(root)` 里淡入），独立运动的 `page-title` 必然与底层未同步位移的周边文字穿插。本人目视记录 `vt-freeze-home-detail-freeze-25pct.png` 与 `vt-freeze-home-detail-freeze-50pct.png` 出现**严重双重曝光叠影（severe double-exposure / overlapping ghosting）**：`Deckard` 残影与 `bangumi-anime-library` 交错，旧页眉标框直接压在详情页大标题顶缘；`vt-freeze-home-about-freeze-25pct.png` 同样有明显新旧文字叠影。相关截图文件：`vt-freeze-home-detail-freeze-0pct.png` / `-25pct.png` / `-50pct.png` / `-75pct.png`、`vt-freeze-home-about-freeze-25pct.png`、`vt-freeze-home-zh-freeze-25pct.png`。
  4. **`animation-duration` 写错伪元素层级，导致「位移还没到位、字已抢先显形」**：`global.css:705-709` 把 `animation-duration: 0.25s` 和 `animation-timing-function: cubic-bezier(0.22, 1, 0.36, 1)` 写在了 `::view-transition-old(page-title)` / `::view-transition-new(page-title)` 上，**而没有写在负责几何位置与尺寸插值的 `::view-transition-group(page-title)` 上**。`vt-freeze.json` `staticInfo.anims` 实测证实：
     - `group(page-title)` 的动画是 UA 默认 `-ua-view-transition-group-anim-page-title`，`dur = 250ms`，`csAnim` 并未被自定义覆盖；
     - `old/new(page-title)` 应用了自定义 cubic-bezier，透明度衰减/增长极快：p=0.25（`curMs = 62.5ms`）时 `new(page-title).op = 0.764865`、`old(page-title).op = 0.235135`；p=0.5 时 `new.op = 0.961383`、`old.op = 0.0386175`。
     - 对比同一时刻（p=0.25）的位置进度：`group` 顶边从 182 移到 162.39，距终点约 134.3 仅走了 `(182-162.39)/(182-134.3) ≈ 41.1%`！也就是说，**新标题才移动到全程的 41%，它的不透明度就已经到了 76.5%**。结果就是新标题以高浓度「悬停」在半空的目标上方（远离终点近 30px），旧标题却已经淡没——视觉上不是文字平滑落位，而是两个半透明字影在不同高度闪现。同理 `site-header` / `site-footer` 只对 `old/new` 设了 `animation: none`（`global.css:714`），`group(site-footer)` 仍带 UA 250ms 动画（实测 `csTransform: matrix(1,0,0,1,232,3786)`，位于首屏视口 y=0–900 之外的 `y=3786px` 处，给屏外页脚分配独立命名快照与图层纯属无效开销）。
  5. **`plus-lighter` 加色混合放大文字灰雾（实测伪元素 `mix-blend-mode`）**：`vt-freeze.json` 显示 `old/new(root)` 与 `old/new(page-title)` 的 `mix` / `csMixBlend` 均为 UA 默认的 **`plus-lighter`**（`group` 为 `normal`）。加色混合的动机本是避免纸白背景在交叉淡化中点变暗，但在新旧文字位置错开、透明度分别为 0.59 / 0.41（`root` 在 p=0.25 时 `old=0.591489, new=0.408511`）叠加时，笔画边缘的 RGB 加算会产生「灰蓝色发光雾带」与双重轮廓，让纸面显得脏而不实。
  6. **新页时间轴 `rise` 与 VT 交叉淡化叠加，落地后正文再空白半秒（`vt-results.json` `aboutToHome`）**：跨文档 VT 期间新文档 `root` 是活 DOM，内部 CSS 动画照常计时播放。实测 `/about/` 返回 `/`（所有帧 `pagereveal` 均 `hasVT: true`）：
     - `actualMs = 83ms`（截图 `vt-about-to-home-t50ms.png`）：`eyebrow.op = 0.506`、`heroCopy.op = 0`、`stats.op = 0`；
     - `actualMs = 206ms`（截图 `vt-about-to-home-t100ms.png`）：`heroCopy.op = 0.496`、**`stats.op` 依然为 `0`**；
     - `actualMs = 288ms`（截图 `vt-about-to-home-t160ms.png`）：`stats.op = 0.455`（而此刻 250ms 的 View Transition 已经结束，旧页面早已完全消失）；
     - `actualMs = 360 / 415 / 466 / 701ms`：`stats.op` 为 `0.70 / 0.82 / 0.903 / 0.999` 才终于落定。
     首页 → About 同样测得 `actualMs = 102ms` 时 `eyebrow.op = 0.605`（截图 `vt-home-to-about-t50ms.png`）。也就是说，用户在 250ms 页面切换完成后，还要面对一块文案与数据区仍在从 0 往上浮的「二次加载中」页面。
- **为什么这是审美问题**：商业级页面转场（`[A05]`）的核心价值是**空间与注意力的连续确定性**——让用户觉得「同一本书翻到了下一页」。现在的效果却是：纸面上浮起一块独立的标题玻璃板，在半空中以 76% 的浓度提前显形并压过下方的眉标，背景里加色混合的旧字灰雾尚未散尽，等页面落定后正文和数据又集体「消失再淡入」一遍。连续 3 次转场信号互相打架，把原本干净的瑞士网格翻页体验做成了廉价的淡入淡出幻灯片。
- **修复建议（0 JS 约束内，全部纯 CSS）**：
  1. **取消 `h1` 的全站独立命名**：删除 `global.css:702-709` 的 `h1 { view-transition-name: page-title }` 及 `::view-transition-old/new(page-title)` 规则。`h1` 是块级通栏元素、各页文案与 `top` 位置差异极大（Deckard 152px vs 详情页长串项目名），根本不适合做跨页共享元素 morph。让它留在 `root` 快照里随整页一起过渡，立刻消灭跨层撞眉标和 `group`/`old/new` 曲线错配。
  2. **简化 `root` 交叉淡化，消除 `plus-lighter` 灰雾并缩短残影窗口**：显式重置根过渡的混合模式与动画：
     ```css
     ::view-transition-old(root),
     ::view-transition-new(root) {
       mix-blend-mode: normal;
       animation-duration: 0.16s;
       animation-timing-function: ease-out;
     }
     ::view-transition-group(root) { animation: none; }
     ```
     如果想更极致干净（最贴近瑞士排版气质），直接给 `::view-transition-old(root), ::view-transition-new(root)` 设 `animation: none; mix-blend-mode: normal;`，让跨页像实体书翻页一样**瞬间干脆切换**、零叠影。若担心纯 `mix-blend-mode: normal` 双图在半透明中点略微透出底色，采用「旧页快速 0.1s 淡出、新页 0.15s 淡入（`animation-delay: 0.05s`）」的非对称错峰淡化可进一步避免中点双影。
  3. **去掉与 VT 职责重复的 hero 时间轴 `rise`**：删除或收敛 `global.css:717-726` 的 `.eyebrow`、`.hero-copy`、`.stats` 入场动画（至少删掉 `0.08s/0.16s` 延迟和 `opacity: 0` 起始帧）。页面切换已有 `@view-transition` 负责淡入，内部元素不应再各自为政地延迟淡入；删掉它们后，**跨页落地即完整可读，同时顺带根治冷启动 `.stats` 前 300ms 空白的问题**。
  4. **删掉 `.footer` 的 `view-transition-name: site-footer`**（`global.css:699-701`），页脚随 `root` 自然过渡，不再为 `y=3786` 的屏外元素创建独立快照图层。`.site-header` 位置在各页一致，保留 `site-header` 并维持 `old/new` `animation: none` 是合理的（保持顶栏稳定不动）。
  5. **浏览器回退边界（说明）**：`@view-transition` 对不支持跨文档 VT 的浏览器是整条忽略的 at-rule，`view-transition-name` 不会触发任何异常，自动回退为普通即时跳转（规范行为，不会白屏；本人仅实测 Chromium/Edge，未在 Firefox/Safari 实机执行 VT 测试，兼容性版本见下方兼容性条目）。

### [P1] [实证确认] [A08, N01, G02] hover / `:focus-visible` 全部过渡 paint 属性（字面无合 A08 的 transform/opacity 限定，但实测零布局/字重抖动）；`.card h3 a:hover` 下划线黄底浅蓝对比度仅 1.61:1

- **位置与选择器**：
  - 全局链接：`a` 的 `transition: color 0.15s ease, text-decoration-color 0.15s ease`（`global.css:96`），`a:hover, a:focus-visible`（`global.css:99-103`：`text-decoration-color: var(--decor); text-decoration-thickness: 2px`）。
  - 卡片联动：`.card` 的 `transition: background-color 0.15s ease, border-color 0.15s ease` 与 `.card:hover`（`global.css:367, 374-377`），`.card-num` 过渡与 `.card:hover .card-num`（`global.css:397-402`），`.card h3 a` 与 `.card h3 a:hover, .card h3 a:focus-visible`（`global.css:419-427`）。
  - 按钮与导航：`a.demo`（`global.css:464-470`）、`.site-nav a`（`global.css:179-189`）、`.lang-switch`（`global.css:191-202`）、`.repo`（`global.css:499-503`）、`.browse-list li`（`global.css:951-955`）。
- **证据**：
  1. **过渡属性全量审计（`extra1-results.json` `transitionAudit` 与 `extra2-hover.json`）**：全页扫描 `elementCountWithTransition = 355`（其中绝大多数是 UA 计算样式默认值 `transition-property: all; transition-duration: 0s`——`extra2-hover.json` 过滤掉 `dur=0s` 后非零过渡列表为空，证明没有隐藏的 `all` 过渡在生效）。真正具有非零时长（全部 `0.15s ease`）的过渡属性集合只有：`color`、`background-color`、`border-color`、`text-decoration-color`。
     - **字面上不符合 A08「仅对 transform/opacity 做过渡」**：`color`、`background-color`、`border-color`、`text-decoration-color` 均为绘制（paint）属性而非合成器属性，会触发重绘而非纯合成。
     - **但实质上完全没有布局抖动或字重抖动**：hover 后 0/16/30/50/80/150/160/400ms 各采样帧中，被测元素的 `rect`、`y`、`h`、`w` 与父容器矩形**逐像素恒定**：`.card` 恒为 `[232, 173.7, 479.98, 225.11]`（`hover3.json` 复测恒为 `y=253.7, h=225.11, w=479.98`）、`.card h3 a` 恒为 `y=293.34, h=29, w=238`（或 `260.34`）、`a.demo` 恒为 `y=299.64, h=34.17, w=109.78`、`.site-nav a` 恒为 `[806.14, 24.89, 62.98, 21]`、`.lang-switch` 恒为 `[328.92, 20, 50, 30.78]`；`font-weight` 无任何变化，`transform` 恒为 `none`，`body` 高度不变。全站无任何 `width/height/padding/margin/font-weight` 过渡，无 `box-shadow` 过渡，无 `overflow: hidden` 容器裁切。
  2. **标题链接下划线「出现了却看不见」（`extra2-hover.json` `hover2['card-h3-a']` 与 `hover3.json` 修正后数据）**：注：本人首轮 `extra1` 脚本把鼠标移到父卡水平中心，未命中较窄的子 `<a>`，导致 `extra1` 里 `card-h3-a` 的 `tdColor` 不变；以下采用本人修正脚本直接悬停子元素所得的 `hover2` / `hover3` 数据：
     - 悬停 `.card h3 a` 时，链接文字 `color` 保持 `rgb(16,41,72)` 不变，`text-decoration` 变为 `underline`，`text-decoration-color` 从 `rgb(124,106,47)`（39ms）→ `rgb(210,157,27)`（85ms）→ **`rgb(241,176,20)`（163ms 终态，`#f1b014` 品牌黄）**（`hover2` 与 `hover3` 均一致测得终态 `rgb(241,176,20)`，`global.css:426`）。
     - 但与此同时，鼠标在卡片内会触发父级 `.card:hover`，卡片背景在 0–150ms 内从 `#ffffff` 变为浅蓝 `--tint`：`hover3` 实测卡片背景帧 `rgb(245,248,252)` → `rgb(232,239,249)` → `rgb(228,236,248)`（`#e4ecf8`）。
     - 经 WCAG 相对亮度公式计算：`#f1b014` 在 `#e4ecf8` 浅蓝卡底上的对比度仅 **1.61:1**，即使在原白卡 `#ffffff` 上也仅 **1.92:1**（非文本状态指示建议 ≥ 3:1）。结果是标题链接最直接的可点击提示（下划线）在黄蓝浅色背景里几乎隐形。截图 `hover2-card-h3-a.png`。
  3. **悬停一张卡引发过多处色彩反转（`hover3.json` 与笔记目视）**：`hover3.json` `card` 与 `demo-btn` 实测：
     - `.card:hover`：卡底 `#ffffff` → `rgb(228,236,248)`，顶边 `border-top` 从藏青过渡到 `rgb(241,176,20)`（`global.css:376`），同时 `.card-num` 从藏青底黄字反转为黄底藏青字（`global.css:399-402`），卡内 `a.demo` 也从藏青底白字过渡到黄底藏青字（`global.css:466-470`）。截图 `hover-card-settled.png`、`hover2-demo-btn.png`、`hover-demo-btn-settled.png` 显示：仅鼠标划过卡片空白处或某个按钮，整张卡的上边、左上角徽章、右下角按钮同时变成黄色系。
     - **`a.demo` 颜色对冲过渡出现中间「脏色」帧**：`hover3.json` `demo-btn` 从藏青 `rgb(16,41,72)` + 纸白字 `rgb(238,243,250)` 向黄底 `rgb(241,176,20)` + 藏青字过渡时，背景色与文字色反向插值，在 realMs=41ms 帧测得 **`bg = rgb(79,79,57)`（暗橄榄灰）、`color = rgb(176,187,200)`（灰蓝）**，在 86ms 帧为 `bg = rgb(200,151,29)`、`color = rgb(57,78,104)`。中间约 60ms 内按钮呈现浑浊的灰绿/土黄色调，不够利落。
     - **`text-decoration-thickness` 瞬跳、颜色慢变**：`.card-src` 基线 `tdThick = "1px"`、`tdColor = rgb(77,127,196)`，hover 第 1 帧（realMs 40ms）`tdThick` 已跳为 `"2px"`，而 `tdColor` 还在从 `rgb(119,118,102)` 慢慢过渡到 `rgb(165,109,0)`（163ms 完成）。原因是 `global.css:96` 只过渡了 `text-decoration-color` 没有过渡 `text-decoration-thickness`。好在粗细变化不改盒模型（`rect` 恒为 `y=259.72, h=22.02, w=63.98`），只是微观光学上「先粗后变色」略生硬。另外 `.repo-name` / `.browse-list` 行 hover 仅有行背景变 `--tint`（`hover2` 中 `repo-row` 链接本身 `color` 保持 `rgb(16,41,72)` 不变），反馈偏轻但干净。
- **为什么这是审美问题**：微交互的精致感在于**反馈信号收敛且指向明确**。现在悬停一张卡像按下了整片调色盘的联动开关（顶边、徽章、卡底、按钮同时变色），而真正指向「点哪里」的标题下划线却被 1.61:1 的低对比黄线淹没；按钮在 0.15s 色彩对冲里还要穿过一段灰绿浑浊带。A08 在本站的适用边界也要讲清：A08 的字面禁令防的是**布局重排抖动**（本站为 0），把 paint 属性过渡本身当成布局卡顿来骂属于误伤，但「过渡信号视觉质量差」是实打实的审美缺陷。
- **修复建议（0 JS 约束内）**：
  1. **立即修复下划线对比度**：将 `global.css:426` 的 `text-decoration-color: var(--accent)` 改为 `var(--decor)`（`#a56d00`，在 `#e4ecf8` 上对比度 **3.69:1**，在 `#ffffff` 上 **4.54:1**，均过 3:1）或直接用 `currentColor` / `var(--ink)`（对比度 >13:1）。改动一行，零布局风险。
  2. **收敛 `.card` 的联动变色层级**：保留 `.card:hover` 的顶边变黄（`border-top-color: var(--accent)`，品牌黄做 3px 顶边装饰对比度足够醒目）+ 卡底轻微变 `--tint`，取消或弱化 `.card:hover .card-num` 的整块黄蓝反转（例如编号块只把文字变 `--ink` 或保持藏青底不变），避免卡片四五个部位同时闪色。副作用：卡片整体「点亮」的戏剧感会减弱一点，但更克制、更聚焦标题本身。
  3. **缩短或消除反向色对冲浑浊带**：`a.demo` 的 `transition` 从 `0.15s` 缩短至 `0.1s`，或减少文字色与底色的反向跨度（如常态就用藏青字+浅边框按钮，hover 填黄，文字无需从白变藏青）；若要严格贴合 A08 的合成器友好原则，可用按钮内部绝对定位伪元素铺黄色底、hover 仅过渡伪元素 `opacity`（0→1），文字色直接瞬时切换（无过渡）——`opacity` 合成在 GPU 上完成且文字不会经历橄榄灰插值，代价是多一个 `::before` 层和 `position: relative`，且文字在淡入初期与半透明黄底叠加的短暂对比度仍需实测确认。

### [P2] [实证确认] [I01, I05, N08] `:focus-visible` 焦点环清晰、顺序正确、容器零裁切；仅 `.skip` 左侧描边越出视口 5px，内联链接「描边+粗下划线」双指示略拥挤

- **位置与选择器**：`:focus-visible`（`global.css:105-108`）、`a:focus-visible`（`global.css:99-103`）、`.skip` 与 `.skip:focus`（`global.css:115, 126`）、`.card h3 a:focus-visible`（`global.css:422-427`）。
- **证据**：
  - **桌面 10 次连续 Tab 实测（`extra1-results.json` `tab_desktop`）**：焦点顺序严格符合视觉流：Tab 1 `A.skip`（"Skip to content"，rect `[0,0,154.4,37.8]`）→ Tab 2 `A.brand`（`[232,21.6,88.9,27.6]`）→ Tab 3 `.lang-switch`（`[328.9,20,50,30.8]`）→ Tab 4–8 依次为 `Selected / All projects / Browse / About / GitHub ↗` → Tab 9 进入第一张卡标题 `bangumi-anime-library`（`[255,613.3,238,29]`）→ Tab 10 该卡 `a.demo`（`[255,597.6,109.8,34.2]`，Playwright 自动将其滚入视口，`scrollY` 变化正常）。
  - **焦点环样式与对比度**：统一为 `outline: 2px solid var(--ink)` + `outline-offset: 3px`（浅色模式 `#102948`）。该描边落在卡片白底（对比度 14.66:1）或纸白底（13.15:1）上，对比度极高；暗色模式 `--ink` 反转为 `#eef3fa`，在 `#102948` 深底上同样高对比。全局 CSS 中没有任何 `overflow: hidden`（仅有 `overflow-wrap: anywhere`，不产生裁切），因此所有卡内链接的 `outline-offset: 3px` 外扩描边均不被父容器切断；`outlineLeftVisible` / `outlineRightVisible` 在 Tab 2–10 全部为 `true`。（注：`topHitCoversOutline` 字段因脚本在描边像素点做 `elementsFromPoint` 命中测试而返回父 `HEADER`——CSS `outline` 本身不参与指针命中测试，属测试方法误差，**不作为遮挡证据**，已通过视口边界与容器 `overflow` 核查确认无裁切。）
  - **两个微小瑕疵**：
    1. Tab 1 的 `.skip` 通过 `.skip:focus` 把 `left` 从屏外移到 `left: 0`，其矩形紧贴视口左边界 `x=0`，导致 `outline-offset: 3px` 加 2px 线宽使左侧描边落在 `x = -5px ~ -3px` 处——桌面与移动端 `outlineLeftVisible` 均为 `false`。截图 `focus-desktop-tab1.png`、`focus-mobile-tab1.png` 可见左侧竖线描边贴边被切，只剩上/右/下三边完整框线。另外移动端（390px 宽）`.skip` 宽 154.4px、位于 `(0,0)`，聚焦瞬间会暂时覆盖左上角品牌区（截图 `focus-mobile-tab1.png`；这是跳转链接聚焦期的常见取舍，临时性、不影响持久阅读）。
    2. 聚焦内联文本链接时同时出现 `2px` 藏青外描边 + 变粗的 `2px` 下划线（`text-decoration-thickness: 2px`，`text-decoration-color` 为 `rgb(165,109,0)`，即 `--decor: #a56d00`，在纸白 `#eef3fa` 上对比度 **3.93:1**，高于非文本指示器 3:1 标准），双信号叠加略显「用力过猛」，但在键盘高可见性语境下属合理偏保守。
  - **`a.demo` 聚焦实测（`demoFocus_desktop` / `demoFocus_mobile`）**：聚焦时按钮底色由藏青转为黄 `rgb(241,176,20)`、外圈 `outline: rgb(16,41,72) 2px offset 3px`，因为描边外扩 3px 落在白卡/浅蓝底上而非黄底上，描边对比依然 >13:1，完全清晰（截图 `focus-desktop-demo.png`、`focus-mobile-demo.png`）。
- **为什么这是审美问题**：键盘焦点不属于「装饰性动效」，但它是状态反馈最稳定的视觉锚点。本站焦点状态「永不丢、永不糊」非常专业；唯一破坏完整度的是跳转链接在视口左上角贴边导致焦点框左边框消失——对于一个处处讲究 2px 完整描边的瑞士网格系统，这个开口的小缺口在键盘用户第一眼（Tab 1）就能看到。
- **修复建议（0 JS 约束内）**：
  1. 给 `.skip:focus`（`global.css:126`）设置 `left: 0.75rem; top: 0.75rem;`（或 `left: 12px; top: 8px`），让 `3px` offset + `2px` 线宽完整落进视口内；同时保留其 `z-index` 高于 header 即可。副作用：跳转链接不再绝对贴左上角，而是内缩 12px，视觉反而与全站 20–32px 的边距节奏更协调。
  2. 若想让内联链接聚焦更清爽，可保留全局 `:focus-visible` 的 `2px` 描边作为唯一主焦点信号，对已有 `outline` 的非文本块元素取消额外下划线变化；但对正文长链接建议**保留现状双指示**（不要为极简牺牲键盘可发现性）。此项可不改。

### [P2] [实证确认] [I06, A08, A05] `prefers-reduced-motion` 降级 100% 彻底（实测 0 动画、0 过渡、跨页 VT 关闭）；动画仅用 transform/opacity 但 `view()` 及跨页 VT 存在明显的浏览器兼容时间窗差异

- **位置与选择器**：`@media (prefers-reduced-motion: reduce)`（`global.css:754-773`）、`@media (prefers-reduced-motion: no-preference)`（`global.css:717-739`）、`@supports (animation-timeline: view())`（`global.css:742`）、`@view-transition`（`global.css:693-695`）。
- **证据**：
  1. **Reduced motion 实测满分（`extra4-results.json` `rm`、`vt-results.json` `vtReducedMotion`）**：模拟 `prefers-reduced-motion: reduce` 后，在页面顶部、中部、底部三个滚动位置分别检查：
     - 正在运行的 CSS 动画数 `animated = 0`（三个位置均为 0）；
     - 正在运行的 CSS 过渡数 `transitioning = 0`；
     - `opacity !== 1` 的元素数 `nonOneCount = 0`（无任何半透明残留卡片或文字）；
     - `html` 计算样式 `scrollBehavior = "auto"`（`global.css:755-756` 覆盖了 `global.css:78` 的 `scroll-behavior: smooth`，即时跳锚点不晕动）。
     - 跨页导航实测：`vtReducedMotion` 从首页跳到 `/about/`，`pagereveal` 事件记录 **`hasVT: false`**、`hasLastVT: false`——证明 `global.css:770-772` 的 `@view-transition { navigation: none; }` 真实生效，跨页也没有快照动画（即使 765-769 行已把 `::view-transition-*` 动画 `!important` 关掉，`navigation: none` 更是从源头禁掉了快照机制，双保险）。
     - 截图 `reduced-motion-bottom.png` 及共享目录 22 张 `*-settled-full.png` 静态全页底图均显示所有卡片 `opacity = 1`、排版完整。源码层面所有入场/滚动动画均包在 `@media (prefers-reduced-motion: no-preference)`（`global.css:717, 743`）内，加上 `reduce` 下的 `animation: none !important; transition: none !important;`（`global.css:761-763`）通配符兜底，没有漏网之鱼。
  2. **A08 与性能边界（区分事实与未测项）**：
     - 好的一面：`@keyframes rise`（`global.css:660-669`）、`stamp`（671-680）、`stamp-right`（682-691）三个关键帧动画**只动 `opacity` 与 `transform`**，属于合成器友好属性；所有 hover/focus 过渡均为 `0.15s` 且只涉及绘制属性（见上条，0 布局位移）；冷启动 `CLS = 0.00477`（`coldFinal`，仅 `t=75.8ms` 一次字体/布局微位移，远低于 0.1 警戒线），远低于商业级 0.05 优秀线；`view()` 挂载数克制（首页 16 个、Browse 6 个，`.repo` 22 行 0 个），没有滥用 `will-change` 或全站图层爆炸。
     - **证据缺口（如实声明）**：本人实测 JSON 未包含 `PerformanceObserver('longtask')` 长任务统计或 `CDP LayerTree` 图层计数结果，因此不给出「滚动期间 `longTasks.max` 具体毫秒数」的结论。`view()` 透明度 scrub 的主要性能/体验代价不在主线程阻塞（opacity/transform 由合成器处理），而在**合成层晋升带来的内存与像素重绘面积**，以及前面 P0 所述的视觉连续性破坏，而非帧率崩塌。
  3. **浏览器兼容性与降级路径（已核对 2026-12-26 的 Mozilla BCD 官方数据 + 本地 CSS 回退逻辑推演）**：
     - **Scroll-driven animations（`animation-timeline: view()`）**：Chromium（Chrome / Edge）自 **115** 起支持（本次 Edge 实测 `hasViewTimelineSupport: true` 全部生效）；Safari 自 **26**（2025 年 9 月）起支持；Firefox 按 Mozilla `mdn/browser-compat-data` 标注为 **Firefox 159** 引入——按 Firefox 固定 4 周发版周期推算（145 版为 2025-11-11 发布，158 版约为 2026-12-01，159 版约为 **2026-12-29**），**截至审查当天 2026-12-26，Firefox 稳定版（158）大概率尚未支持 `animation-timeline`**。注：版本发布日期为按发版周期推算，确切发布日未实机核对，已标为推断；版本号 159 来自 BCD 明确记录。
     - **该差异在本站造成的实际结果截然不同（`global.css:742` 的 `@supports` 保护立功了）**：因为 `view()` 规则被包在 `@supports (animation-timeline: view())` 内，在不支持 `view()` 的浏览器（如当前 Firefox 158）中，`744-750` 的 `animation-timeline: view()` 会被整块丢弃，元素**回退执行 `global.css:727-737` 的普通时间轴 `rise` / `stamp` 动画（0.45s/0.5s 播放一次后 `both` 停在 `opacity: 1`）**。这意味着：**Firefox 158 用户反而看不到 P0 的首屏 32.8% 永久鬼影卡**（他们看到的是一次 0.45s 的正常加载淡入），而 Chrome/Edge/Safari 26+ 用户才会踩中首屏冻结鬼影！跨浏览器表现不一致本身就是专业度扣分项。
     - **跨文档 View Transitions（`@view-transition { navigation: auto }`）**：Chrome / Edge **126+** 支持（本次实测 Edge 全通过）；Safari **18.2+**（2024 年 12 月）支持；Firefox 在 BCD 中标注为 **Firefox 162** 支持（推算约在 2027 年春季，未实机验证），即当前 Firefox 稳定版尚不支持跨文档 VT。同样地，`@view-transition` 规则在不支持的浏览器中会被原样忽略，页面回退为普通的 MPA 硬跳转（`.eyebrow` 等仍走自己的时间轴 `rise`），**不会白屏、不会卡死**。
- **为什么这是审美问题**：动效审美的高级感不仅体现在支持的浏览器里「转得美」，更体现在不同能力设备上「行为一致、无一残废」。当前站点在 Chrome/Edge 上被 `view()` 鬼影拖累，在 Firefox 158 上反而干净；将来 Firefox 159/162 升级支持后，这批 Firefox 用户又会突然开始遭遇首屏 32.8% 鬼影和详情页标题撞眉标。而 `prefers-reduced-motion` 的极致干净则从正面证明：作者完全有能力把最终静态态做得无可挑剔，问题只出在非 reduce 路径过度迷信滚动时间轴。
- **修复建议（0 JS 约束内）**：保持 `global.css:754-773` 的 `reduce` 块与 `global.css:742` 的 `@supports` 防御性写法原样不动（这是范本）；把本视角的 P0 / P1 动效精简修复**同时放在 `no-preference` 默认规则与 `@supports` 规则内统一处理**——具体来说，不要让「支持 `view()`」成为是否给正文上透明度的分水岭，所有支持 `view()` 的浏览器也应共享「文字恒不透明」的安全策略。副作用：统一后不再享受「不支持 `view()` 浏览器反而更好看」的偶然红利，因为那红利本就是靠回退得来的。

---

## 4. 反方辩护：哪些批评是「矫情」或不应改的

以下 5 点是在本次数据审计中被证实「合理、专业、不该为了凑批评而误杀」的设计取舍。动效批评若只会喊「把动画全删了」，本身就是一种傲慢。

1. **「`prefers-reduced-motion` 下页面像死了一样完全没动效」是矫情，当前降级方案应当原样保留甚至加鸡腿。** 实测 `reduce` 下 0 动画、0 过渡、`nonOneCount = 0`、`scrollBehavior = auto`、跨页 `hasVT = false`（`extra4-results.json`、`vt-results.json`），连 `::view-transition-*` 和 `@view-transition` 都单独做了 `!important` 与 `navigation: none` 双保险。对于一个文字排版型作品集，前庭功能障碍用户要求的就是**即刻、稳定、无位移**的信息呈现。任何建议「在 reduce 模式下保留一点点 4px 轻微淡入更有高级感」的提议都是违背 WCAG 2.3.3 精神的自以为是，坚决反对。
2. **「hover 居然过渡 `background-color`/`color` 而不是 `transform/opacity`，违反 A08」是机械套用公理的矫情。** A08 的本质是禁止布局属性动画引发重排与抖动。本站所有非零过渡只有 `0.15s` 的颜色/背景/边框/下划线颜色过渡，实测矩形坐标、宽高、行高、字重 100% 纹丝不动（`hover3.json` / `extra1-results.json`），22 行列表单行底色重绘的开销微乎其微。在一个黑白藏青+纸白+黄的扁平瑞士网格体系里，如果 hover 只能用 `transform/scale` 而不能用颜色变化，反而会退回「按钮乱飘」的廉价 SaaS 模板风。**0.15s 颜色过渡既克制又符合纸面印刷调色逻辑，不应强行改成位移缩放。**
3. **「`:focus-visible` 同时有 2px 描边又加粗下划线，太吵了」对部分挑剔的设计师看似成立，但对键盘可用性而言是合理冗余。** 实测焦点环对比度 >13:1、不被任何 `overflow` 容器裁切、Tab 顺序与视觉流 1:1 对应（`tab_desktop`）。除了 `.skip` 左描边偏移 3px 内缩这一行 CSS 值得微调外，**不建议为了视觉极简去掉下划线或描边**；看不见焦点框的代价比「多一条下划线」严重得多。
4. **「`*-full.png` 长截图里下半屏大片空白、卡片是透明的，是不是内容没渲染出来 / 懒加载坏了？」这是测试截图方法造成的误读，不是页面 bug。** BRIEF.md 已解释拼接全页图会回滚视口，而本次 `en-mobile_selectedNaturalState` 也证实：视口外的卡片（top=924 > vpH 844）在 `view()` 时间轴下处于 `entry 0%` 之前的 `opacity: 0` 状态。只要用户真实向下滚动进入视口，卡片就会显现；真正的问题仅在于**用户暂停滚动时底缘卡片冻住不动**（P0），而不在视口外的元素预先透明。拿拼接长图的空白指控「内容缺失」是不懂 `view()` 工作机理的冤案。
5. **「0 JS 纯 CSS 做不到一次性入场（once-only），所以 `view()` 是垃圾、应该彻底删掉所有动效」是矫枉过正。** 在 0 可执行 JS 的硬约束下，纯 CSS 确实没有 `IntersectionObserver` 的「进入视口后触发一次并永久脱离时间轴」语义；`view()` 双向 scrub 是 W3C 提供的唯一原生滚动关联手段，且作者用 `@supports` + `no-preference` + `reduce` 三层嵌套做了教科书级的渐进增强保护。同样，「`stamp` 没有旋转、没有物理弹性」也不构成缺陷——瑞士网格本身推崇克制，**真正该修的是把 12.87px 的横向滑动硬塞给子元素造成的相位脱节，而不是要求作者给编号块加 8° 歪斜和回弹**。保留极少量干净、同相、不透明度不衰减的动效（或者干脆静态笃定），远比堆砌旋转盖章高级。

---

## 5. 如果只能改 3 件事

按投入产出比从高到低排序，全部可在 **0 JS**、不改动 DOM 骨架的前提下只改 `src/styles/global.css` 几十行内完成：

1. **把正文与标题的 `opacity` 从 `view()` 滚动时间轴上彻底解绑（根治 P0 + 半数 P1）**：从 `global.css:744-747` 的 `@supports` 滚动规则中移除 `.card` 与 `.section h2`（让卡片与标题常保 `opacity: 1`，如想保留运动感可仅挂 `transform: translateY(10px) → none` 的位移动画），并顺手删掉 `.idx, .card-num` 的独立 `stamp` 动画（`global.css:732-735`）让编号块跟随父容器同相运动。预期收益：一次性消灭首屏 EN 32.8% / ZH 61.6% 永久鬼影冻结、停顿阅读时的半透明卡、向上回滚时的反复溶解以及 12.87px 徽章抢跑跳变，同时让 `*-full.png` 全页长图恢复 100% 可读。
2. **给跨页 View Transitions 做减法：去掉 `h1` 独立命名和屏外 footer 命名、归一化 `root` 淡化并删掉与之叠加的 hero 延迟淡入**：删除 `global.css:699-709` 的 `site-footer` 与 `page-title` 的 `view-transition-name` 及相关伪元素规则（`site-header` 保留 `animation: none` 稳定顶栏），为 `::view-transition-old(root), ::view-transition-new(root)` 设置 `mix-blend-mode: normal; animation-duration: 0.15s`（追求最利落可直接 `animation: none` 瞬间翻页），并移除 `global.css:717-726` 的 `.eyebrow`、`.hero-copy`、`.stats` 入场 `rise`（连带消除冷启动 `.stats` 前 300ms 空白）。预期收益：彻底消除详情页 `bangumi-anime-library` 位移撞眉标、`plus-lighter` 灰雾双影、标题 41% 位移配 76% 不透明度的曲线错配，以及落地后 `stats` 延迟 460ms 才淡出的「二次加载感」，跨页即落即读。
3. **做两行「微交互止血」CSS 精修**：把 `global.css:426` 的 `.card h3 a:hover, .card h3 a:focus-visible` 下划线颜色从 `var(--accent)`（`#f1b014` 在浅蓝卡底上对比度仅 1.61:1）改为 `var(--decor)`（对比度升至 3.69:1，或直接用 `currentColor` 达 >13:1）；同时把 `.skip:focus`（`global.css:126`）的 `left` 改为 `12px`（`top: 8px`），让 Tab 1 跳转链接左侧 5px 描边完整回到视口内，并可顺带将 `a.demo` 的 `0.15s` 反向色对冲缩短到 `0.1s`。预期收益：用不到 5 行 CSS 同时修好「标题悬停下划线看不见」和「键盘第一跳焦点框缺左边」两处高频可见瑕疵，风险为零、不动现有版式与色板。

> **总结一句**：红线 A/B/C/D 均未按 `SKILL.md` 字面判据触发【架构级推翻重做】，本站不需要重写 DOM 或上 JS，只需要「**把透明度还给确定性、把转场还给整页、把焦点与下划线还给对比度**」的外科精修。改完这 3 件事，保留全套 `prefers-reduced-motion` 防护与干净的 hover 色彩过渡，本视角评分可从 5.5 直接提升至 **8.5** 以上。
