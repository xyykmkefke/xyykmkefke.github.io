# ADR 0001 · 技术栈选型

- 状态：**提议中**（待用户拍板）
- 日期：2026-12-24
- 决策者：用户（xyykmkefke）
- 关联：`docs/M0-checklist.md` §2

## 背景

主站要托管在 GitHub Pages（纯静态），由个人维护，要求：明暗双主题、项目卡从真实仓库数据生成、可离线重建、零第三方运行时。已有一条先例：第 1 层 `profile-readme-pipeline` 用 Python 标准库 + 门禁校验，产出 README + 全套 SVG，已封版。

## 选项

### A. 零依赖静态站（推荐）
手写 HTML / CSS / JS，加一个 Python 标准库脚本做 sync（拉 GitHub API → 快照 JSON）→ build（套模板输出 `public/`）→ check（引用完整性 / 对比度 / 结构断言）。

- 优点：零 npm 依赖、无供应链风险；与 profile 线同哲学（快照 JSON + 确定性重建 + 门禁）；GitHub Pages 直接吃静态文件；打不开就 `python scripts/build.py`。
- 缺点：没有组件复用，卡片模板要自己写；改版式靠模板字符串。

### B. Astro
- 优点：组件化、内容集合、构建优化开箱即用。
- 缺点：引入 node 工具链与依赖树，和"零第三方运行时 / 离线可重建"的既有风格相悖；Pages 走 Actions 更顺。

### C. Vite + 框架（React/Vue）
- 优点：生态最大。
- 缺点：对一个十几 KB 的静态门户严重超配，多一层构建与依赖维护。

## 提议

**选 A**：`python scripts/sync.py`（可选联网）→ `data/snapshot.json`（提交入库）→ `python scripts/build.py`（离线、确定性）→ `public/index.html` + `public/assets/` → `python scripts/check.py`（门禁：资源存在、对比度、卡片数量、外链格式）。

部署：Pages 发布 `main` 分支 `/`（或 `/docs`，视目录布局定）。

## 决策

- [ ] 用户拍板后在此填写最终选项、日期与改动。