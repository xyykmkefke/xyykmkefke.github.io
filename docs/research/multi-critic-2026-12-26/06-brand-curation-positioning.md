# 06 · 品牌策展与定位批评报告（brand — 创意总监 / 独立开发者作品集品牌定位批评家）

## 1. 视角与审查范围声明

我是独立受邀的【创意总监 & 独立开发者作品集品牌定位批评家】（代号 `brand`），只看一件事：**这 51 个页面合在一起，是不是一个有辨识度、让人信任、让人想点开作品的个人门面**，而不是一份排版工整的 GitHub 仓库审计报告。本次审查严格遵守 `BRIEF.md` 隔离规则：未读取《审美审查-ui-commercial-critic-2026-12-26.md》，未读取本目录下除 `BRIEF.md` 外的任何文件，未改动站点源码，只写本文件；所有修复建议均守住 **0 可执行 JS、自托管 Space Grotesk / IBM Plex Mono（不打包 CJK 字体）、藏青 `#102948` + 琥珀黄 `#f1b014` + 纸白 `#eef3fa` 品牌色板、中英双语** 四条硬约束。

- **截图审查（`inspect_images`）**：实际调用了 `inspect_images` 检查以下 **21 张**站点截图：`en-home-desktop-top.png`、`en-home-desktop-settled-full.png`、`zh-home-desktop-top.png`、`zh-home-desktop-settled-full.png`、`en-home-mobile-top.png`、`zh-home-mobile-top.png`、`en-home-desktop-selected-natural.png`、`zh-home-desktop-selected-natural.png`、`en-detail-desktop-settled-full.png`、`zh-detail-desktop-settled-full.png`、`en-detail-mobile-top.png`、`zh-detail-mobile-top.png`、`zh-detail-desktop-top.png`、`en-browse-desktop-settled-full.png`、`zh-browse-desktop-top.png`、`zh-browse-mobile-top.png`、`en-about-desktop-settled-full.png`、`en-about-desktop-top.png`、`dark-en-home-desktop-top.png`、`dark-en-home-desktop-settled-full.png`、`dark-en-detail-desktop-settled-full.png`；另直接读取并目视确认了 `xyykmkefke.github.io/public/og-card.png`。
  - **证据通道诚实声明（证据缺口）**：`inspect_images` 对上述站点截图多次返回 `native image input` / `Earlier visual inspection` 历史快照引用，未在文本通道回传新的像素内容或图像描述（仅 `public/og-card.png` 明确回传「Image loaded into your context — you can see it natively now」并呈现画面，我据此直接读出了 `XY YKMKEFKE`、`INDEX 24/07`、`24 repos · 7 live demos`、`v0.4` 等字样）。因此本报告对站点版式、几何、颜色、字体回退、元素数量与文案的判断，**不冒充「亲眼看到的像素印象」**，一律以我在 `http://127.0.0.1:8766` 上用 Playwright（`C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe`）亲自运行的 DOM / `getBoundingClientRect` / Range 折行检测 / CDP `CSS.getPlatformFontsForNode` 实测，以及既有 `metrics.json` 交叉核验为准。
- **源码通读（含行号核对）**：`src/data/site.json`、`src/data/site.zh.json`、`src/data/ui.json`、`src/data/snapshot.json`（统计字段与 22 个仓库记录）、`src/data/evidence.json`（精选 5 项的 claims 原文）、`src/components/ProjectCard.astro`、`src/components/SiteHeader.astro`、`src/components/BrowseBody.astro`、`src/components/AboutBody.astro`、`src/pages/index.astro`、`src/pages/zh/index.astro`、`src/pages/p/[name].astro`、`src/pages/zh/p/[name].astro`、`src/pages/zh/browse.astro`、`src/styles/global.css`（1–1153 行），以及 `public/og-card.png`。
- **实测运行**：
  1. 自跑 Playwright（1440×900 与 390×844，`prefers-reduced-motion: reduce`）：测量 `.site-header` 高度与视口占比、用 `Range.getClientRects()` 精确判定每个导航项内部行数（`lineCount`）、横向溢出、`main` 内 `img/svg/picture/canvas/video` 数量、卡片尺寸、`.eyebrow`/`.stats`/首张卡片纵向坐标、中英文字符占比、`getComputedStyle` 字距与边框色，以及 `select,input,button` 原生控件数。
  2. CDP `getPlatformFontsForNode`：实测中文版 `h1`、`.tagline`、`.eyebrow span`、`.stats dt`、`.section h2`、`.card-summary`、`.lede` 每个文字片段**真正落到哪个字体文件/系统字体**。
  3. 联网核实标杆官网当前状态（HTTP 200）：`https://100r.co/`（含 `/site/`）、`https://www.studiofeixen.ch/`、`https://rauno.me/`。
- **参照系文件**：已读 `ui-commercial-critic/SKILL.md`（红线 A–D、`N01–N10`、`G01–G06`、`H01–H06`、`E01-APCA`、`I01–I08`、`A01–A09`）与 `references/archetype-blueprints.md`、`references/design-tokens.md`。

---

## 2. 总体审美判决

**本视角美学完成度评分：5.5 / 10**（作为「静态工程制品」的工艺纪律可到 8 分，但作为「个人作品集品牌门面」只值 5.5 分——门面的 KPI 是让作品被看见、被记住、被信任，这三项它全部交白卷）。

毫不客气的总评：**这是一台把「我怎么证明我没吹牛」放在「我做的东西有多好玩」之前的精密验收机器，而不是一间让人想推门进去玩的作品店。** 作者拿藏青粗线、琥珀黄编号块、全大写 mono 眉标、超大 `Deckard` 和 `PORTFOLIO` 印章搭了一身 2024–2026 年 AI 批量生成「Swiss / Brutalist Portfolio」的标准皮肤，然后把二次元、Galgame、CS2、霓虹解谜、VRM 虚拟舞台这些天生有色彩、有角色、有情绪的内容，全部榨成了仓库 slug、`JavaScript` 标签和 README 里的工程指标。这不是高级的冷面幽默——冷面幽默需要「冷框子里装着热内容」，而这里是**冷框子里只装着冷库的质检单**：连详情页的「证据」都在引用「PWA 安装指引」和「Source data: Liquipedia」。更致命的是，全站 `<main>` 里没有任何一张作品截图、封面或图形标识，招聘方点进来看到的不是创作者，而是一个对 GitHub API 有执念的 CI 流水线。中文版则进一步暴露了这套模板的拉丁中心主义：152px 的「分类浏览」被套上 `-7.6px` 拉丁负字距，「公开仓库」被塞进等宽字体栈再回退成 12px 微软雅黑。

### 2.1 四条架构红线 A / B / C / D 判定（严格按 `SKILL.md` 铁律一与 `BRIEF.md` 口径）

| 红线 | 判定 | 实测证据（本次自跑 Playwright，`http://127.0.0.1:8766`） |
| --- | --- | --- |
| **A 首屏失衡** | **未命中** | 390×844 下 `.site-header` 高 `140px`，占视口 `16.6%`（远低于 `>30%` 阈值）；页面无搜索框、无筛选控件，控制区总高即 140px（16.6%）。对 5 个 `.site-nav a` 用 `Range.getClientRects()` 按 `y` 去重，英文 `Selected / All projects / Browse / About / GitHub ↗` 与中文 `精选 / 全部项目 / 分类 / 关于 / GitHub ↗` **每项 `lineCount` 均为 1**（例如英文 `All projects` rect `x=91, w=94, y=88, h=17`；中文 `全部项目` `x=88, w=52, y=88, h=17`）。移动端导航整体位于第二行是 `.site-header { flex-wrap: wrap }` 与 `.site-nav { width: 100% }`（`global.css:1058–1075`）的设计行为，**不是同一导航项内部文字折行 `navWrapped`**。桌面 1440px 下 header 高 `73px`（8.1%），`navWrapped=false`。 |
| **B 动线与空间撕裂** | **未命中** | 390px 移动端实测 `document.documentElement.scrollWidth > window.innerWidth` 在 `en`、`zh`、`zh-detail` 均为 `false`（无横向溢出）。`.card` 内为「编号+语言 → 标题 → 摘要 → 链接」垂直流（`ProjectCard.astro:19–32`），链接靠 `margin: auto 0 0` 落底（`global.css:451`）但卡片仅 225–275px 高，未出现「标题左上、评分孤立右下」的对角撕裂。 |
| **C 控件平铺** | **未命中** | 全站实测 `document.querySelectorAll("select, input, button").length === 0`；筛选下拉框 / 状态按钮数为 **0**。Browse 页也只是静态 `<ul>` 分组（`BrowseBody.astro`），没有平铺筛选控件。 |
| **D 运行时缺陷** | **未命中（且机制上不适用）** | 站点为 Astro 全静态输出、0 客户端运行时 JS；不存在 IndexedDB 冷启动、Hash 路由切换或万级数据客户端挂载。首页 `<main>` 仅 5 张卡 + 22 行列表，桌面全页高 `3904px`、移动全页 `7181px`，静态 HTML 一次渲染完成。 |

