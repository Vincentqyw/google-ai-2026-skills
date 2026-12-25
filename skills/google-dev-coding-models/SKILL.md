---
name: google-dev-coding-models
description: >-
  Technical runbook for Google's 2026 developer tools, coding agents, APIs, and open models
  (Tips 27–33): Google Antigravity (Gemini 4 Neon/Carbon/Hydrogen/Orchestrator, /swarm, /boost,
  Remote Agents, Remote Control, Mobile), Canvas sketch-to-app, Google AI Studio Build Mode
  (React/Angular/Next.js + Firestore/Firebase Auth + Workspace + Native Android Kotlin/Compose
  with browser Emulator & ADB), Project Genie world prompting, Gemini Docs MCP & Agent Skills
  (96.3% pass rate, 63% fewer tokens), Gemini API File Slicing Controls, and Gemma 4 Apache 2.0
  offline models (E2B, E4B, 12B encoder-free, 26B MoE, 31B Dense). Use when building apps,
  configuring coding agents for Gemini API, slicing files via API, or deploying Gemma 4 locally
  (编程开发、Antigravity /swarm、AI Studio 全栈与原生安卓、Gemini Docs MCP、文件切片省 token、Gemma 4 本地部署、Project Genie).
---

# Google Coding, Building & AI Development Runbook (Tips 27–33)

Technical architecture, exact setup commands, SDK patterns, and hardware specs for Google's 2026 developer stack.

## 1. Google Antigravity: Multi-Model & Multi-Agent Workflows (Tip 27)

Use **Google Antigravity** (`antigravity.google`) across Desktop App, Web App, **Antigravity Mobile** (Android/iOS/iPadOS), CLI (with **Agent View**), IDE extensions (VS Code, Visual Studio, JetBrains, Android Studio, Zed, Xcode, Eclipse), and Python SDK.

- **Choose the Right Model & Execution Mode**:
  - **Gemini 4 Neon**: Everyday workhorse across broad codebases.
  - **Gemini 4 Carbon**: Heaviest architecture, reasoning, and verification.
  - **Gemini 4 Hydrogen**: Fast execution with **4 adjustable thinking levels**.
  - **Orchestrator** *(AI Ultra)*: Dynamic mid-task **bidirectional re-planning** between Carbon and Hydrogen — achieves near-Carbon pass rates **19% faster** with **24% less quota** on Terminal-Bench 4.0.
  - **`/boost`** *(AI Pro+)*: Deep reasoning pass for hard problems.
  - **`/swarm`**: Use when a task outgrows one session (e.g., multi-package migrations). Coordinates parallel workers in **isolated workspaces** (preventing edit collisions) alongside **verifier agents** running tests and challenging diffs, inspected via the live Swarm UI (message board, roster, trajectory graph).
- **Async Cloud & Workstation Steering**:
  - **Remote Agents**: Run autonomously in isolated Google-managed cloud VMs connected to GitHub repos; track scannable checklists & live browser previews asynchronously, returning passed tests + PRs ready for review.
  - **Remote Control**: Pair Antigravity Mobile to desktop app/CLI (macOS/Windows/Linux/Googlebook) over an **encrypted connection** to steer heavy workstation builds and approve/deny terminal calls from your phone (foldables/tablets expand to split diff + chat).
- **Engineering Rule for Agentic Codebases**: Agents are only as reliable as their feedback loops—prioritize fast, deterministic tests, clean compiler/lint signals, isolated test envs, reusable skills, and living specs. Prompt ambitiously over large components with explicit verification criteria.
- **Key Mobile Caveats**:
  - Eligible accounts: Personal `@gmail.com`, **Gemini Team**, and **Workspace PAYG** — **Gemini Enterprise is NOT eligible** for Antigravity Mobile.
  - Geo exclusion: Antigravity Mobile is **excluded in EEA (incl. EU), UK, and Switzerland** (desktop/web/IDE/CLI remain available).

## 2. Sketch-to-App in Gemini Canvas (Tip 28)

Turn paper wireframes into interactive prototypes in 4 steps:
1. Photograph a hand-drawn mockup (habit tracker, budget tool, game board) and upload it to the **Gemini app**.
2. Select the **`Canvas`** tool below the prompt bar.
3. Prompt: **`"Can you code this app?"`**
4. Test interactively in the live preview window and iterate colors, fonts, or features in real time.

## 3. Full-Stack Web & Native Android Apps in Google AI Studio (Tip 29)

Use **Google AI Studio Build Mode** (`aistudio.google.com`, powered by the Antigravity coding agent):

- **Full-Stack Web**: Select **React**, **Angular**, or **Next.js** in Settings; auto-installs packages (**Framer Motion, Shadcn, Three.js**) and generates custom images via **Nano Banana**.
- **Built-in Backend & Secrets**: Auto-provisions **Cloud Firestore** + **Firebase Authentication** (Sign-in with Google) on approval; stores BYO API keys in **Settings → Secrets Manager**; supports real-time multiplayer state and direct **Google Sheets / Drive** integrations.
- **Visual Editing & Handoff**: Annotate directly on the preview via **Customize in Preview**; export 1-click to **Google Antigravity** carrying over **conversation history, project files, and secrets**.
- **Native Android Vibe Coding**: Select **`"Build an Android app"`** in Build tab → generates native **Kotlin + Jetpack Compose** with zero local SDK install → test on the **in-browser Android Emulator**, push to hardware via **ADB**, or publish to **Google Play Internal Test Track**.
- **Free Cloud Deployment**: Eligible new builders deploy their **first 2 apps to Google Cloud free, no credit card required** (existing billed projects default to Cloud Run Free Tier).

