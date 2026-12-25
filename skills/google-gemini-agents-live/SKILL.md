---
name: google-gemini-agents-live
description: >-
  Workflows, setup steps, safety/takeover rules, and prompts for Google's 2026 everyday AI
  assistants, proactive agents, and multimodal Live tools (Tips 10–19): Gemini Notebooks (two-way
  sync with NotebookLM/Gemini Notebook), migrating AI chat history & memory (.zip up to 5GB),
  Gemini Live camera/screen/background jobs, Daily Brief & Tasks in Gemini (formerly Spark),
  Pixel Create My Widget & Gboard Rambler, Chrome Auto Browse (local vs remote VM + confirmation
  taxonomy), the Gemini Agent tab (Agent Compute Engine, UCP, AI calling), Search Live visual
  responses, and AI Mode continuous Info Monitoring. Use when setting up personal AI assistants,
  migrating from another AI app, delegating browser/background errands, or troubleshooting Live
  and Agent features (个人智能助手、迁移聊天记录、Gemini Live 相机/每日简报、Chrome 自动浏览、Gemini Agent、Search Live、持续监控提醒).
---

# Google Gemini Agents, Live & Everyday Productivity (Tips 10–19)

Actionable instructions, exact UI paths, safety boundaries, and eligibility rules for Google's 2026 proactive assistant and multimodal Live ecosystem.

## 1. Organize Projects with Notebooks in the Gemini App (Tip 10)

Keep chats, PDFs, notes, and custom instructions scoped to one workspace with **two-way real-time sync to Gemini Notebook (formerly NotebookLM)**:

1. Click **`"New notebook"`** in the **left side panel** of `gemini.google.com`.
2. Move existing chats into the notebook, attach PDFs/docs/study notes, and set per-notebook **custom instructions**.
3. Use Gemini chat (blended with web search) for drafting/Q&A while simultaneously using **Gemini Notebook** exclusives (**Video Overviews**, **Cinematic Video Overview**, **Infographics**) on the exact same synced sources.
- *Exclusions*: Unavailable for under-18, Google Workspace, and Education accounts at launch; source limits scale by tier (5× on AI Plus/Pro; highest on Ultra).

## 2. Migrate Chat History & Preferences to Gemini (Tip 11)

Switch from another AI assistant without losing context (`gemini.google/import-memory/` — **Free**, **18+**, requires **Gemini Personalization** ON):

- **Transfer Preferences / Memory**:
  1. Open **Gemini Import settings** and copy Google's built-in preference prompt.
  2. Run that prompt in your previous AI assistant to export a structured summary of your style/preferences.
  3. Paste the summary back into **Gemini Import / Personalization memory settings**.
- **Import Chat History (`.zip`)**:
  1. Export your account archive from the prior AI platform (**Settings → Data Controls / Privacy**).
  2. Open **Gemini Settings → Import Chat History** and upload the **`.zip` file (max 5 GB)**.
  3. Imported threads appear in the left sidebar with an **imported chat icon** and remain searchable/continuable.
- **Important Caveats**:
  - **Text-only import**: Project files, attachments, and previously generated images/files are **NOT imported** — upload them separately.
  - **Cleanup**: Delete single threads via `More → Delete`, or wipe an entire import batch via the **trash icon** beside the import record in **Settings**.

## 3. Gemini Live: Visual Troubleshooting, Daily Brief & Background Jobs (Tips 12 & 13)

- **Camera & Screen Share (Tip 12)**: Tap **Live icon** in the Gemini app → enable **camera** (point at blinking error codes, manuals, store shelves, messy drawers) or **screen share** (app walkthroughs). Inside chat, switch seamlessly between voice and text, or point the camera and ask to **"Reimagine this scene"** to restyle surroundings with **Nano Banana**.
- **Upgraded Agentic Gemini Live (Gemini 4 Live, Android/iOS)**:
  - Point camera at store items → build a wishlist; scan storage bins → generate a **Google Sheet** inventory; compare products onscreen → compile a **Google Doc**.
  - Rattle off multiple errands, steer mid-sentence, then **hang up or lock your phone** — Gemini finishes in the background and notifies you when ready.
  - *Availability*: Free globally in **70+ languages/dialects**, **EXCLUDING U.K. and EEA**.
- **Daily Brief, Voice Gmail Triage & Tasks in Gemini (Tip 13)**:
  - **Setup**: Enable connected apps in **Gemini Personal Intelligence settings** → tap **Live**. Gemini auto-routes without manual mode toggles.
  - **Daily Brief** (*AI Plus+*): Spoken digest combining **Gmail + Calendar** (`"What’s my daily brief?"`, `"What does my day look like?"`).
  - **Voice Inbox Triage**: Hands-free **search, summarize, star, archive, or delete** emails (`"Are there any urgent emails from the kids’ school today?"`).
  - **Tasks in Gemini (formerly Gemini Spark)** (*AI Pro+*): Voice-initiated multi-step or recurring background jobs spanning **days or weeks** across Docs, Sheets, Drive, and web — continues even when the app is closed.

## 4. Pixel Custom Widgets & Gboard Rambler (Tips 14 & 17)

