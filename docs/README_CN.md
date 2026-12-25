<p align="center">
  <img src="../assets/cover.png" alt="Google AI 2026 Skills 封面图" width="100%" />
</p>

<p align="center">
  <img src="../assets/logo.svg" alt="Google AI 2026 Skills Logo" width="64" height="64" />
</p>

<h1 align="center">Google AI 2026 Skills</h1>

<p align="center">
  <strong>基于 Google 2026 年度 70 条 AI 实用技巧与 88 篇内嵌官方文档深度提炼的 9 个模块化 Agent Skills。</strong>
</p>

<p align="center">
  <a href="../README.md">English</a> &nbsp;|&nbsp; <strong>简体中文</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Agent_Skills-9_个模块-4285F4?style=flat-square&logo=google&logoColor=white" alt="9 个模块" />
  <img src="https://img.shields.io/badge/覆盖率-70%2F70_官方技巧-34A853?style=flat-square" alt="70/70 官方技巧" />
  <img src="https://img.shields.io/badge/深度解析-88_篇内嵌官方文档-8B5CF6?style=flat-square" alt="88 篇内嵌官方文档" />
  <img src="https://img.shields.io/badge/规范-Open_Agent_Skills-22D3EE?style=flat-square" alt="Open Agent Skills" />
</p>

---

## 为什么构建这个技能库？

