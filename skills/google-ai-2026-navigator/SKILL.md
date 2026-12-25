---
name: google-ai-2026-navigator
description: >-
  Master router and reference guide for Google's 2026 AI ecosystem covering all 70 official tips,
  models (Gemini 4 Helium/Neon/Carbon/Live/Live Translate, Gemini Omni, Nano Banana 3, Gemma 4),
  and subscription tiers (Free, AI Plus, AI Pro, AI Ultra, Workspace Team/Enterprise). Use when the
  user asks which Google AI tool, model, or subscription plan to pick for a goal, wants an overview
  of Google 2026 AI capabilities, or needs routing to a specific Workspace, Agent, Learning, Coding,
  Shopping, Travel, Media, or Safety skill (Google AI 2026 总览、选型路由、订阅对比、模型矩阵).
---

# Google AI 2026 Ecosystem Navigator (Tips 1–70)

Route any user goal across Google's 2026 AI stack to the right product, model, plan, and specialized skill in this repository. Synthesized from `@NewsFromGoogle` / Google Blog's *"70 of our most helpful tips and prompts of 2026"* and all 88 linked official deep-dive posts and developer docs.

## Skill Routing Table

Choose the specialized skill matching the user's primary intent before giving step-by-step advice:

| User Goal / Domain | Tips Covered | Activate Skill |
| :--- | :--- | :--- |
| Resume writing, Workspace voice (Gmail/Docs/Keep Live), Meet 63/70-lang Live Translate & Quick notes, Workspace Studio routines, Sheets `=AI`/Fill (3,000 cells + citations), native Markdown (`.md`) in Docs/Drive, Chrome Skills (`/` & `+`), Gmail AI Overviews, Google Vids Omni 1.2 Flash | Tips 1–9 | `google-workspace-chrome-workflows` |
| Gemini Notebooks (2-way sync), migrating AI history/preferences (`.zip`), Gemini Live camera/screen/background actions, Daily Brief & Tasks in Gemini (ex-Spark), Chrome Auto Browse, Gemini Agent tab (ACE VMs, UCP, AI calling), Pixel Rambler & Create My Widget, Search Live visual responses, AI Mode Info Monitoring | Tips 10–19 | `google-gemini-agents-live` |
| Gemini Canvas (+ Deep Research → Create pipeline), Gemini Notebook audio recorder / voice / ~60s Short Video Overviews / Co-Create Review toggle, Interactive 3D models & simulations, Search Study Tools (9 standardized exams, Generative UI, Lens coaching), Circle to Search multi-object, Translate Pronunciation Practice & Live Translate | Tips 20–26 | `google-learning-research` |
| Google Antigravity (Neon/Carbon/Hydrogen/Orchestrator, `/swarm`, `/boost`, Remote Agents/Control, Mobile), Canvas sketch-to-app, AI Studio Build Mode (React/Angular/Next.js + Firebase + Workspace + Native Android Kotlin/Compose), Project Genie, Gemini Docs MCP + Agent Skills, Gemini API File Slicing Controls, Gemma 4 offline open models | Tips 27–33 | `google-dev-coding-models` |
| Personal Intelligence (Wallet read-only/Drive/Photos/Gmail), Chrome side-panel research, 10-prompt budget & Gmail subscription audit, Lens/Circle thrifting, gift & holiday prompts, Universal Cart (UCP/60B Shopping Graph), Price Insights, Gemini for Home (Continued Conversation, Ask Home, 100 voice prompts), AI Mode room decor, Gemini stylist & Photos digital wardrobe, kitchen swaps, Google Health Coach, YouTube custom feeds/Ask YouTube/Ask Music | Tips 34–47 | `google-shopping-finance-home` |
| AI Mode Canvas travel planning, Google Intelligent Eyewear (Gentle Monster/Warby Parker/Samsung), Google Flights Flight Deals, Ask Maps (300M places, itineraries, Docs export, agentic appointment calls, saved-list live availability), Immersive Navigation & hands-free car/walk/bike + Landmark Nav, budget trip comparisons, AI Mode flight tracking / points & miles / direct hotel booking | Tips 48–55 | `google-travel-maps-eyewear` |
| Google Photos Create tab (6 tools + Veo 3 Photo-to-video), Video Remix & Gemini Omni ("Nano Banana for video"), beat-matched Video Maker, Ask Photos & Ask button, 2026 Recap, Personal Intelligence + Nano Banana 2, Nano Banana 3 (tap/doodle isolation, flat-to-layers auto-inpaint, hex/font precision, transparent PNG, Live Editable SVG) | Tips 56–61 | `google-photos-video-creation` |
| Ask Family Link conversational controls, SynthID Detector & C2PA verification, Google Ads `"How this ad was made"` & My Ad Center, Security Checkup + Passkeys (`g.co/passkeys`) + 2SV, 6-step anti-scam ad playbook, Pixel 11 Gemini Nano Call Screen & Android 17 Dec QPR security suite, Circle to Search / Lens scam text check, Android 17 built-in Parental Controls, Recovery Contacts (up to 10) | Tips 62–70 | `google-safety-privacy-family` |