## 4. Interactive Worlds in Project Genie (Tip 30)

Prompt **Project Genie** *(U.S. Google AI Ultra, 18+)* with short, declarative, sensory descriptions (or centered-character photos with visible background), inspect and tune via **Nano Banana Pro** live preview, and toggle **first-person / third-person** exploration.
- For the full 5-part Project Genie prompt-writing formula and examples, read [references/project-genie-prompting.md](references/project-genie-prompting.md).

## 5. Ground Coding Agents with Gemini Docs MCP & Agent Skills (Tip 31)

Prevent stale SDK hallucinations (`google-generativeai` / deprecated models). Combining **Gemini Docs MCP** + **Gemini Agent Skills** achieved a **96.3% pass rate** with **63% fewer tokens per correct answer** vs. vanilla prompting.

**Quick Setup**:
```bash
# 1. Auto-install Gemini Docs MCP server (https://gemini-api-docs-mcp.dev)
npx add-mcp "https://gemini-api-docs-mcp.dev"

# 2. Install official Gemini Agent Skills (skills.sh)
npx skills add google-gemini/gemini-skills --list
npx skills add google-gemini/gemini-skills --skill gemini-api-dev --global

# 3. Antigravity all-in-one plugin (MCP + all 5 official skills)
agy plugin install https://github.com/google-gemini/gemini-skills
```
- **Always enforce current SDKs**: Use `google-genai` (Python) / `@google/genai` (TS/JS) and **Interactions API** (`client.interactions.create`), NEVER legacy `google-generativeai` / `@google/generative-ai`.
- **Machine-Readable Docs**: Append `.md` to any AI Studio doc URL, send `Accept: text/markdown`, or point agents to `https://aistudio.google.com/llms.txt` / `llms-full.txt`.
- For per-IDE configs (Claude Code, Cursor, Codex, VS Code, Antigravity), all 5 skills, Interactions API remote repo mounting, and the verbatim `AGENTS.md` template, read [references/mcp-skills-setup.md](references/mcp-skills-setup.md).

## 6. Gemini API Native File Slicing Controls (Tip 32)

Upload a PDF, Office (`.docx`, `.xlsx`, `.pptx`), OpenDocument (`.ods`), audio, or video file **once** via the **Files API** (`client.files.upload`), reuse `doc.uri` across turns or `function_result` calls, and inspect **only the exact slices and layers needed** — billing tokens strictly for inspected content across all **Gemini 4 models**.

- **Core Cost/Accuracy Pattern ("Skim cheap, then zoom in")**:
  1. Pass `content_layers: ["page_text"]` to **`gemini-4-hydrogen`** to locate the target page cheaply.
  2. Reuse the same `doc.uri` with `start_page` / `end_page`, `content_layers: ["page_image"]`, and `resolution: "high"` on **`gemini-4-neon`** to read dense charts/footnotes.
- **Supported Slice Controls**:
  - *Docs/Slides*: `start_page`, `end_page`, `resolution` (`low`/`medium`/`high`), `content_layers` (`page_text`, `page_image`).
  - *Spreadsheets*: `sheet_index`, `visible_cells`, `resolution`, `content_layers` (`data`, `formulas`, `visuals`).
  - *Video*: `start_offset`, `end_offset`, `fps`, `resolution` (`low`/`high`), `content_layers` (`transcript`, `frames`, `audio`).
  - *Audio*: `start_offset`, `end_offset`.

## 7. Run Gemma 4 Open Models Offline (Tip 33)

All 5 **Gemma 4** models ship under a permissive **Apache 2.0** license with **140+ languages**, native function calling, structured JSON, and system instructions:

| Variant | Active Params / Type | Context | Modalities | Target Hardware |
| :--- | :--- | :--- | :--- | :--- |
| **Gemma 4 E2B** | ~2B active | 128K | Text + Vision + **Audio** | Phones, Raspberry Pi, Jetson Orin Nano |
| **Gemma 4 E4B** | ~4B active | 128K | Text + Vision + **Audio** | Mobile, IoT, Pi, Jetson Orin Nano |
| **Gemma 4 12B** | 12B **encoder-free multimodal** + MTP drafters | Mid-size | Text + Vision + **Audio** | Laptops w/ **16 GB VRAM or unified RAM** (<50% footprint of 26B MoE) |
| **Gemma 4 26B MoE** | 26B total / **3.8B active** | 256K | Text + Vision | Consumer GPU (quantized) / single 80GB H100 (`bfloat16`); **#6 open model** Arena AI |
| **Gemma 4 31B Dense** | 31B dense | 256K | Text + Vision | Consumer GPU (quantized) / single 80GB H100 (`bfloat16`); **#3 open model** Arena AI |

- For the verbatim File Slicing Python snippet, full Gemma 4 runtimes (Ollama, LM Studio, LiteRT-LM, MLX, llama.cpp, vLLM, SGLang, Unsloth, Gemma Skills Repo), and source URLs, read [references/file-slicing-and-gemma4.md](references/file-slicing-and-gemma4.md).