**结论**：A–D 四条工程/控件红线**一条都没中**，按该工具的触发逻辑不应因红线做「工程架构推翻重做」。但必须指出：**A–D 是 PWA 表单与运行时红线，它们测不出「作品集定位破产」**。下文 P0 是我基于「作品集核心可用性」判定的品牌级 P0，不是伪造 A–D 命中。

### 2.2 五个专属焦点的直接裁决

**焦点 1：AI 瑞士风模板味检测——7 个标志性元素里，6.5 个是陈词滥调（cliché）。**
把任务点名的组件摆上桌，这几乎是一套可以原样写进 AI 提示词的「Brutalist/Swiss Portfolio Generator」配方：① 超大负字距无衬线英文名 `Deckard`（桌面 `152px`、`-0.05em` 即 `-7.6px` 字距，`global.css:233–239`，`metrics.json` 实测字宽盒 `w=976` 撑满栏宽）；② 黄色小方块编号 `.idx`（`#f1b014` 底 + mono `01`，`global.css:330–340`）；③ 全大写 mono 眉标 `.eyebrow`（`IBM Plex Mono` 12px、`text-transform: uppercase`、`letter-spacing: 0.04em`，`global.css:212–226`）；④ 藏青 `#102948` + 黄色 `#f1b014` 撞色；⑤ 右上角黄色 `PORTFOLIO` 印章（`.eyebrow span:last-child` 黄底标签，`global.css:227–231`）——「我是作品集」自报家门，除了模仿 Dribbble/AI 模板的水印感毫无信息增量；⑥ `PRIMARY`、`Snapshot-driven · rebuilt offline`、`Gate-checked` 极客口号；⑦ 卡片左上角深蓝底黄字编号 `.card-num`（`global.css:387–402`）配右上角 mono 语言标 `.card-lang`。单拿其中一两项出来用完全正当，但 **7 件全套齐穿、一件不缺地叠在同一个首屏**，就像是模型按「Swiss Minimalist Portfolio」概率最高路径采样出来的标准答案。尤其荒诞的是首屏 KPI 数据带 `.stats`：把「公开仓库 25」「在线演示 8」「GitHub 注册于 2022」用 64px 等宽粗体数字 + 全大写 mono 表头供起来（`index.astro:45–58`，`global.css:275–309`）——**注册年份早晚和作品好坏毫无关系**，把它放进 3 栏大数字看板，纯粹是在填空瑞士模板那个「这里该放三个大数字」的坑。

**那什么是它独有的、能记住的？** 诚实地说只有三点火星，而且全被埋没了：第一，handle `xyykmkefke` 这串像猫踩键盘一样的 10 字母 ID 和正式名字 `Deckard` 并置，天然有一种「从终端里长出来的野生作者」的怪诞魅力，比端着架子叫 `Deckard` 可爱得多，却被压成 12px 眉标左侧的灰字；第二，`snapshot.user.bio` 里真实的作者是写着 **`CS student ✦`**（带着一颗闪光符号）的人（`src/data/snapshot.json` `user.bio`），站点里那颗 `✦` 的俏皮劲被洗得干干净净，只剩 `PRIMARY`；第三，源码注释自承致敬 `Studio Feixen 式双轴落位`（`global.css:731`）的黄块横向 `stamp` 入场动画，在真机浏览时确实有一点盖章的轻快感——可惜「盖章」这个动作本身又在强化「质检合格章」的隐喻。另需校正一个色彩术语：本站 `#f1b014` 并不是「柠檬黄」（lemon/acid yellow 色相在 65–70°），而是色相约 41° 的**琥珀黄 / 工程警示黄**，配藏青与 2px 粗实线，语义上更接近「工业安全标识 / 验收封条」，而不是瑞士海报的明快柠檬黄。

**焦点 2：定位错位——不是冷面幽默，是「审计后台把作品榨干」。**
判断冷面幽默（deadpan）是否成立，只看一条：**框子冷下去的时候，内容有没有被允许热气腾腾地露出来。** 拿牛皮纸档案袋装一张荒诞漫画，是冷面幽默；把档案袋里的漫画也换成文字验收单，那就只是档案局。本站的精选卡没有图（`ProjectCard.astro:18–32` 只有编号、语言、slug、一句话摘要、链接），详情页也没有图，只有 `.facts`（Status / Language / Last push）、英文 topics pill 和 `.claims` README 摘录（`src/pages/p/[name].astro:50–104`）。看看这些「证据」是什么（`src/data/evidence.json`）：Galgame 库的证据之一是 **`PWA install guidance for Chrome, Edge and iOS home screen`**（教用户怎么添加到主屏幕也算作品亮点？）；CS2 赛程的证据是 **`Source data: Liquipedia`**（标注数据来源都能成为一条作品成就）；Galgame 和轻小说最大的卖点明明是美术、立绘、文本氛围与检索手感，这里只剩 `9,077 Japanese titles` 和 `15,047 entries` 的条目数。**「极严肃瑞士图纸 × 二次元内容」原本可以产生极迷人的作者人格**——一个对宅向玩具较真如偏执狂的工程师，这种反差是有魅力的；但前提是图纸里要画出玩具本身。现在页面只展示了偏执，把玩具没收了。结论：对「动漫、视觉小说、游戏」这类视觉驱动内容的作品集而言，**全站零作品视觉不是普通短板，是致命短板（见 P0）**。

**焦点 3：策展与可信度——「一个项目换三张皮」+「仓库镜像冒充策展」。**
5 个 Selected work 席位中 3 个（60%）是内置 Bangumi 条目的媒体浏览/记录 PWA（`site.json:11–13`），而且在 6 列网格里前两张跨 3 列（`01` anime、`02` galgame）、第三张跨 2 列紧跟第二排首位（`03` light novel）（`global.css:351–372`），形成视觉上最抢眼的一片 **L 形同构集群**。其中 `galgame-library` 与 `light-novel-library` 的英文摘要分别是 `Galgame browser and play-log PWA with built-in Bangumi entries.` 与 `Light novel browser and read-log PWA with built-in Bangumi entries.`（`site.json:24–25`）——10–11 个词里只有媒介名和 `play-log / read-log` 不同，**词级重合度超过 80%**；中文版同样只差「Galgame/轻小说」与「游玩/阅读」（`site.zh.json:11–12`）。卡片右上角还 4 次重复同一个 `JavaScript`（前 5 席中 4 个 `language === "JavaScript"`，见 `snapshot.json`），导致外行/招聘方一眼看去就是「这兄弟把一个项目换了三个名字发了三遍」。
同时，策展层在首页下段、Browse 页和详情页翻页器里彻底缺席：22 个非排除仓库中 **13 个 `archived=True`（59.1%）、active 仅 9 个**；active 的 9 个里又塞进 `ui-commercial-critic`、`pwa-kit`、`data-kit` 这类「教别人怎么验收 UI / 共享 PWA 基建 / 共享数据函数」的元工具。真正有视觉与玩心的项目几乎全员躺在归档区：`neon-four2`（赛博霓虹四人 2 解谜，自带 `cyberpunk / parody / toy` topics 且有在线 Demo）在「活跃优先」队列里排 **第 18 / 22**；`webgpu-live-stage`（VRM 虚拟形象舞台）排 **第 16**；`indextts-ryo-recipe`（IndexTTS 角色音色微调）排 **第 13**；`level-forge`（附数织/推箱子三个离线 PWA）昨天还在 push（`2026-12-25`，全仓最近），却也挂着 `archived` 排在第 10。讽刺的是 `about_principles` 写着 `Small tools — One tool per job, kept only if I use it.`（`ui.json:55`），门面却在替一堆已归档的实验仓库办展览。