2026 年 12 月，`@NewsFromGoogle` 发布了年终长文 [《70 of our most helpful tips and prompts of 2026》](https://x.com/newsfromgoogle/status/2135763894199050439)（同步发布于 [Google 官方博客](https://blog.google/innovation-and-ai/technology/ai/google-ai-tips-2026/)）。在这 70 条精炼摘要背后，还套用了 **110 个链接**，指向 **88 篇深度官方博客、Workspace 更新日志、Google AI Studio 开发者文档、DeepMind 模型页和 Help Center 安全说明**（总计约 64 万字符原文）。

本仓库对**全部 88 篇内嵌文章**进行了系统抓取与拆解，并按照开放 Agent Skills 规范（`SKILL.md` + 渐进式披露 `references/`）封装为 9 个即插即用的技能模块，可直接用于 **Google Antigravity**、**Claude Code**、**OpenAI Codex**、**Cursor** 及 `skills.sh` CLI。

### 超越原推文摘要的深挖干货

- **硬核开发与 API 手册**：完整的 `geminiDocs` MCP 服务器各 IDE 配置（Claude Code / Cursor / Codex / VS Code / Antigravity，官方评测通过率 `96.3%`、省 `63%` Token）、`AGENTS.md` 原文规则模板、**Gemini API File Slicing** Python 范式（`gemini-4-hydrogen` 低成本扫文本层 → `gemini-4-neon` 高分辨率精读图表）、**Gemma 4 Apache 2.0** 五尺寸本地部署矩阵（含 16GB 内存无编码器多模态 **12B**）以及 **Antigravity Orchestrator / `/swarm` / Mobile** 区域与账号限制。
- **隐藏打包权益与排坑清单**：梳理了 **Google AI Pro / Ultra** 免费附带 **Google Home Premium**（价值 \$10/月）与 **Google Health Premium**（价值 \$9.99/月）等隐藏权益，以及 EEA / 英国 / 瑞士 / 日本等区域限制和个人账号 vs Workspace 账号边界。
- **高密度原文 Prompt 词库**：完整收录 **Gemini for Home 官方 100 条智能家居语音指令**、**Gemini Omni 25+ 高阶视频 Prompt**（3 秒参考视频、首尾帧无缝单镜、动作/风格迁移）、**10 条理财预算与 Gmail 僵尸订阅审计 Prompt**、**Project Genie 五步提示词法**以及 **Google 智能眼镜** 触控/按键/Wear OS 手势速查表。
- **安全与隐私防线**：明确 **Chrome Auto Browse** 的强制人工接管 vs 二次确认边界、**Android 17 安全套件**（陌生通话中禁开开发者选项、高级保护专家模式与 3 小时暂停），以及 5 层 Google 账号加固清单（`g.co/passkeys` + 保留 2SV + 最多 10 位恢复联系人）。

---

## 技能总览（9 个模块化 Skills，100% 覆盖 70 条技巧）

| Skill 名称 | 覆盖范围 | 核心内容与深挖亮点 | 参考资料 |
| :--- | :--- | :--- | :--- |
| [`google-ai-2026-navigator`](../skills/google-ai-2026-navigator/SKILL.md) | **总路由 · Tips 1–70** | 场景→Skill 路由表、2026 模型矩阵（Gemini 4 Helium/Neon/Carbon/Live、Omni、Nano Banana 3、Gemma 4）、订阅层级与隐藏打包权益、区域/账号排除清单、产品更名对照表 | [plan-and-model-matrix.md](../skills/google-ai-2026-navigator/references/plan-and-model-matrix.md) |
| [`google-workspace-chrome-workflows`](../skills/google-workspace-chrome-workflows/SKILL.md) | **Work · Tips 1–9** | 简历优化模板、Gmail/Docs/Keep Live 语音共写、Meet 63/70 语 `<2s` 实时翻译、Sheets 3,000 单元格带网页引用填充、Docs/Drive 原生 `.md` 协作、Chrome Skills（`/` 与 `+`）、Gmail 搜索 AI Overviews 双开关排错、Meet Quick notes + Workspace Studio 自动化、Google Vids Omni 1.2 Flash（`vids.new`） | [prompts-and-rollout.md](../skills/google-workspace-chrome-workflows/references/prompts-and-rollout.md) |
| [`google-gemini-agents-live`](../skills/google-gemini-agents-live/SKILL.md) | **Everyday Productivity · Tips 10–19** | Gemini Notebooks（与 Gemini Notebook 双向同步）、AI 历史与偏好迁移（`.zip ≤ 5GB`，仅文本）、Gemini Live 相机/屏幕/挂断后后台建表、Daily Brief & Tasks in Gemini（原 Spark）、Pixel 自定义小组件 & Gboard Rambler、Chrome Auto Browse 本地/远程 VM 与安全接管规则、Gemini Agent 标签页（ACE 隔离 VM / UCP / AI 代打电话）、Search Live 实时图文卡片、AI Mode 持续监控提醒 | [prompts-and-safety.md](../skills/google-gemini-agents-live/references/prompts-and-safety.md) |
| [`google-learning-research`](../skills/google-learning-research/SKILL.md) | **Learning & Research · Tips 20–26** | Gemini Canvas（`Deep Research → Create` 一键转网页/信息图/测验/播客、1M 上下文）、Gemini Notebook 移动端录音/百语实时打断语音/60 秒短视频摘要/Co-Create `Review` 渲染前大纲审核、Gemini Pro 交互式 3D 与物理仿真、Search 9 大标化考试刷题（SAT/GRE/MCAT/AP 等）与 Lens 作业辅导、多目标 Circle to Search、Translate 发音纠错与耳机实时翻译 | [prompts-and-study-guides.md](../skills/google-learning-research/references/prompts-and-study-guides.md) |
| [`google-dev-coding-models`](../skills/google-dev-coding-models/SKILL.md) | **Coding & Building · Tips 27–33** | Google Antigravity（Neon/Carbon/Hydrogen/Orchestrator 提速 19% 省 24% 额度、`/swarm`、`/boost`、Remote Agents/Control、Mobile 限制）、Canvas 草图转应用、AI Studio 全栈（React/Angular/Next.js + Firestore/Auth + Workspace）与原生 Android（Kotlin/Compose + 浏览器模拟器/ADB + 首 2 应用免费上云）、Project Genie 五步提示词法、Gemini Docs MCP + Agent Skills、Gemini API File Slicing Python 范式、Gemma 4 Apache 2.0 五尺寸离线矩阵 | [mcp-skills-setup.md](../skills/google-dev-coding-models/references/mcp-skills-setup.md) · [file-slicing-and-gemma4.md](../skills/google-dev-coding-models/references/file-slicing-and-gemma4.md) · [project-genie-prompting.md](../skills/google-dev-coding-models/references/project-genie-prompting.md) |
| [`google-shopping-finance-home`](../skills/google-shopping-finance-home/SKILL.md) | **Shopping, Money & Lifestyle · Tips 34–47** | Personal Intelligence（Wallet 只读边界、Drive/Photos/Gmail 隐私规则）、Chrome 侧边栏研究、10 条理财预算与 Gmail 僵尸订阅审计 Prompt、Lens/Circle 二手淘货与试穿、预算封顶送礼 Prompt、Universal Cart（600 亿商品图谱 + UCP）、Price Insights & 30 天低价、Gemini for Home 连续对话与官方 100 条语音指令、AI Mode 单图家装渲染、Gemini 穿搭师与 Photos 数字衣橱、厨房急救替代食材、Google Health Coach（原 Fitbit）、YouTube 自定义信息流 | [budget-holiday-prompts.md](../skills/google-shopping-finance-home/references/budget-holiday-prompts.md) · [gemini-home-100-prompts.md](../skills/google-shopping-finance-home/references/gemini-home-100-prompts.md) |
| [`google-travel-maps-eyewear`](../skills/google-travel-maps-eyewear/SKILL.md) | **Travel · Tips 48–55** | AI Mode Canvas 旅行脑暴/以图找景/公开分享与 Fork、Google 智能眼镜（Gentle Monster / Warby Parker 完整触控手势表与 70+ 语实时翻译）、Google Flights 特价机票（Flight Deals）、Ask Maps（3 亿地点、路线导出 Docs、AI 代打电话预约、收藏夹实时查空位）、沉浸式 3D 导航与驾车/步行/骑行语音导航、预算对比 Prompt、AI Mode 机票价格监控 + 航空酒店积分兑换 + 聊天内 Google Pay 订酒店 | [travel-prompts-and-gestures.md](../skills/google-travel-maps-eyewear/references/travel-prompts-and-gestures.md) |
| [`google-photos-video-creation`](../skills/google-photos-video-creation/SKILL.md) | **Photos & Video · Tips 56–61** | Google Photos Create 6 大工具（Veo 3 图生视频、Photo Remix）、Video Remix 与 Gemini Omni（25+ 官方高阶视频 Prompt、3 秒参考视频、首尾帧无缝单镜、360p→4K）、智能卡点 Video Maker、Ask Photos & Ask 按钮 9 大用法、2026 Recap、Personal Intelligence 无上传生图、Nano Banana 3（点选/涂鸦局部隔离、平图自动分层补全、精确 Hex 色号/字体、透明底 PNG、API/Flow 实时可编辑 SVG） | [gemini-omni-prompts.md](../skills/google-photos-video-creation/references/gemini-omni-prompts.md) · [nano-banana-and-photos.md](../skills/google-photos-video-creation/references/nano-banana-and-photos.md) |
| [`google-safety-privacy-family`](../skills/google-safety-privacy-family/SKILL.md) | **Safety & Family · Tips 62–70** | Ask Family Link 对话式家长控制、SynthID Detector & C2PA 水印核验、广告 AI 透明度标签 `"How this ad was made"`、5 层账号安全加固（2 分钟体检 + Passkeys + 2SV 纵深防御 + 最多 10 位恢复联系人）、6 步防诈骗广告手册、Pixel 11 端侧 Gemini Nano 来电对话拦截与 Android 17 安全套件、圈选/Lens 辨别诈骗短信、Android 17 内置 PIN 家长控制 | [security-checklists-and-sources.md](../skills/google-safety-privacy-family/references/security-checklists-and-sources.md) |

---

## 快速安装与使用

### 方式 1：使用内置脚本一键安装到本地 Agent 目录

```bash
# 预览将要安装的路径（不写入）
./scripts/install.sh --target agents --dry-run

# 安装到 ~/.agents/skills（适用于 Antigravity / Codex / 通用 Agent）
./scripts/install.sh --target agents

# 安装到 Antigravity 全局目录（~/.gemini/config/skills）
./scripts/install.sh --target antigravity

# 安装到 Claude Code 全局目录（~/.claude/skills）
./scripts/install.sh --target claude
```

### 方式 2：使用 `skills.sh` CLI（已认证私有仓库时）

```bash
npx skills add Vincentqyw/google-ai-2026-skills --list
npx skills add Vincentqyw/google-ai-2026-skills --skill google-dev-coding-models --global
```

### 方式 3：作为项目级 Skill 引入

将 `skills/` 下任意目录复制到目标仓库的 `.agents/skills/`、`.claude/skills/` 或 `.codex/skills/` 即可按需自动触发。

---

## 仓库目录与校验

```text
google-ai-2026-skills/
├── README.md                            # 英文主文档
├── assets/
│   ├── cover.png                        # 仓库 Hero 封面图
│   └── logo.svg                         # 矢量 Logo
├── docs/
│   └── README_CN.md                     # 简体中文文档（本文档）
├── scripts/
│   ├── install.sh                       # 本地 symlink / copy 安装器
│   └── validate_skills.py               # 自动化校验脚本（frontmatter / 行数 / 链接 / 70 条覆盖）
├── skills/                              # 9 个模块化 Agent Skills
└── sources/
    └── google-2026-70-tips-catalog.md   # 全部 70 条技巧与 110 个原始链接的完整索引
```

运行自动化完整性校验：

```bash
python3 scripts/validate_skills.py
```

---

## 原始出处

- X 长文原文：https://x.com/newsfromgoogle/status/2135763894199050439
- Google 官方博客总览：https://blog.google/innovation-and-ai/technology/ai/google-ai-tips-2026/
- 完整 70 条技巧与 110 个套用链接目录：[sources/google-2026-70-tips-catalog.md](../sources/google-2026-70-tips-catalog.md)