Part of **Gemini Intelligence** on Android (18+, select regions/languages):

- **Create My Widget (Tip 14)**: Long-press home screen → **`Widgets`** → **`Create`** → describe a custom widget in plain language (e.g., `"a dashboard for your upcoming trip"`, `"a monthly spending tracker"`, `"a race day countdown"`). Pulls live data from **Gmail, Google Calendar, and Google Search**; rolling out to Pixel 10/11 series, Galaxy S26 / Z Fold8 / Z Flip8, motorola signature 27, and **Pixel Watch**.
- **Rambler on Gboard (Tip 17)**: Speak unstructured thoughts into texts/emails via **Gboard**; automatically strips filler words (`"um"`) and formats crisp, ready-to-send text. Available on **Pixel 10 series, Pixel 11, and motorola signature 27**.
- *Sibling Android 17+ tools*: **Device Assistance** (conversational storage cleanup, location permission audit, VIP-only DND) and **Android Auto proactive suggestions**.

## 5. Multi-Step Browser Delegation: Chrome Auto Browse (Tip 15)

Delegate complex web workflows (event parking, updating recurring orders, travel/shopping comparisons, fetching finance receipts) to **Auto browse** in **Gemini in Chrome**.

- **Desktop Flow**: Chrome top bar → **`Ask Gemini`** → enter task → review execution plan → **`Start Task`**.
- **Android Flow**: Tap **Gemini icon** or **`⋮` menu** on Chrome's top bar (requires **AI Pro/Ultra in the U.S.**).
- **Live Controls**: `Switch tabs`, `Check your task`, `Take over task`, `Resume` / `Give back task`, `Stop` (side panel halts browsing; text box `Stop` cancels entire task).
- **Local vs. Remote Browser**:
  - *Local (Desktop)*: Uses your signed-in session; Chrome/device must stay awake (may fall back to cloud VM if closed).
  - *Remote (Cloud VM)*: Runs with device closed (the **only mode on mobile**); pauses at logins for manual takeover. Note: local & remote VM history must be deleted separately.
- **Exact Chrome Settings Paths**:
  - Enable/disable: `More (⋮) → Settings → AI innovations → Gemini in Chrome → Permissions → Let Gemini browse for you`
  - Revoke auto-login sites: `More (⋮) → Settings → AI innovations → Gemini in Chrome → Permissions → Sites Gemini can sign you in to → Close`
- **Hard Safety & Takeover Rules**:
  - **Mandatory manual `"Take over task"`**: (1) Finalizing financial transactions, (2) Accepting Terms of Service, (3) Creating an account.
  - **Mandatory user confirmation before**: Starting any browsing task, sending communications, modifying user data, submitting web forms, scheduling events, or accessing sensitive financial/health sites.
- **Eligibility**: Desktop requires **18+**, **U.S. or India**, **English**, latest Chrome, **personal Google Account** (no Incognito, no school accounts, **no iOS/iPadOS**, no Live chats), Safe Browsing = Standard/Enhanced, plan = **AI Plus/Pro/Ultra**.

## 6. Continuous Proactive Assistant: Gemini Agent Tab (Tip 16)

Open the Gemini app → select the **`"Agent"` tab** in the left menu for one continuous cross-device thread (Android, iOS, web, macOS, Windows):

- **Proactive Value**: Morning rundown + selective high-value nudges (unpaid invoice before late fee, calendar clash, missing rental car for a booked hotel). Adjust nudge preferences conversationally.
- **Transparency & Isolation**: Morphing Gemini logo shows active apps; inspect live progress or take over anytime in **Activity**; approve sends/purchases via **voice or 1-tap**. Background browsing runs in **hardware-isolated VMs** on **Google Cloud Agent Compute Engine**.
- **Deep Actions**: Password Manager sign-in (without revealing passwords), **Google Pay / UCP** deal checkout (U.S.), **AI business phone calls** for quotes/stock/bookings (U.S., CA, AU, NZ), and **Google Messages beta** (Android U.S., AI subscribers).
- *Rollout*: **Free** in **U.S., Canada, Australia, South Korea** (expanding).

## 7. Real-Time Multimodal Search Live & Info Monitoring (Tips 18 & 19)

- **Search Live with Visual Responses (Tip 18)** (*Free globally, 200+ countries, Android & iOS*):
  - Open **Google app** → tap the **Live icon under the Search bar** (or tap **Live** at the bottom of **Google Lens**).
  - Powered by **Gemini 4 Live**, displays real-time visual cards (step-by-step instructions, local stores, product comparisons, web links) onscreen **without interrupting** your voice/camera conversation.
- **AI Mode Continuous Info Monitoring (Tip 19)** (*Rolling out free globally in Google app*):
  - Tell AI Mode in plain language what to watch (ticket drops, weekend kids events, new pop-ups, price drops/restocks).
  - Continuously monitors **websites, forums, social posts, real-time feeds, and the 60B+ Shopping Graph** and sends Google app alerts with links; also proactively suggests monitors during normal searches.

## Additional References

- For verbatim voice/agent/monitoring prompts, full Auto Browse safety details, and official source links, read [references/prompts-and-safety.md](references/prompts-and-safety.md).
