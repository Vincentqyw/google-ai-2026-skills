<p align="center">
  <img src="assets/cover.png" alt="Google AI 2026 Skills — 9 Modular Agent Skills distilled from 70 official workflows and 88 deep-dive docs" width="100%" />
</p>

<p align="center">
  <img src="assets/logo.svg" alt="Google AI 2026 Skills Logo" width="64" height="64" />
</p>

<h1 align="center">Google AI 2026 Skills</h1>

<p align="center">
  <strong>9 Modular Agent Skills distilled from Google's 70 Most Helpful AI Tips &amp; Prompts of 2026 and all 88 linked official blog posts &amp; developer docs.</strong>
</p>

<p align="center">
  <strong>English</strong> &nbsp;|&nbsp; <a href="docs/README_CN.md">简体中文</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Agent_Skills-9_Modules-4285F4?style=flat-square&logo=google&logoColor=white" alt="9 Agent Skills" />
  <img src="https://img.shields.io/badge/Coverage-70%2F70_Official_Tips-34A853?style=flat-square" alt="70/70 Official Tips" />
  <img src="https://img.shields.io/badge/Deep--Dive_Sources-88_Official_Docs-8B5CF6?style=flat-square" alt="88 Deep-Dive Sources" />
  <img src="https://img.shields.io/badge/Format-Open_Agent_Skills_Spec-22D3EE?style=flat-square" alt="Open Agent Skills Spec" />
</p>

---

## Why This Repository?