**焦点 4：中英双版一致性——不是「翻译完套版」这么简单，是「拉丁参数强行统治方块字」。**
中英两版的骨架、组件、间距完全同构（`index.astro` 与 `zh/index.astro` 逐行 diff 仅文案来源不同），这本身是静态站合理的工程复用；问题出在**字体与字距参数没有做中文分轨**：
- CDP `getPlatformFontsForNode` 实测 Windows 下中文首页：`.tagline`（`31.2px`）里 7 个拉丁字符走 `Space Grotesk`、27 个汉字落到 **`Microsoft YaHei`**；`.section h2` 的「精选作品」4 字落到雅黑，而前面的 `01` 落到 `IBM Plex Mono Medium`；`.eyebrow` 的「主入口」、`.stats dt` 的「公开仓库」、`.lede` 的「个活跃 · 个归档」在 mono 栈里全部回退成 **`Microsoft YaHei`**，同时继承 `letter-spacing: 0.48px`（`0.04em`）——12px 的雅黑小字被硬生生拉开 0.48px 字距，装在仿等宽标签框里，像没对齐的机打单据副联。根因之一在 `global.css:58–59`：`--mono` 显式列了 CJK 回退，`--sans` 却只写 `"Space Grotesk", "Helvetica Neue", Helvetica, Arial, sans-serif`，两条栈的 CJK 落点与字距环境完全分叉。
- 拉丁大标题的负字距被原样砸在汉字上：`h1` `letter-spacing: -0.05em`（`global.css:238`）、`h2` `-0.04em`（`:326`）、`.tagline` `-0.03em`（`:256`）。实测 `/zh/browse/` 的 `h1`「分类浏览」为 `152px` 字号、`-7.6px` 字距、文本宽 `578px`——比英文 `Browse`（`492px`）还宽，且 4 个实心方块字被挤压在一起；`/zh/about/` 的「关于」只有 2 个字、文本宽 `289px`，孤零零漂在 `976px` 内容栏里。方块字的字怀与留白逻辑和几何无衬线完全不同，`-0.05em` 对拉丁大写字母是紧凑现代，对汉字是字间打架。
- 「印章」语义在中文版断裂：英文 `.eyebrow` 左边 `XYYKMKEFKE · PRIMARY`、右边黄底 `PORTFOLIO` 因 `uppercase` 呈现对称的双大写标签；中文版左边是 `XYYKMKEFKE · 主入口`（英文大写+中文小字），右边黄块 `作品集`（`uppercase` 对汉字无效，`ui.json:78`），左边一长串、右边三个小汉字缩在黄块里（黄块高仅 `20.38px`），印章的仪式感荡然无存。
- 中文详情页主体仍是英文：实测 `/zh/p/bangumi-anime-library/` `<main>` 内汉字仅 `58` 个、拉丁字母 `206` 个，**CJK 字符占比仅 22%**（中文首页 `<main>` 也只有 `42.8%`，57.2% 是拉丁字母）。h1 是英文 slug `bangumi-anime-library`、topics pill 是英文 kebab-case、Evidence 列表是整段英文原文——它对英文读者友好，对中文读者就是「汉化到一半的英文仓库页」。

**焦点 5：与一流标杆的坐标定位——当前档位：「合格模板」（偏上），未到「有作者性的独立作品集」。**
我联网核实了三个方向的真实官网（均 HTTP 200，非凭记忆空谈）：
1. **纯极客极简 / 手工独立工具方向 — Hundred Rabbits（`https://100r.co/`）**：同样把「离线、自给自足、不依赖外部服务」刻进骨头里，甚至比本站更硬核。核实结果：官网 title 为 `Hundred Rabbits`，描述为 `Hundred Rabbits is a software studio aboard a sailboat.`，进入 `/site/` 即可见其界面图像资源（首页 HTML 引用 20 个 interface 图像文件）。他们证明了一件事：**极简和 0 负担不等于抹掉作品的视觉形象**。他们用高度风格化的像素/线稿图形和鲜明的航海世界观看家，访客一眼就记住「那对住在帆船上的工具极客」；而本站的「离线、落盘」只停留在文字口号。
2. **瑞士平面/编辑设计工作室方向 — Studio Feixen（`https://www.studiofeixen.ch/`，由 `studiofeixen.ch` 301 跳转，HTTP 200）**：这是本站源码亲自点名的致敬对象（`global.css:731`）。实测其官网 meta 描述为 `Studio Feixen is a Swiss multidisciplinary design studio working across various fields...`，首页直接包含 **20 张 `<img>` 作品图**、自研字体交互试用（`Fonts → Just type and press enter.`）与密集的作品封面流。这就是最扎心的对照：**作者想学 Studio Feixen，结果只学走了它的黄块编号和横向盖章动画，把人家立身之本的「作品图像密度与版式表现力」整个漏掉了。** 瑞士设计从 Josef Müller-Brockmann 到当代工作室，网格从来都是装裱内容的骨架，没有人只靠空网格和编号本身当作品。
3. **一线独立交互 / 工具开发者方向 — Rauno Freiberg（`https://rauno.me/`，HTTP 200）**：实测官网文本以本人身份开篇（`Rauno Freiberg is an Estonian interaction designer working with Vercel`），核心栏目是 `Projects`、`Craft`、`Field Notes`。他建立信任靠的不是 152px 的名字和「证据复核」口号，而是「展示你亲手做的东西有多好用、多有细节」。对照之下，本站的 About 页（`AboutBody.astro:10–37`）三节分别是 `Principles`（Local by default / Small tools / Gate-checked）、`About this site`（讲 Astro 快照和字体许可证）、`Colophon`（Runtime / Data / Fonts / Themes）——**三节里没有任何一节在介绍这个人是谁、喜欢什么作品、做过什么有热情的事**。`snapshot.user.bio` 里那句带 `✦` 的 `CS student ✦ ...` 都比整个 About 页更像一个活人。

四档坐标判定：**学生课程作业（否，工程完成度远超）→ 合格模板（当前位置，且是「完成度很高的合格模板」）→ 有作者性的独立作品集（差 2–3 个关键动作）→ 国际一线工作室（尚远）**。差距最核心的一环不在字距或圆角，而在 **「策展与视觉证据缺位」**：现在的页面在展示作品的「生产与验收流水线」，而不是作品本身。

---

## 3. 分级缺陷清单

> 严重度口径遵循 `BRIEF.md`：P0 = 严重破坏可读性/可用性或架构红线；P1 = 明显损害专业感/层级/效率；P2 = 精修级微差与不一致。其中 P0-1 的「可用性」指**作品集的核心用户任务（不跳出站点即可看见并识别作品）被阻断**，并非声称命中工程红线 A–D（A–D 实测均未命中）。

### [P0] [实证确认] [N06, N08, N02] 全站 `<main>` 零作品视觉：51 个页面没有任何界面截图、封面或项目图形，把视觉系作品全部降维成文字仓库行

- **位置与选择器**：全站所有页面 `main`；精选卡 `.cards > .card`（`src/components/ProjectCard.astro:18–32`）；详情页 `.detail-head` 之后区域（`src/pages/p/[name].astro:50–104`、`src/pages/zh/p/[name].astro:54–108`）。
- **证据**：
  - 实测 `<main>` 内 `img, svg, picture, canvas, video` 元素总数：英文首页桌面/移动、中文首页桌面/移动、英文详情页、中文详情页**全部为 `0`**；5 张 `.card` 的 `querySelectorAll("img,svg,video,canvas").length` **逐张均为 0**。
  - `ProjectCard.astro:18–32` 模板里根本不存在媒体插槽，只有 `.card-top`（`.card-num` 深蓝底黄字编号 + `.card-lang` 语言文字）、`h3`（仓库 slug）、`.card-summary`、`.card-links`；`p/[name].astro:50–104` 与 `zh/p/[name].astro:54–108` 的详情页只有标题、摘要、链接、`.facts`、`.pill` 和 `.claims`。
  - `metrics.json` 实测桌面 5 张卡高 `225px`（前 2 张）与 `248px`（后 3 张），中文版清一色 `225px`；每张卡内部 100% 是文字与边框。全站唯一带图形设计感的品牌卡片 `public/og-card.png`（已直接目视）也只存在于社交 meta 标签里，正文看不到，而且它本身也只是一张「24/07 数字报表卡」，没有任何项目画面。
  - 进一步核实内容侧：这三个 Bangumi 库在 `ui-commercial-critic/references/archetype-blueprints.md:8–100`（原型 1，明确点名适用 `bangumi-anime-library / galgame-library / light-novel-library`）里被定义为**媒体与条目检索 PWA**，蓝图规定 `.media-card` 必须有 `aspect-ratio: 3/4` 的封面 `<img>`（`archetype-blueprints.md:69–70, 93`）。也就是说，连作者自己的 UI 审查参照系都知道这类产品的本体是「封面媒体墙」，可作品集却连一张封面都不肯放。我还核查了 GitHub 上 `bangumi-anime-library`、`galgame-library`、`neon-four2`、`cs2-schedule` 的 README，里面同样没有任何 `![]()` 或 `<img>`——作品页的证据机制（`evidence.json`）只校验文字声明，从机制上就没给「图像证据」留位置。
