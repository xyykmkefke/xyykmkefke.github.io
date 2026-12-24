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

部署：**GitHub Actions**（Settings → Pages → Source 选 GitHub Actions；工作流 build `python scripts/build.py` + `check.py` → `upload-pages-artifact(public/)` → `deploy-pages`），只发 `public/`，`docs/` 不外露。

## 调研证据（2026-12-24）

详见 `docs/research/决策调研-技术栈-骨架-部署来源-2026-12-24.md`：

- GitHub Docs：非 Jekyll 构建「推荐写 GitHub Actions 工作流」；branch 直发会把整个目录都发上站，且受 10 次/小时构建软限额（Actions 不适用）。
- Astro 现要求 Node ≥ v22.23.4（本机 v24.21.0 满足，但门槛在抬）；Vite 要 Node 20.19+/22.12+。
- 自家先例：`profile-readme-pipeline`（Python 标准库 + 门禁）＝ A 的同套路；`cyber-egg-memo` 与 `local-sync` 都用 Actions 发布（local-sync 明确因「branch 直发会带上 docs/tools/test」才改 Actions）；其余 5 个站是 branch 直发（`pages-build-deployment`）。

## 决策

- [ ] 用户拍板后在此填写最终选项、日期与改动。

内容由AI生成

---
AIGC:
  Label: "1"
  ContentProducer: 001191340100MA8QP9WJ5400000
  ProduceID: 04009cec-cb13-4ef8-aa2f-7f40d41fbf16:08fbcd42-e0e6-4e3f-bc63-f2b24cf5e144
  ReservedCode1: ""
  ContentPropagator: 001191340100MA8QP9WJ5400000
  PropagateID: 04009cec-cb13-4ef8-aa2f-7f40d41fbf16:08fbcd42-e0e6-4e3f-bc63-f2b24cf5e144
  ReservedCode2: ""
---