In December 2026, `@NewsFromGoogle` published [*"70 of our most helpful tips and prompts of 2026"*](https://x.com/newsfromgoogle/status/2135763894199050439) (companion post on [blog.google](https://blog.google/innovation-and-ai/technology/ai/google-ai-tips-2026/)). Behind those 70 concise summaries sit **110 embedded links** pointing to **88 deep-dive Google Blog posts, Workspace Release Notes, Google AI Studio developer guides, DeepMind model pages, and Help Center safety specs** (~640k characters of primary documentation).

This repository crawls, extracts, and distills **every nested article** into clean, progressive-disclosure **Agent Skills** (`SKILL.md` + `references/`) ready for **Google Antigravity**, **Claude Code**, **OpenAI Codex**, **Cursor**, and `skills.sh`.

### What Goes Beyond the Original 70-Tip Summary

- **Developer & API Runbooks**: Exact `geminiDocs` MCP configs across Claude Code / Cursor / Codex / VS Code / Antigravity (`96.3%` pass rate, `63%` fewer tokens), verbatim `AGENTS.md` rules, **Gemini API File Slicing** Python code (*skim cheap with `gemini-4-hydrogen`, zoom in with `gemini-4-neon`*), full 5-variant **Gemma 4 Apache 2.0** hardware matrix (incl. encoder-free **12B** on 16 GB unified RAM), and **Antigravity Orchestrator / `/swarm` / Mobile** caveats.
- **Hidden Subscription Bundles & Rollout Guardrails**: Documents that **Google Home Premium** (\$10/mo value) and **Google Health Premium** (\$9.99/mo value) are included free with **Google AI Pro & Ultra**, plus exact EEA / UK / Switzerland / Japan and Workspace vs. Personal account exclusions.
- **Verbatim Prompt Libraries**: 100 official **Gemini for Home** voice prompts, 25+ **Gemini Omni** multi-turn / motion-transfer / single-shot video prompts, 10 **Budget & Gmail Subscription Audit** prompts, 5-part **Project Genie** prompting formula, and **Google Intelligent Eyewear** touchpad/button/Wear OS gesture sheets.
- **Safety & Privacy Playbooks**: Exact **Chrome Auto Browse** mandatory takeover vs. confirmation taxonomy, **Android 17 Dec QPR** security suite (blocking Developer Options during unknown calls, Advanced Protection Expert Features & 3-hour pause), and 5-layer Google Account hardening (`g.co/passkeys` + 2SV + Recovery Contacts).

---

## Skills Catalog (9 Modules · 100% Tip Coverage)

Each `SKILL.md` is intentionally lean (`58–106` lines) and follows progressive disclosure, delegating lengthy prompt catalogs, CLI configs, and rollout tables to one-level-deep `references/` files.

| Skill | Scope | Core Workflows & Deep-Dive Highlights | References |
| :--- | :--- | :--- | :--- |
| [`google-ai-2026-navigator`](skills/google-ai-2026-navigator/SKILL.md) | **Master Router · Tips 1–70** | Goal-to-skill routing table, 2026 model matrix (Gemini 4 Helium/Neon/Carbon/Live, Omni, Nano Banana 3, Gemma 4), consumer/business plan tiers, hidden bundles, regional exclusions, and 2026 product rename glossary | [plan-and-model-matrix.md](skills/google-ai-2026-navigator/references/plan-and-model-matrix.md) |
| [`google-workspace-chrome-workflows`](skills/google-workspace-chrome-workflows/SKILL.md) | **Work · Tips 1–9** | Resume bullet workflow, Gmail/Docs/Keep Live voice co-writing, Meet 63/70-lang `<2s` Live Translate, Sheets `=AI`/Fill (3,000 cited cells), native `.md` coauthoring in Docs & Drive, Chrome Skills (`/` & `+`), Gmail AI Overviews dual-toggle troubleshooting, Meet Quick notes + Workspace Studio routines, Google Vids Omni 1.2 Flash (`vids.new`) | [prompts-and-rollout.md](skills/google-workspace-chrome-workflows/references/prompts-and-rollout.md) |
| [`google-gemini-agents-live`](skills/google-gemini-agents-live/SKILL.md) | **Everyday Productivity · Tips 10–19** | Gemini Notebooks (2-way sync with Gemini Notebook), AI history/memory import (`.zip ≤ 5 GB`, text-only), Gemini Live camera/screen/background Sheets & Docs, Daily Brief & Tasks in Gemini (ex-Spark), Pixel Create My Widget & Gboard Rambler, Chrome Auto Browse local/cloud VM & takeover rules, Gemini Agent tab (ACE VMs, UCP, AI calling), Search Live visual cards, AI Mode Info Monitoring | [prompts-and-safety.md](skills/google-gemini-agents-live/references/prompts-and-safety.md) |
| [`google-learning-research`](skills/google-learning-research/SKILL.md) | **Learning & Research · Tips 20–26** | Gemini Canvas (`Deep Research → Create` pipeline, 1M context), Gemini Notebook mobile audio recorder / ~100-lang interruptible voice / ~60s Short Video Overviews / Co-Create `Review` pre-render outline editing, Pro 3D interactive simulations, Search Study Suite (9 standardized exams: SAT/ACT/GRE/MCAT/AP/LSAT/JEE/NEET/ENEM + Lens coaching), multi-object Circle to Search, Translate Pronunciation Practice & Live Translate | [prompts-and-study-guides.md](skills/google-learning-research/references/prompts-and-study-guides.md) |
| [`google-dev-coding-models`](skills/google-dev-coding-models/SKILL.md) | **Coding & Building · Tips 27–33** | Google Antigravity (Neon/Carbon/Hydrogen/Orchestrator, `/swarm`, `/boost`, Remote Agents/Control, Mobile), Canvas sketch-to-app, AI Studio Build Mode (React/Angular/Next.js + Firestore/Auth + Workspace + Native Android Kotlin/Compose + 2 free Cloud deploys), Project Genie 5-part prompting, Gemini Docs MCP + Agent Skills, Gemini API Native File Slicing Controls, Gemma 4 Apache 2.0 offline deployment | [mcp-skills-setup.md](skills/google-dev-coding-models/references/mcp-skills-setup.md) · [file-slicing-and-gemma4.md](skills/google-dev-coding-models/references/file-slicing-and-gemma4.md) · [project-genie-prompting.md](skills/google-dev-coding-models/references/project-genie-prompting.md) |
| [`google-shopping-finance-home`](skills/google-shopping-finance-home/SKILL.md) | **Shopping, Money & Lifestyle · Tips 34–47** | Personal Intelligence (read-only Wallet, Drive, Photos, Gmail privacy boundaries), Chrome side-panel research, 10-prompt budget & Gmail zombie subscription audit, Lens/Circle vintage thrifting, gift prompts, Universal Cart (60B Shopping Graph + UCP), Price Insights & 30-day lows, Gemini for Home Continued Conversation + 100 voice prompts, AI Mode room decor, Gemini stylist & Photos wardrobe, kitchen swaps, Google Health Coach (ex-Fitbit), YouTube Custom Feeds / Ask YouTube / Ask Music | [budget-holiday-prompts.md](skills/google-shopping-finance-home/references/budget-holiday-prompts.md) · [gemini-home-100-prompts.md](skills/google-shopping-finance-home/references/gemini-home-100-prompts.md) |
| [`google-travel-maps-eyewear`](skills/google-travel-maps-eyewear/SKILL.md) | **Travel · Tips 48–55** | AI Mode Canvas travel itineraries (`help me plan`, photo-vibe search, public share & fork), Google Intelligent Eyewear (Gentle Monster / Warby Parker gestures & 70+ lang translation), Google Flights Flight Deals, Ask Maps (300M places, Docs export, agentic appointment calls, saved-list live availability), Immersive 3D Navigation & hands-free car/walk/bike nav, budget trip comparisons, AI Mode flight price tracking, points/miles awards & Google Pay hotel booking | [travel-prompts-and-gestures.md](skills/google-travel-maps-eyewear/references/travel-prompts-and-gestures.md) |
| [`google-photos-video-creation`](skills/google-photos-video-creation/SKILL.md) | **Photos & Video · Tips 56–61** | Photos Create tab (6 chainable tools incl. Veo 3 Photo-to-video), Video Remix & Gemini Omni (25+ verbatim prompts, 3s video ref, first/last frame transitions, 360p→4K), beat-matched Video Maker, Ask Photos & per-photo Ask button (9 workflows), 2026 Recap, Personal Intelligence + Nano Banana 2, Nano Banana 3 (tap/doodle isolation, flat-to-layers auto-inpainting, exact hex/fonts, transparent PNG, Live Editable SVG in API/Flow, SynthID + C2PA) | [gemini-omni-prompts.md](skills/google-photos-video-creation/references/gemini-omni-prompts.md) · [nano-banana-and-photos.md](skills/google-photos-video-creation/references/nano-banana-and-photos.md) |
| [`google-safety-privacy-family`](skills/google-safety-privacy-family/SKILL.md) | **Safety & Family · Tips 62–70** | Ask Family Link conversational controls, SynthID Detector & C2PA verification, Google Ads `"How this ad was made"` & My Ad Center, 5-layer account hardening (Security Checkup + `g.co/passkeys` + 2SV + up to 10 Recovery Contacts), 6-step anti-scam ad playbook, Pixel 11 Gemini Nano Call Screen & Android 17 Dec QPR security suite, Circle to Search / Lens scam text check, Android 17 built-in PIN Parental Controls | [security-checklists-and-sources.md](skills/google-safety-privacy-family/references/security-checklists-and-sources.md) |

---

## Quick Start & Installation

### Option 1: Built-in Local Installer Script

Clone the repository and install all 9 skills via symlink (or pass `--copy` to copy instead):

```bash
# Preview install targets without modifying files
./scripts/install.sh --target agents --dry-run

# Install to ~/.agents/skills (Antigravity / Codex / generic Agent Skills)
./scripts/install.sh --target agents

# Install to Google Antigravity global directory (~/.gemini/config/skills)
./scripts/install.sh --target antigravity

# Install to Claude Code global directory (~/.claude/skills)
./scripts/install.sh --target claude

# Install to OpenAI Codex global directory (~/.codex/skills)
./scripts/install.sh --target codex
```

### Option 2: `skills.sh` CLI (with authenticated GitHub access)

```bash
# List available skills in this repository
npx skills add Vincentqyw/google-ai-2026-skills --list

# Install a specific skill globally
npx skills add Vincentqyw/google-ai-2026-skills --skill google-dev-coding-models --global
```

### Option 3: Project-Level Skills

Copy any folder under `skills/` into your repository's `.agents/skills/`, `.claude/skills/`, or `.codex/skills/` directory for automatic progressive loading.

---

## Repository Structure

```text
google-ai-2026-skills/
├── README.md                            # English overview (this file)
├── assets/
│   ├── cover.png                        # Hero cover banner
│   └── logo.svg                         # Vector brand mark
├── docs/
│   └── README_CN.md                     # Simplified Chinese documentation (简体中文)
├── scripts/
│   ├── install.sh                       # Symlink / copy installer for local agent runtimes
│   └── validate_skills.py               # Automated spec, link & 70-tip coverage validator
├── skills/                              # 9 modular Agent Skills (SKILL.md + references/)
│   ├── google-ai-2026-navigator/
│   ├── google-workspace-chrome-workflows/
│   ├── google-gemini-agents-live/
│   ├── google-learning-research/
│   ├── google-dev-coding-models/
│   ├── google-shopping-finance-home/
│   ├── google-travel-maps-eyewear/
│   ├── google-photos-video-creation/
│   └── google-safety-privacy-family/
└── sources/
    └── google-2026-70-tips-catalog.md   # Complete 70-tip & 110-link primary source index
```

### Validation

Run the automated integrity checker anytime after editing skills:

```bash
python3 scripts/validate_skills.py
```

It validates YAML frontmatter (`name` and `description <= 1024` chars), `SKILL.md` length (`<= 500` lines), relative reference link integrity, and verified `70/70` tip coverage across all domain skills.

---

## Primary Sources

- **Original X Article (`@NewsFromGoogle`)**: https://x.com/newsfromgoogle/status/2135763894199050439
- **Official Google Blog Roundup**: https://blog.google/innovation-and-ai/technology/ai/google-ai-tips-2026/
- **Full 70-Tip & 110-Link Catalog**: [sources/google-2026-70-tips-catalog.md](sources/google-2026-70-tips-catalog.md)