## 2026 Model Selection Quick Guide

Match the task to the current 2026 Google model family instead of deprecated names:

| Model Family | Primary Role | Where Available |
| :--- | :--- | :--- |
| **Gemini 4 Hydrogen** | Fast execution, 4 adjustable thinking levels, cheap text-layer skimming (`gemini-4-hydrogen`) | Antigravity, Gemini API, AI Studio |
| **Gemini 4 Neon** | Everyday coding & multimodal workhorse (`gemini-4-neon`) | Antigravity, Gemini API, AI Pro/Ultra |
| **Gemini 4 Carbon** | Heaviest reasoning, architecture, verification | Antigravity, AI Ultra, Search (Pro+) |
| **Gemini Helium** | Consumer fast/everyday tier model | Gemini app (AI Plus/Pro/Ultra), Antigravity |
| **Orchestrator** | Dynamic mid-task Carbon ↔ Hydrogen re-planning (19% faster, 24% less quota on Terminal-Bench 4.0) | Antigravity (AI Ultra) |
| **Gemini 4 Live / Live Translate** | 0.39s TTFA voice/video, proactive video, 63–70+ lang speech translation (<2s offset, auto echo reduction) | Gemini Live, Search Live, Meet, Translate app, Eyewear, Live API |
| **Gemini Omni / Omni 1.2 Flash** | Multi-turn conversational video editing & generation (360p draft → 4K, 15s single-take in Vids) | Gemini app, Google Flow, Photos Video Remix, Google Vids, Gemini API |
| **Nano Banana 3** | Precision spatial image editing, layer splitting, hex/font locking, transparent PNG, live editable SVG | Gemini app, Search, Notebook, Flow, AI Studio, Antigravity, Pics, Docs/Slides/Drive |
| **Gemma 4 (Apache 2.0)** | Offline open weights: **E2B / E4B** (edge/mobile/Pi, 128K, native audio), **12B** (16GB RAM, encoder-free multimodal + audio), **26B MoE** (3.8B active, 256K), **31B Dense** (256K) | Hugging Face, Kaggle, Ollama, LM Studio, LiteRT-LM, vLLM, llama.cpp, MLX |

## High-Value Hidden Bundle & Privacy Rules

Always remind users of these cross-cutting 2026 facts when recommending plans or tools:

1. **Hidden AI Pro / Ultra Bundles**: Both **Google Home Premium** ($10/mo value — unlocks Gemini Live on Home, camera history search, Home Brief) and **Google Health Premium** ($9.99/mo or $99/yr value — unlocks Google Health Coach) are **included at no extra cost** with **Google AI Pro** and **Google AI Ultra**.
2. **Quota Mechanics**: Consumer AI plans use **compute-based quotas resetting every 5 hours** up to a **weekly cap**, expandable with optional **AI Credits**.
3. **Personal vs. Workspace Split**: Features like **Personal Intelligence**, **Antigravity Mobile** (excludes Gemini Enterprise), **Notebooks in Gemini** (at launch), and **Interactive 3D Models** (excludes Edu/Workspace) have strict account-type boundaries.
4. **Regional Rollout Caveats**: Always check EEA/UK/Switzerland/Japan exclusions (e.g., Antigravity Mobile excludes EEA/UK/CH; Gmail AI Overviews personal excludes EEA/UK/CH/JP; upgraded agentic Gemini Live excludes UK/EEA; AI Mode Notebooks & Flight Price Tracking exclude EEA).

## Deep-Dive Reference

- For the full consumer & business plan matrix (Free, AI Plus, AI Pro, AI Ultra 5x/20x, Team Standard/Premium, Enterprise), quota tiers, regional exclusions, and 2026 product rename glossary (e.g., NotebookLM → Gemini Notebook, Fitbit → Google Health, Gemini Spark → Tasks in Gemini), read [references/plan-and-model-matrix.md](references/plan-and-model-matrix.md).
