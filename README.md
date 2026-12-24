# xyykmkefke.github.io — 用户站主入口

> 「三层」里的第 3 层 · 方案 ④：一个独立网址的完整网站，当整个账号作品集的门面。

- 线上地址：<https://xyykmkefke.github.io/>（**待上线**，当前 404）
- 目标仓库：`xyykmkefke/xyykmkefke.github.io`（**待建**，Public，仓库名必须与账号同名规则一致）
- 创建日期：2026-12-24

## 为什么要有它

第 1 层（Profile README）已经封版，但 GitHub 只给一段 Markdown，不能上 CSS/JS；
第 2 层（Bio / 链接 / Pinned 等）只能开关官方字段；
第 3 层是自己说了算的独立站点，能当**总入口**：把散在各处的项目站、PWA、文档串成一张门面。

三层当前状态（2026-12-24 核对）：

| 层 | 方案 | 状态 |
|---|---|---|
| 1 | ① Profile README | ✅ 已封版（15 门禁，2026-12-21 冻结点） |
| 2 | ② 官方资料字段 | 🟡 头像 / Name / Bio 已填；Website、社交链接、Company、Location 空；Sponsor 未启用 |
| 2 | ③ Organization profile | — 不适用 |
| 3 | ④ 用户站 **（本仓）** | ❌ 未开始 → 本工作文件夹 |
| 3 | ⑤ 项目站 7 个 | ✅ 全部 200 在线，2 个 homepage 字段未填 |
| 3 | ⑥ 第三方聚合页 | 未做，低优先 |

## 定位

- 给访客（招聘方 / 同行）的**第一站**：我是谁 → 在做什么 → 有哪些能点开就用的东西。
- 不重复 Profile README 的内容，而是**接住**它：从主页的 Website 字段一跳过来，就看到可交互的项目卡。
- 每个项目卡直链到已上线的 `https://xyykmkefke.github.io/<仓库名>/`。

## 约束

- 纯静态：GitHub Pages 只能托管静态文件（HTML / CSS / JS / 静态资源），没有后端、数据库、定时任务。
- 零第三方运行时：不引外部图片服务、CDN 字体、统计脚本（沿用 profile 线的习惯）。
- 明暗双主题：跟随 `prefers-color-scheme`，与 Profile README 的配色一致（藏青 `#102948` · 黄 `#f1b014` · 纸白 `#eef3fa`）。
- 内容从**真实仓库数据**生成，不手写死；数据快照带日期，页脚标注采集时间。
- 站点必须可离线重建：构建脚本不联网也能跑（联网只发生在 sync 阶段）。

## 非目标

- 不做博客系统 / CMS / 评论 / 登录。
- 不做「所有仓库的罗列页」——只放精选，其余留给 GitHub。
- 不碰第 1 层已封版的内容。

## 目录

```
xyykmkefke.github.io/
├── README.md                 本文件：定位与约束
├── STATUS.md                 状态、阶段进度、风险
├── LICENSE                   MIT
├── docs/
│   ├── M0-checklist.md       立项核对清单（建仓前要拍板的事）
│   ├── 维护与扩展.md         更新节奏 + 拓展清单（2026-12-24）
│   ├── decisions/            ADR 索引 + 0001 技术栈（已采纳 B · Astro）
│   └── research/             账号现状快照、参考站点、决策调研（2026-12-24）
├── astro.config.mjs          Astro 配置（site: https://xyykmkefke.github.io）
├── package.json              依赖：astro 7.5.3（唯一依赖）；dist/ 不入库
├── src/pages/index.astro     占位首页（脚手架验证用，待骨架拍板后替换）
├── scripts/                  数据 sync / 校验脚本（待写）
└── tests/                    断言测试（待写）
```

## 技术栈（ADR 0001，2026-12-24 已采纳）

- **Astro 7.5.3**（`output: 'static'`，默认零 JS）→ `npm run build` → `dist/`
- 部署：**GitHub Actions**（待 M0 §2 勾确认）→ `upload-pages-artifact` → `deploy-pages`
- 实测定性：188 包 / 169 MB 工具链，Node ≥ 22.23.4；最小页产物 377 字节 HTML、0 JS

内容由AI生成

---
AIGC:
  Label: "1"
  ContentProducer: 001191340100MA8QP9WJ5400000
  ProduceID: 472f7e3e-661d-4bc5-8410-bad0cf8f1663:1af39649-e09f-4e0d-b999-587f4d154d19
  ReservedCode1: ""
  ContentPropagator: 001191340100MA8QP9WJ5400000
  PropagateID: 472f7e3e-661d-4bc5-8410-bad0cf8f1663:1af39649-e09f-4e0d-b999-587f4d154d19
  ReservedCode2: ""
---