- **为什么这是审美问题**：格式塔心理学中「识别而非回忆」（`N06`）是图形识别对纯文字的基本碾压。`bangumi-anime-library` 这 21 个连字符拉丁字母对访客是一个必须读完、记住、再去想象其样子的抽象符号；一张 3:4 的番剧封面网格截图则是 50 毫秒即可识别的视觉整体。更关键的是**品类语义错位**：动漫、Galgame、轻小说、VRM 舞台、生成艺术，这些作品的审美价值本来就储存在色彩、构图、角色与界面质感里。把它们的视觉皮肤剥掉、只留藏青边框和文字，等于把画展办成了一份展品运输清单——不是克制，是让内容丧失感官证据，访客只能相信作者的形容词，而页面上连形容词都写得很克制。品牌信任一旦只能靠 `Gate-checked` 自我声明来维持，就已经输了。
- **修复建议（0 JS 约束内）**：
  - 不动 0 JS、不换字体、不改色板。在构建期（Node 脚本或离线脚本，非浏览器运行时 JS）用 Playwright 给重点项目的在线 Demo 截真实界面图，导出静态 WebP/AVIF（单张控制在 40–80KB），存到 `public/media/<project>/cover.webp`，在 `site.json` 增加可选字段 `"media": { "src": "...", "alt": "...", "ratio": "16/10" }`（数据驱动、无图项目安全回退）。
  - `ProjectCard.astro` 在 `.card-top` 之前（或替代纯编号行）渲染 `<img src={...} alt={...} width="640" height="400" loading="lazy" decoding="async">`，外层设 `aspect-ratio: 16 / 10; overflow: hidden;` 与细边框 `1px solid var(--line)`，把 `.card-num` 缩小叠加在图左上角（保留现有黄色/藏青 token）。显式 `width/height` + `aspect-ratio` 保证零 CLS（`[A05]`）。
  - 详情页在 `.detail-head` 与 `.facts` 之间插入一张主界面图（`loading="eager"` 首图 + `fetchpriority="high"`），需要多张时用静态纵向图组（不要上 JS 轮播；若用 `<details>` 放补充图需配 summary 44px 热区）。**副作用与风险**：页面会增加静态图片请求与全页高度（首屏卡片变高，桌面首屏能看到的卡片数会减少），必须用克制的 `aspect-ratio` 裁切与压缩体积控制；最重要的是截图本身必须挑界面状态最好的一帧（有封面数据、有真实条目，不要截空库），否则从「零图」变成「简陋 UI 截图展」会更糟。

### [P1] [实证确认] [G02, G01, N08, H02] Selected work 60% 席位被同构 Bangumi PWA 占据，文案重合超 80%，形成「一项目三皮」的策展灾难

- **位置与选择器**：首页 `#selected .cards` 第 1–3 张 `.card`（`src/pages/index.astro:17, 61–78`、`src/pages/zh/index.astro:18, 62–79`）；数据源 `src/data/site.json:10–16, 23–25` 与 `src/data/site.zh.json:10–12`；网格规则 `src/styles/global.css:351–372`。
- **证据**：
  - `site.json:10–16` `featured` 前 3 项固定为 `bangumi-anime-library`、`galgame-library`、`light-novel-library`。
  - 摘要原文（`site.json:23–25`）：`Bangumi anime library — browse, search, keep a watchlist; installs as an offline PWA.`、`Galgame browser and play-log PWA with built-in Bangumi entries.`、`Light novel browser and read-log PWA with built-in Bangumi entries.`——第 2、3 条仅媒介词和 `play-log/read-log` 不同。中文对应为 `Galgame 浏览与游玩记录 PWA，内置 Bangumi 条目。` 与 `轻小说浏览与阅读记录 PWA，内置 Bangumi 条目。`（`site.zh.json:11–12`），差异率不足 20%。
  - 实测桌面卡片几何：第 1、2 张 `grid-column: span 3`（并排占满第一排，各高约 `225px`），第 3 张 `span 2`（第二排最左格），三者在视觉上组成一个连续封闭的 **L 形邻接块**；5 张卡中 4 张 `.card-lang` 显示一模一样的 `JavaScript`（只有第 5 张 `cyber-egg-memo` 是 `TypeScript`）。
  - 三者共享同一套基建叙事（`site.json:29–30` 的 `data-kit` 摘要自承 `one source synced into three repos`——一份数据层源码同步进三个仓库）。也就是说这 3 个仓库本来就是同源架构的 3 个媒介实例，却被当成 3 个独立作品并列展示。
- **为什么这是审美问题**：格式塔「相似性」原则（`G02`）指出，外形、色彩、排版、结构完全一致的单元会被知觉系统自动归组为「同一类重复项」。当这 3 个单元还拥有高度雷同的句子（`... browser ... PWA ... built-in Bangumi entries`）时，观者的知觉判断会立刻从「作者做了 5 件不同的作品」跳转为「作者用模板批量复制了仓库」。策展的本质是**用取舍表达作者的价值排序**：把 60% 的黄金展位给了同源三连体，却把 `neon-four2`（霓虹解谜）、`webgpu-live-stage`（虚拟舞台）、`table-diff`（可视化 diff GUI）这些在形态、媒介、技术上千差万别的作品排除在精选之外，等于主动抹平自己的能力光谱。对招聘方而言，作品多样性（diversity of work）在首屏后的第一屏就被自我证伪了。
- **修复建议（0 JS 约束内）**：
  - 两条路二选一（都在 `site.json` 数据层解决，不改 0 JS 架构）：
    - **方案 A（推荐，把弱点转成叙事）**：将 3 个 Bangumi 库合并为 **1 张「合集策展卡」**（例如标题写「Bangumi 媒体库系列：动画 · Galgame · 轻小说」，卡片内放一张三联界面拼图或并排三张窄封面，文案讲「同一套本地优先数据层与离线缓存架构，在动画追番、视觉小说与轻小说三种媒介上的三次落地」），详情入口指向一个静态合集段落或主项目页并列出其余两个姊妹项目链接。这样「一个代码库换三个皮」瞬间反转成「**一套架构跨三种内容品类的复用能力**」，这才是工程师真正值得炫耀的策展故事。
    - **方案 B**：Featured 只保留 `bangumi-anime-library`（或三者中数据与完成度最强的一个）1 席，另外腾出的 2 席给视觉与交互形态反差最大的项目，例如 `neon-four2`（解谜玩具，有 `has_pages=true` Demo）和 `level-forge`（谜题关卡工厂，有 `has_pages=true` Demo）或 `gameshot-vault`（游戏截图封面画廊）——注意后者当前 `archived=True`，策展文案应写清「已封存的实验，核心机制仍可体验」，不要让访客误以为是烂尾楼。
  - 同步修改 3 个项目的摘要策略：摘要不要重复罗列「PWA + Bangumi 条目 + 浏览记录」（这是它们的共同点，放到系列说明里讲一次就够），精选卡上应写**每一款独有的差异点**（例如 Galgame 库强调 `9,077` 部日文书库与 VNDB/Bangumi 双源——`evidence.json` 里已有这条硬数据，比「内置 Bangumi 条目」具体得多）。
  - **副作用与风险**：合并合集卡会改变现有 `.cards` 5 卡（2+3）网格节奏，若改成 4 卡建议直接改为 `repeat(2, 1fr)` 两列对称网格（删掉 `:nth-child(1)/(2)` 特殊跨列），不要留 3+1 的别扭空位。降低某项目曝光对作者本人可能有情感成本，需要其接受「门面不是平均主义」。

### [P1] [实证确认] [H02, N08, N02] 「All projects」与 Browse / 翻页器原封照搬 GitHub 生命周期：13 个归档项无分隔平铺、精选重复倒灌、访客被带进封存仓库

