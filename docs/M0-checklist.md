# M0 · 立项核对清单（建仓前要拍板的事）

> 状态：待用户拍板。勾一项清一项，未拍板的不进入 M1。
> 技术栈 / 骨架 / 部署三项已于 2026-12-24 调研，结论与证据见 `docs/research/决策调研-技术栈-骨架-部署来源-2026-12-24.md`（下文带「→ 调研」）。

## 1. 仓与地址

- [ ] 确认仓库名 `xyykmkefke.github.io`（用户名 + `.github.io`，全小写，一字不能差）
- [ ] 确认可见性 Public（免费账号私有仓不发 Pages）
- [ ] 决定建仓方式：用户在网页手建（30 秒） / 授权助手用 API 建仓并推送
- [ ] 上线地址预期：`https://xyykmkefke.github.io/`

## 2. 技术栈（详见 `docs/decisions/0001-tech-stack.md`）

- [ ] 选 A：零依赖静态站（手写 HTML/CSS/JS + Python 标准库生成器）（→ 调研：推荐 A）
- [x] **选 B：Astro ✅ 2026-12-24 用户拍板**（→ 决策见 ADR 0001）
- [ ] 选 C：Vite + 任一框架
- [ ] 拍板部署来源：`Deploy from a branch`（main / root）还是 GitHub Actions（→ 调研：推荐 Actions，只发 `dist/`；B 配套也走 Actions）

## 3. 首页信息架构

> 参考面：`.github.io` 同类 + **自购域名个人站**（已实测 15 站，见 `docs/research/参考站点-自购域名-2026-12-24.md`）。可学排版/结构，不学 Vercel/订阅/统计等外部服务。

- [ ] 选骨架：A 左栏固定身份 + 右栏锚点（brittanychiang.com 式）/ B 极简一句 + 平铺列表（paco.me、rauno.me 式）/ C 分区门户（proyecto26 式）→ 调研：推荐 **B 的底子 + C 的精选区**（极简首屏 + 精选卡 4–6 + 全部项目列表）；不选 A（靠任职经历撑、你没这层）

- [ ] 首屏要放什么：姓名 + 一句话定位 + 3 个数字（仓库数 / 项目数 / 贡献）
- [ ] 是否复用 Profile README 的身份文案（英文）？主站语言：英文 / 中文 / 双语
- [ ] 项目卡字段：名称 / 一句话 / 语言 / 是否 Archived / 演示链接（Pages）/ 仓库链接
- [ ] 精选项目清单与顺序（最多 6 张首屏卡）：
  - [ ] `bangumi-anime-library`（Pages 200）
  - [ ] `galgame-library`（Pages 200）
  - [ ] `light-novel-library`（Pages 200）
  - [ ] `cs2-schedule`（Pages 200，homepage 字段待补）
  - [ ] `cyber-egg-memo`（Pages 200，homepage 字段待补）
  - [ ] 第 6 位候选：`table-diff`（Archived）/ `gameshot-vault`（Archived）/ `pwa-kit` / `ui-commercial-critic`
- [ ] 是否要给 7 个项目站都做一张卡（而不只 6 张）

## 4. 数据与更新

- [ ] 数据来源：GitHub REST API（repos / user）+ 手工维护的覆盖表（文案、状态）
- [x] 更新方式：**手动跑 sync → commit** （2026-12-24 定，与 profile 线一致；定时 Actions 可选、不急）——详见 `docs/维护与扩展.md`
- [x] 快照落地位置：`src/data/snapshot.json`（提交入库，带采集日期）
- [ ] 页脚是否标注快照时间（建议：标，页脚写「数据采集于 YYYY-MM-DD」）

## 5. 视觉

- [ ] 沿用藏青 `#102948` · 黄 `#f1b014` · 纸白 `#eef3fa` · 蓝 `#6fa3e6`
- [ ] 明暗双主题（`prefers-color-scheme`）
- [ ] 是否复用 `xyykmkefke/xyykmkefke/assets/` 的素材（banner、dotmatrix 等）—— 跨仓引用不可靠，建议复制需要的几个

## 6. 顺带要做的（M4，可在主站上线后一并做）

- [ ] 主页 Website 字段填主站地址（第 2 层 ← 第 3 层）
- [ ] 给 `cyber-egg-memo`、`cs2-schedule` 补 homepage 字段
- [ ] Pinned 6 个仓库（可选，见上次对话的建议清单）
- [ ] 决定是否启用 Sponsor / 补 `FUNDING.yml`（建议跳过）

内容由AI生成

---
AIGC:
  Label: "1"
  ContentProducer: 001191340100MA8QP9WJ5400000
  ProduceID: 472f7e3e-661d-4bc5-8410-bad0cf8f1663:766dc262-dc5d-47c3-8403-aa481e51a148
  ReservedCode1: ""
  ContentPropagator: 001191340100MA8QP9WJ5400000
  PropagateID: 472f7e3e-661d-4bc5-8410-bad0cf8f1663:766dc262-dc5d-47c3-8403-aa481e51a148
  ReservedCode2: ""
---