- **位置与选择器**：首页 `#all .repos`（`src/pages/index.astro:18–21, 81–111`、`src/pages/zh/index.astro:19–22, 82–112`）；详情页 `.pn` 前后翻页（`src/pages/p/[name].astro:27–31, 106–109`、`src/pages/zh/p/[name].astro:28–32, 110–113`）；分类页 `.browse-grid`（`src/components/BrowseBody.astro:30–80`）。
- **证据**：
  - `snapshot.json` 剔除 3 个 `site.exclude`（`site.json:17–21`）后共 22 个仓库：`active` 9 个，`archived` **13 个（59.1%）**；`has_pages` 为 true 的非排除仓库为 8 个（其中 `level-forge`、`neon-four2`、`local-sync` 3 个已归档项目也有 Pages Demo）。
  - `index.astro:21` `ordered = [...active, ...archived]`，模板 `:84–110` 用一个 `<ol class="repos">` 连续渲染 `.repo-num` `01`–`22`，**active 与 archived 之间没有任何分组标题或分隔线**，只有 `.lede` 一句 mono 小字 `9 active · 13 archived · newest first`（`ui.json:19`）和行内小胶囊 `.tag-archived`。而 `01`–`22` 的连续序号在视觉上暗示「第 1 名到第 22 名的总排名」，实际只是「先按活跃分桶、桶内再按 push 时间」的索引号。
  - 精选 5 个项目没有从 `#all` 去重，全部再次出现在下方 22 行列表中（例如 `bangumi-anime-library` 既是精选卡 `01`，又在下方 `.repos` 里以长英文 slug 重复出现一次）。
  - 详情页 `.pn` 翻页器（`p/[name].astro:27–31`）在全部 22 个项目（含 13 个归档）上取模循环。访客从精选卡点 `next →`，会按 `pushed_at` 顺序进入其他项目，翻几页后跌入 `archived` 的 `agent-guard`、`genart-runtime` 等实验仓库，翻页链接上**没有任何归档状态提示**。
  - 实测排序位置（按 `index.astro:19–21` 逻辑对 `snapshot.json` 实算）：`webgpu-live-stage`（VRM 舞台）总序第 16、`indextts-ryo-recipe`（TTS 微调）第 13、`neon-four2`（霓虹解谜）第 18、`genart-runtime`（生成艺术）第 20；而 active 第 1–4 名里包含 `evolve-compiler`、`ui-commercial-critic`、`pwa-kit` 这类底层编译器/UI 审查器/PWA 基建（外加第 7 名 `data-kit`）——**首页前 10 行项目里，通用基建与元工具占了一半**。
- **为什么这是审美问题**：作品集和仓库列表的本质区别在于**作品集是策展（curation），仓库列表是库存盘点（inventory）**。GitHub 的 `archived` 是「维护者停止维护此仓库」的工程状态，不是「这件作品不值得看」的审美判决——`neon-four2` 归档了，但它的解谜创意和霓虹视觉依然完整好玩，甚至比未归档的 `pwa-kit`（CI 模板仓库）更能代表作者的创造力。把维护状态直接当作信息架构主轴，再配上一视同仁的 `01–22` 编号与横线行，传递出的潜台词是「**我这里是一个 GitHub 组织的只读镜像站**」。这种设计让主人在访客眼里从「创作者」降格成了「仓库管理员」；加上 59% 的归档占比和逐条 `archived` 标签，整体氛围不可避免地滑向「项目坟场导览」。
- **修复建议（0 JS 约束内）**：
  - 把「作品策展分类」与「GitHub 仓库状态」解耦：在 `site.json` 给每个项目加显式 `"tier"` 或 `"category"`（如 `"showcase"` 主打作品 / `"toy"` 玩具与实验 / `"infra"` 基建与工具链），不再让 `archived` 单独决定首页视觉命运。对 `archived` 但有完整 Demo 的玩具（`neon-four2`、`level-forge`），在首页照常展示 Demo 链接，归档信息降为详情页 facts 里的一行小字即可（仓库是否只读是维护事实，不该印在作品封面上当纹身）。
  - 首页 `#all` 改为 **2–3 个带明确小标题的静态分组**（例如 `01 作品与玩具` / `02 工具链与共享基建`），或在 active 与 archived 之间插入带 `<h3>` 的显式分组标题并重置各组编号（避免 01–22 连续假排名）；13 个归档项若保留在首页，用原生 `<details>` 包裹（`<summary>` 写明「已归档的实验与早期仓库（13）」，设 `min-height: 44px` 与清晰 `:focus-visible`，纯 HTML 键盘原生支持，符合 0 JS；缺点是多一层点击，归档项默认折叠后页内查找在部分浏览器需先展开，故建议归档项仍留在 `/browse/` 可检索）。
  - 精选项目若在下方列表重复出现，可在 `#all` 标题旁用一行说明「含上方精选」，或直接在 `#all` 排除已精选项并把标题改成 `More projects / 更多项目`。
  - `.pn` 翻页器改为在**同一策展分组内**循环，并给归档项目链接加上 `（已归档）` 后缀文字。
  - **副作用与风险**：修改分组后 `snapshot.json` 的 push 时间排序只在组内生效，作者若习惯按最近提交总览全部动态，可能觉得「不够新鲜」——但作品集本来就不是 GitHub 动态流，想要新鲜度应该留到 `/browse/` 去承担。

### [P1] [实证确认] [N02, N08, G04, N04] 「极客审计话术 + 工业警示色印章 + KPI 大数字」把人格抽干，且核心统计数字同页口径打架

- **位置与选择器**：`.eyebrow`（`index.astro:36`、`zh/index.astro:37`）、`.tagline-sub` / `.tagline2`（`index.astro:41–42`）、`.stats`（`index.astro:45–58`）、详情页 `.claims` 与 `.evidence_lede`（`p/[name].astro:91–103`、`zh/p/[name].astro:95–107`）、About 页 `.about-body`（`AboutBody.astro:8–37`）；文案在 `src/data/ui.json:11–19, 30–31, 47–62` 与 `site.zh.json:8`。
- **证据**：
  - 实测首屏纵向布局（1440×900，`metrics.json` 与自跑 Playwright 一致）：`.eyebrow`（37px 高、1px 藏青描边白底框 + 黄底印章）占 `y=121–158`；152px `Deckard` 占 `182–321`；2px 藏青顶线的 `.hero-copy` 占 `357–500`；2px 藏青顶线的 `.stats` 占 `544–673`；然后 `.section h2` 又是一条 2px 藏青顶线加黄块 `01` 占 `769–836`——**从页顶到第一张作品卡之前，连续出现了 3 条 2px 藏青粗横线与两套编号色块**（`y=856` 才出现第一张卡，桌面首屏 900px 高度里卡片只露出 44px 的顶边！）。
  - 移动端 390×844 更夸张：`.stats` 在 `@media (max-width: 640px)` 下变成三行竖排（`global.css:641–651`），实测总高 **`307px`**（`top=553–860`），`#selected h2` 被推到 `y=940`，第一张作品卡顶部落在 **`y=1013px`**——**用户在首屏 844px 视口内连一张作品卡的边都看不到，整屏看到的是 25、8、2022 三个仓库元数据数字**。
  - 口径自相矛盾：`.stats` 的 `Public repos` 取自 `snapshot.user.public_repos = 25`（GitHub 账号全部公开仓库数），而 `.stats` 的 `Live demos = 8` 与下方 `.lede` 的 `9 active · 13 archived` 取自排除 `site.exclude` 3 个仓库后的 `projects`（共 22 个）（`index.astro:18–22, 27, 48, 52`）。于是一个主打 `gate-checked`、`evidence`（门禁校验、逐字核实）的网站，在同一页上写着 `Public repos 25` 和 `9 active + 13 archived = 22`，没有任何一行解释另外 3 个仓库去哪了。
  - Evidence 选句跑偏（`evidence.json`）：`cyber-egg-memo`（AI 额度记账本）的两条证据是 `Up to 7 local snapshots with SHA-256 verification before restore` 与 `Local IndexedDB storage first`——普通访客连 SHA-256 恢复校验都看不懂这账本到底长什么样、怎么用；`cs2-schedule` 的证据是 `Source data: Liquipedia` 和 `Data scraped at build time into static JSON — zero framework at runtime`（实现方式，不是看球体验）。`.claims li::before` 还用赭色小方块 `■` 做列表符号（`global.css:867–873`），视觉语言完全就是「测试通过项 checklist」。
  - About 页（`AboutBody.astro:10–37`）正文与原则全部在讲「本地磁盘 / 小工具 / 门禁校验」和「Astro 7.5.3 · 静态 · 0 JS / Space Grotesk 与 IBM Plex Mono（OFL 1.1）」（`ui.json:59–62`），没有一个字提到作者本人、创作动机或个人趣味；而 `snapshot.json` 里现成的 `bio`（`CS student ✦ Building a profile that rebuilds itself offline...`）完全没被用上。
- **为什么这是审美问题**：尼尔森 `[N02]` 要求「贴近真实世界、说用户的语言」，而本站的首屏语言是**写给 CI 机器人看的**。`PRIMARY`、`GATE-CHECKED`、`Evidence`、`Offline, gate-checked, disk-saved`（`site.json:8`）叠加在一起，会让第一次来访的人产生严重的定位困惑：这是一个做工具的开发者主页，还是一个通过 ISO 质量认证的安全软件公司官网？品牌信任不是靠反复声明「我通过门禁了」建立起来的——**过度强调审计，反而暗示作者对自己的作品魅力缺乏自信，只能拿工程严谨当挡箭牌。** 大数字看板 `.stats` 更是纯粹的模板惯性（`G04`）：真正的一线工作室不会把「注册年份 2022」放大成 64px 的数字 KPI，因为这既不能证明实力又占据黄金视口，还把移动端的作品卡挤到第二屏以下。同页 `25` vs `22` 的数字矛盾则直接戳破「逐字核实、门禁校验」的人设——连自家首屏数字的分母都没对齐，凭什么让访客相信你的门禁？
- **修复建议（0 JS 约束内）**：
  - **撤掉或重构 `.stats` KPI 条**（首选）：把 3 格大数字换成一栏简洁的人话创作自述（用 `site.tagline` 或新写的 2 句有温度的 bio，把 `CS student ✦` 背后的真实身份与「为什么给 Galgame 和 CS2 写离线工具」讲出来）。若想保留数字，必须统一分母并说明含义（例如 `22 个项目收录 · 8 个可直接在线试玩`——两个数字都来自同一 `projects` 集合，`22` 和 `8` 天然可互相解释），坚决删掉 `GitHub 注册于 2022` 这一无效指标；移动端保持一行紧凑横排或内联文本，禁止竖排撑出 307px。
  - **去掉 `PRIMARY` 和 `PORTFOLIO` 自指印章的模板套话**：`.eyebrow` 保留为一条轻量文字眉标即可（去掉白底边框大横条与右侧黄底印章，或让黄块只保留在真正有章节编号的 `.idx` 上），左侧文案从「handle + primary」改为真实的领域签名（例如 `Deckard — Local-first tools & tiny games` / `Deckard · 本地优先工具与小玩具`）。黄色 `#f1b014` 保留给 CTA hover、章节序号和重点标记，不要在眉标上盖一个写着「作品集」三字的公章。
  - **重写摘要与精选证据的选句优先级**：`evidence.json` 的机制（逐字匹配 README）很好，继续保留，但在详情页把「体验型证据」排在前面、把「实现/基建型证据」降后；对 `cyber-egg-memo` 这类证据全是 SHA-256/IndexedDB 的项目，优先在 `site.summaries` 或详情页导语里补一句人话解释（「给多个免费 AI 额度做本地记账与到期提醒的小账本」），Evidence 仅作附证，并在导语文案里写清「以下摘自项目 README 原文」以保留 `[N02]` 可读性。About 页把第 02 节 `About this site`（建站技术细节）压缩成 Colophon 里的一行，腾出位置写一段真正的作者自述（用回 `CS student ✦` 的真实口吻，允许一点点个性符号出现）。
  - **副作用与风险**：弱化 `gate-checked` 话术会降低页面目前那种冷峻的「极客纯粹感」，作者可能舍不得——但这是定位取舍：你想招「做可靠工具的工程师」，严谨应该通过作品界面里的细节和干净的信息层级来体现，而不是把口号刷在门头上。

### [P1] [实证确认] [G02, N02, H02] Browse 页是仓库管理视角的索引，且 24 个 topic 标签做成不可点击的「伪胶囊控件」

- **位置与选择器**：`/browse/` 与 `/zh/browse/`（`src/pages/zh/browse.astro:14–18` 引入的 `BrowseBody`）：`src/components/BrowseBody.astro:32–91`；样式 `.pill`（`global.css:436–444`）与 `.browse-block`（`:906–936`）。
- **证据**：
  - `BrowseBody.astro:32–35` 第一组按 `Active` / `Archived`（维护状态）分组；`:61–80` 第二组按编程语言 `HTML / JavaScript / Python / Rust / TypeScript` 分成 `.browse-block` 卡片，里面只列 `r.name` 和语言/归档标记，**没有摘要、没有图像、没有一句话解释这项目是干什么的**（`:48–53` 与 `:69–74`）。
  - `:83–90` 第三组 `By topic` 把 `topTopics`（`.slice(0, 24)`，`:27–29`）渲染为 `<span class="pill">{topic} · {list.length}</span>`——**全部是 `<span>`，不是 `<a>`，没有任何链接或锚点**；但 `.pill` 样式给了 `1px solid var(--line)` 边框、`4px` 圆角、`IBM Plex Mono` 字号，长得和可点筛选标签一模一样。用户看到 `pwa · 7` 想点进来看这些 PWA，点下去毫无反应。
  - 这些 topic 名全是 GitHub 原始英文 tag（如 `procedural-generation`、`release-gate`、`compute-shader`），中文页 `/zh/browse/` 也原样显示英文。
- **为什么这是审美问题**：`G02`（相似性与可供性，affordance）要求长得像按钮/胶囊的元素必须可交互；给纯文本套上边框圆角胶囊再附上计数 `topic · N`，就是在视觉上承诺「点我可以过滤」，结果交付一个死标签——这比不放标签更伤专业感，显得像「抄了筛选栏的皮，忘了接交互」。同时，「按语言 / 按活跃归档状态」是典型的**维护者索引维度**（作者自己找代码去哪个仓库改），不是访客认知作品的维度（访客按「动漫/游戏/生成艺术/效率工具」理解世界）。这让 Browse 页彻底沦为 `grep` 的可视化版本。
- **修复建议（0 JS 约束内）**：
  - 立即消除伪可供性：如果不想做跳转，把 `.pill` 的边框和圆角去掉，改成普通逗号分隔的 mono 文本或点分隔列表（`.topic-inline`），让它看起来就是文本而不是按钮；更好的做法是用纯静态锚点链接 `<a class="pill" href={...}>` 跳到页面对应的静态分组小节（或者生成 `/browse/topic/<topic>/` 静态页，Astro `getStaticPaths` 零 JS 完全支持），实现真正可点的主题导览。
  - 在 Browse 页增加面向访客的「按领域浏览」静态分组（动漫与文字媒介 / 游戏与电竞 / 生成艺术与 WebGPU / 开发工具与基建），复用 `site.summaries` 给每个列表项补一行简短摘要，而不是只丢一个仓库 slug。
  - **副作用与风险**：新增静态主题页会增加页面数（当前 51 页会变多）和构建配置；如果不想加页面，用页内锚点 `#topic-...` 即可零新增页面。去掉部分 `.pill` 边框会让页面少一点点「标签墙」装饰感，但换来的是诚实与可点击性。

### [P1] [实证确认] [G04, N04] 中文版未做字体与字距分轨：汉字套拉丁负字距、中文回退雅黑混进 mono 标签，呈现「汉化不完全」质感

- **位置与选择器**：`:root --sans / --mono`（`src/styles/global.css:58–59`）、`h1`（`:233–239`）、`.tagline`（`:251–258`）、`.section h2`（`:317–328`）、`.eyebrow`（`:212–231`）、`.stats dt`（`:293–299`）、`.lede`（`:342–347`）、详情页 `.detail-head h1`（`:795–799`）；页面 `src/pages/zh/index.astro:31, 37–43`、`src/pages/zh/browse.astro:15–16`、`src/pages/zh/p/[name].astro:55`。
- **证据**：
  - CDP `getPlatformFontsForNode`（1440×900 Windows Edge）实测：`/zh/` 的 `h1` `Deckard` 用 `Space Grotesk`（7 字符）；`.tagline` 中 7 个拉丁字符用 `Space Grotesk`、27 个汉字用 **`Microsoft YaHei`**；`.eyebrow span:first-child` 中 13 个拉丁/符号字符用 `IBM Plex Mono`、3 个汉字「主入口」回退 **`Microsoft YaHei`**；`.stats dt`「公开仓库」4 字全部 **`Microsoft YaHei`**（却继承 mono 栈 + `0.48px` 字距）；`.lede` 中 11 个数字/符号用 `IBM Plex Mono`、13 个汉字回退雅黑。
  - 字距实测：`/zh/browse/` `h1`「分类浏览」`fontSize: 152px`、`letterSpacing: -7.6px`（`-0.05em`）、`textW: 578px`；英文 `/browse/` `Browse` 为 `152px`、`-7.6px`、`textW: 492px`；`/zh/about/`「关于」`textW: 289px`（内容栏宽 976px）。`.section h2`「精选作品」`32px` 配 `-1.28px`（`-0.04em`）；`.tagline` `31.2px` 配 `-0.936px`（`-0.03em`）。
  - 印章不对称实测：中文 `.eyebrow` 左 span 文本 `xyykmkefke · 主入口`（经 `uppercase` 变为 `XYYKMKEFKE · 主入口`）高 `19.19px`，右黄块 span 文本 `作品集` 高 `20.38px`；英文版对应为 `XYYKMKEFKE · PRIMARY` 与 `PORTFOLIO`。`text-transform: uppercase` 对汉字无作用，左英文大写、右中文常规体混排。
  - 硬编码漏管：`zh/index.astro:43` 直接写死中文 `<p class="tagline2">快照驱动 · 离线重建</p>`（英文 `index.astro:42` 也写死 `Snapshot-driven · rebuilt offline`），没有进 `ui.json` 双语字典。
  - 详情页 h1 断词：`.detail-head h1` 是 `overflow-wrap: anywhere`（`global.css:798`）+ 44.8px 移动端字号，实测移动端 `bangumi-anime-library` 高 `82px`（`lineHeight 41.216px`，折为 2 行，见 `metrics.json` `en-detail-mobile` / `zh-detail-mobile`），长 slug 存在从单词中间硬劈开折行的风险；详情页 zh 内容 CJK 占比仅 `22%`。
- **为什么这是审美问题**：国际一线的简体中文作品集（以及真正懂双语排版的瑞士工作室）处理 CJK 的第一纪律是**拉丁与汉字分开设字距、字重与字体回退**：拉丁几何无衬线用负字距收紧字腔，汉字本身是等宽方块网格，字面率已经很高，`-0.04em` 会让相邻汉字的笔画接近粘连，视觉发闷；而 `0.04em` 的 mono 字距是给等宽字母留呼吸缝的，放到 12px 雅黑汉字上会让原本就小的字显得稀疏漂浮。当用户看到「152px 微软雅黑粗体『分类浏览』」时，它呈现出的是 Windows 系统弹窗标题放大 10 倍的质感，而不是 Space Grotesk 那种几何雕塑感——**英文版的「国际化高级脸」和中文版的「系统雅黑翻译件」之间，差的就是这一层 `:lang(zh)` 字体排印规则。**
- **修复建议（0 JS 约束内）**：在 `global.css` 末尾增加集中的 `:lang(zh)`（或 `[lang="zh-CN"]`）排印覆盖块，不碰自托管字体文件、不引入外部 CJK 字体：
  - 统一 CJK 字体变量：定义 `--cjk: "PingFang SC", "Hiragino Sans GB", "Noto Sans SC", "Microsoft YaHei", sans-serif`，`[lang="zh-CN"]` 下将 `--sans` 补为 `"Space Grotesk", var(--cjk)`，正文中文与拉丁基线更可控。
  - 字距归零：`[lang="zh-CN"] h1, [lang="zh-CN"] .section h2, [lang="zh-CN"] .tagline { letter-spacing: 0; }`（详情页英文 slug h1 保持负字距，但中文 browse/about h1 设为 `0`，超大标题也绝不小于 `-0.01em`）。
  - mono 区中文剥离字距与大写：`[lang="zh-CN"] .eyebrow, [lang="zh-CN"] .stats dt, [lang="zh-CN"] .facts dt, [lang="zh-CN"] .lede { font-family: var(--mono), var(--cjk); letter-spacing: 0.01em; text-transform: none; }`（`text-transform: none` 防止中英混排时同一眉标里一半大写一半不大写；或英文部分单独包 `<span lang="en">` 保留大写，中文部分用无衬线正常字距）。
  - 收敛中文眉标结构：把 `.eyebrow` 改为单一来源标签（如 `Deckard · 中文站` 或 `本地优先工具作品集`），不再硬凑左右两栏「假印章」，消除左长右短失衡。
  - 详情页中文 slug h1 允许按连字符断词：在模板里把 `name` 中的 `-` 后插入零宽空格（`name.split('-').join('-\u200b')`），让浏览器优先在连字符后折行，而不是从 `bangumi-anime-librar` / `y` 中间劈开。
  - 把 `zh/index.astro:43` 与 `index.astro:42` 的 `tagline2` 下方那行收进 `ui.json`。
  - **副作用与风险**：中文负字距归零后，152px「分类浏览」宽度会从 `578px` 略微增宽（约 4×7.6 ≈ +30px 到 608px，仍在 976px 栏内；移动端 67.2px × 4 ≈ 269px，也在 350px 栏内，不会溢出）；去掉 `.eyebrow` 大写会让中文页眉标少一点点「硬朗感」，但更干净自然。

### [P2] [实证确认] [N04, N01] 社交门面 `og-card.png` 拼写断裂且数据严重过期，与站点当前版本对不上

- **位置与选择器**：`public/og-card.png`（社交分享 meta 图片，已直接目视图片本身）。
- **证据**：用 `inspect_images` 直接载入并目视确认 `public/og-card.png` 画面：
  - 左上眉标文字显示为 **`XY YKMKEFKE · PRIMARY`**——handle `xyykmkefke` 在第 2 和第 3 个字母之间多了一个空格（变成了 `XY YKMKEFKE`）！
  - 右侧深蓝卡片大字写着 **`24/07`**（小字 `REPOS / LIVE DEMOS`），底部写着 **`xyykmkefke.github.io · 24 repos · 7 live demos`**，右下角版本号 **`v0.4`**。
  - 而当前站点快照（`snapshot.json` `user.public_repos` 与 `index.astro:22` 实算）是 **`public_repos = 25`、非排除 live demos = `8`**，`BRIEF.md` 标明当前版本已是 **`v0.5.11`**。左上角的版式与当前网页 `.eyebrow` 也不是同一套。
- **为什么这是审美问题**：`og:image` 是别人把链接贴进微信、Telegram、Discord、X 时第一眼看到的「品牌封面」。在这个封面上，自家 GitHub ID 被劈开多了一个空格、数字是上一个版本的、版本号停在 v0.4——一个把 `gate-checked`（门禁校验）挂在嘴边的品牌，自己的社交分享封面却漏过了最基础的校对门禁。这比页面里某个标签不好看更伤信任，因为它是站外传播的「第一印象物证」。
- **修复建议（0 JS 约束内）**：在构建脚本（Node + Playwright 截图，纯离线构建步骤，不属于运行时 JS）里直接从当前页面模板或专用 OG 模板生成 `og-card.png`，并加两条构建断言：`assert(!text.includes("XY YKMKEFKE"))` 与 `assert(ogRepos === snapshot.user.public_repos && ogDemos === liveDemos)`；顺手把画面上的编号大字从纯 `24/07` 仓库报表改成一句作品标语或三联项目小封面缩略图（与 P0 的媒体资源复用），让社交分享卡先展示作品，而不是先展示仓库计数。风险：极低，只需重新构建生成一次。

### [P2] [实证确认] [G04, N08] 精选滚动入场动画把整卡文字做透明度渐显，正常动效下阅读内容经历「半透明加载态」

- **位置与选择器**：`src/styles/global.css:727–752`（`.section h2`、`.card`、`.idx`、`.card-num` 的 `animation: rise` / `stamp` 与 `animation-timeline: view()`）。
- **证据**：`global.css:727–730` 给 `.card` 设置 `rise 0.45s linear both`（`opacity: 0 → 1`），`:732–735` 给 `.card-num` 单独设置 `stamp 0.45s`，`:742–750` 又用 `animation-timeline: view()` 覆盖为随滚动区间 `entry 0% entry 60%` 推进的动画；`BRIEF.md` 亦明确说明正常动效拍摄的 `*-full.png` 里视口外卡片接近透明，并提供了 `en-home-desktop-selected-natural.png` / `zh-home-desktop-selected-natural.png` 作为自然滚动视口参考；`metrics.json` 中部分卡片 `opacity` 非 1 亦源于此。已核实其具备完整的 `@media (prefers-reduced-motion: reduce)` 降级（`global.css:754–773`），故不构成无障碍硬伤，定为 P2 精修项。
- **为什么这是审美问题**：作品集卡片的核心信息是「标题 + 摘要」的阅读清晰度。滚动驱动动画绑定在整张 `.card` 容器上，等于让整段文字在用户阅读动作发生的同时改变透明度；对文字型卡片而言，内容在半透明状态下与纸白底 `#eef3fa` 对比度降低，读起来像没加载完。「瑞士编辑感」的高级感来自稳定、干脆的版面落位，而不是每张文字卡都像 loading 一样淡入——更何况真正该动起来的应该是作品图，现在没图，只能让边框和数字空转。
- **修复建议（0 JS 约束内）**：保留 `prefers-reduced-motion` 现状，把 `animation-timeline: view()` 的作用对象从整张 `.card` 收窄为纯装饰元素（或仅保留 `.idx` 的轻量位移、去掉 `.card` 整卡的 `opacity` 渐显），让卡片文字与链接始终 `opacity: 1` 即时可读；若未来按 P0 加了封面图，可只对 `.card` 内的媒体层做极轻微的 `transform: translateY(8px)` 位移而不动文字透明度。副作用：去掉整卡淡入后滚动过程会更「素」，但阅读确定性和「印刷品落版」感会明显提升。

---

## 4. 反方辩护：哪些批评是「矫情」或不应改的

为了让批评变成把好东西一起砸烂，以下 5 条我明确**反对改**，或认为机械套用审查公理会帮倒忙：

1. **反对推翻藏青 `#102948` + 琥珀黄 `#f1b014` + 纸白 `#eef3fa` 色板，也反对套用 `design-tokens.md` 的圆角阴影/毛玻璃 SaaS 模板去「现代化」它。** 有人批评「藏青+黄太老气、像工程安全帽」，就想换成紫蓝渐变、奶油色 + 柔和灰阴影——那只会把它从「审计后台」推入另一个更拥挤的 AI 模板坑。`#f1b014` 暖黄配 `#102948` 深青在浅色 `#eef3fa` 底上的识别度与对比基础是好的，且是 `BRIEF.md` 锁定的品牌连续性资产。同理，`design-tokens.md:53` 的 12px 圆角、`--shadow-e1` 投影、`backdrop-filter` 毛玻璃胶囊（`archetype-blueprints.md:31–33`）是给工具型 SPA 准备的；把这个站现有的 2px 藏青结构线、平涂色块和 `.idx` 方块改成圆滚滚的毛玻璃卡片，才会真正杀死它仅存的一点建筑感。**要改的是「盒子里装什么」，不是把盒子换成廉价礼盒。**
2. **反对把 `ui-commercial-critic` 的「禁全宽 1px 线 `[G03]`」和「严禁滥用 monospace `[G04]`」机械套用到本站的网格骨架与英文眉标上。** `design-tokens.md:235–252` 要求分割线必须从文字处缩进、不贴边，这是针对移动端 App 列表的装饰规范；对编辑排版与瑞士网格站来说，`h2` 顶部的通栏 2px 藏青线和 `.repos` 的横向发丝线是建立栏格秩序的正统手段，删了反而散架。同样，`design-tokens.md:161` 写「严禁滥用 monospace：只允许代码块使用」——这话对表单工具是对的，但英文小字号 mono 眉标在编辑设计里完全成立；我批评 mono 只是因为它**把中文「公开仓库」也卷进去回退成了 12px 雅黑**（见 P1-5），而不是要消灭所有英文 mono 标签。自托管 Space Grotesk + IBM Plex Mono 本身气质干净，不该推倒换字体。
3. **反对为了「中文界面纯度」把详情页的英文 Evidence 原文删掉或翻译成中文，也反对为了中文品牌名硬造译名。** `ui.json:31` 写明「Each line is a claim from the repo README, re-checked verbatim」，这种**逐字可对回原文、不篡改引文**的证据链是这个作者在 GitHub 作品集海洋里极其稀缺的诚信资产（`N04` 诚实一致性）。中文版保留英文原文引文并注明来源，是对事实的尊重，不是「偷懒不翻译」；正确的做法是加界面截图与中文导语导读（见 P0、P1-3），让中文读者看得懂、同时原文仍可核验。同理，中文页大标题保留 `Deckard`（`site.zh.json:3`）完全合理——个人品牌英文名统一是国际惯例，改成「戴卡德」只会廉价出戏；要修的是中文标题在 browse/about 页的雅黑负字距，不是消灭英文名字。
4. **反对为了「酷炫差异化」而破坏 0 JS、离线可重建与 `prefers-reduced-motion` 约束，去加轮播、JS 筛选、光标跟随或复杂粒子背景。** 本站把 `@view-transition`（`global.css:693–715`）与完整的 `prefers-reduced-motion: reduce` 降级（`:754–773`）都处理到位了，`I06` 达标，这一点比 90% 的 AI 生成作品集都扎实。上述 P0–P2 的所有视觉升级（静态封面图、静态锚点、`<details>` 折叠归档、数据策展）都可以在纯 HTML/CSS 与构建期脚本内完成，不需要任何运行时 JS。给作品集加一堆 CSS 视差花哨动效来「去模板味」，是典型的把「缺内容」误诊为「缺动效」。
5. **反对把 `site.featured` 和 `site.summaries` 的人工策展层废掉、改回全自动按 GitHub star 或最近提交排序。** `site.json:10–16, 22–45` 已经有作者亲手写的精选名单与定制摘要（而不是裸用 GitHub 自动 description），这是全站唯一一处真正体现「人的选择」的数据结构。问题只在于这次人选错了（选了同源三兄弟），机制是对的；保留人工策展层、修正名单与文案，比任何自动推荐算法都更有品牌灵魂。

---

## 5. 如果只能改 3 件事

按投入产出比从高到低排序，全部在 **0 运行时 JS、自托管字体、保留品牌色板** 内完成：

1. **给作品「开天窗」——离线生成 6–10 张真实项目界面 WebP 截图，嵌进精选卡与详情页（解决 P0-1）**：写一个离线 Node + Playwright 构建脚本给精选 Demo 截真实数据态界面（如 Bangumi 封面墙、CS2 赛程表、解谜界面）存入 `public/media/`，在 `ProjectCard.astro` 与 `[name].astro` 中以固定 `aspect-ratio` `<img>` 渲染；预期收益：全站 `<main>` 图像数从 0 变成覆盖所有主打项目的视觉证据，二次元/游戏/工具的鲜活色彩直接冲破审计表格感，访客 3 秒内「看见」作品而不是读完仓库 slug。
2. **把「Bangumi 三连体」合并成一个系列策展叙事，腾出精选位给反差最大的作品，并把归档与基建从首页主叙事里撤下来（解决 P1-1、P1-2，改 `site.json` 与首页静态分组即可）**：在 `site.json` 将 3 个同源 Bangumi 库合并为 1 个系列精选位（或只留 1 个代表作），补入 `neon-four2` / `level-forge` / `webgpu-live-stage`（附静态图）等形态迥异的项目；首页 `#all` 按「作品与玩具 / 工具链与基建」显式分节并将 13 个 `archived` 收入 `<details>`（summary 保持 ≥44px 热区与键盘焦点），`.pn` 翻页限制在同组内；预期收益：精选区立刻呈现「媒介跨度与能力光谱」而非「一项目三皮」，同时把「一套本地优先数据层复用到三个媒介」讲成工程师独有的架构故事，彻底洗掉仓库盘点感。
3. **去掉首屏审计套话与假 KPI，补全 `:lang(zh)` 中文排印规则并重生成 `og-card.png`（解决 P1-3、P1-4、P1-5、P2-1）**：删掉 `PRIMARY` / `PORTFOLIO` 自指印章与「2022 注册年份」大数字看板（或改为同分母的 `22 收录 · 8 可在线试玩` 并做成单行紧凑条，让移动端首张作品卡进入首屏），详情页 Evidence 优先排体验型证据并在 About 补一段真实作者自述；Browse 的 24 个 `<span class="pill">` 改为可点 `<a>` 锚点或去掉按钮边框；CSS 增加 `[lang="zh-CN"]` 的 `letter-spacing: 0`、中文标签退出 mono 字距/大写规则与连字符断点；用构建脚本重出修正了 `XY YKMKEFKE` 和 `25/8` 数据的 `og-card.png`。预期收益：在几乎不动 DOM 骨架和配色资产的前提下，让英文版摆脱 AI 瑞士模板水印味、中文版摆脱「雅黑翻译件」感，并把站外分享封面拉回同一事实口径。
