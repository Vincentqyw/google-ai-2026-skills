---
name: google-workspace-chrome-workflows
description: >-
  Actionable workflows, UI shortcuts, settings toggles, and prompts for Google Workspace and
  Chrome AI features from 2026 (Tips 1–9): Gemini resume bullet writing, Gmail/Docs/Keep Live
  voice co-writing, Google Meet 63/70-language Live Translate and Quick notes with Workspace
  Studio post-call routines, Google Sheets Fill with Gemini and =AI (up to 3,000 cited cells),
  native Markdown (.md) coauthoring in Docs & Drive, one-click Skills in Chrome (/ and +),
  Gmail Search AI Overviews, and Google Vids Omni 1.2 Flash (15s single-take videos). Use when
  automating office work, writing resumes, configuring Meet/Gmail/Docs/Sheets/Vids AI features,
  or creating reusable Chrome Skills (办公效率、简历优化、会议实时翻译、纪要、表格填充、Markdown 协作、Chrome 快捷技能).
---

# Google Workspace & Chrome AI Workflows (Tips 1–9)

Concrete procedures, exact settings paths, quotas, and reusable prompts for Google's 2026 Work & Productivity stack.

## 1. Turn Rough Notes into Executive Resume Bullets (Tip 1)

Use this 4-step iterative workflow in the **Gemini app** (`gemini.google.com`):
1. Brain-dump raw, unedited notes covering past roles, metrics, and projects (plus the target job description).
2. Append the structured prompt template:
   > `Act as a professional resume writer. Use my raw, unedited notes about my past work and turn it into four high-impact resume bullets for a [TARGET ROLE] role. Start each bullet with a strong action verb. Keep the tone executive, clear, and ATS-friendly.`
3. Refine conversationally (quantify impact, trim jargon, align keywords to the JD).
4. Copy final bullets into your resume.

## 2. Hands-Free Voice Across Gmail, Docs & Keep (Tip 2)

Powered by **Gemini 3.5 Live / Gemini Audio models** and **Workspace Intelligence**:

- **Gmail Live** (*AI Plus/Pro/Ultra & Workspace*): Ask natural-language inbox questions hands-free instead of writing search operators (e.g., `"What’s my flight's gate number?"`, `"What are the key points we need to hit for this morning’s meeting?"`).
- **Docs Live** (*AI Pro/Ultra & Workspace*): Use as a spoken thought partner—not just dictation—to convert spoken brainstorms into project briefs, executive summaries, or client strategy memos. **Grant cross-app permission** to ground drafts in **Gmail, Drive, Chat, and the web**.
- **Keep Live** (*AI Plus/Pro/Ultra*): Speak stream-of-consciousness ideas; Keep structures them into lists and actionable notes **in the background** without typing.

## 3. Real-Time Speech Translation in Google Meet & Translate (Tip 3)

Powered by **Gemini 4 Live Translate** (upgraded Dec 2, 2026 from Gemini 3.5 Live Translate):

- **In Google Meet (`meet.google.com`)**: Works across **any combination of 63 languages** in 1:1 and team meetings. Each attendee independently toggles on translated **spoken audio + captions** in their preferred language without disrupting anyone else.
- **Latency & Accuracy Upgrades**: Initial Start Offset cut from `>3s` to `<2s`, improved divergent word-order pairs (e.g., English ↔ Hindi), and **automatic echo reduction** prevents speakers/phones/wearables from re-translating their own output.
- **Outside Meet**: Available across **70+ languages** in the **Google Translate app** (Android/iOS) with **any headphones**, and on **Intelligent Eyewear** (U.S. & South Korea).
- **Gemini 4 Live API Bonus**: 0.39s TTFA, adjustable thinking levels (79.6% Tau Voice v2), 2,000+ preset voices, custom voice replication (Tier 3 Gemini API with verbal consent), proactive video monitoring, and SynthID audio watermarking.

## 4. Populate Up to 3,000 Cited Cells in Google Sheets (Tip 4)

Use **Fill with Gemini** and the **`=AI` function** in **Google Sheets** (`sheets.google.com`):
- Populate, categorize, or research up to **3,000 cells per request**.
- Both features attach **clickable cell-level web source citations** so teams can audit facts directly inside the sheet.
- Available to eligible Google Workspace customers (Oct 2026 Workspace Drop).

## 5. Native Markdown (`.md`) Coauthoring in Google Docs & Drive (Tip 5)

Eliminate format conversion when collaborating on AI prompts, specs, or technical docs:
- Open `.md` files directly in **Google Docs** (verify the prominent **`.md` badge** in the document header) to edit with **real-time co-editing, comments, and version history**.
- Preview formatted Markdown natively inside **Google Drive** without exporting or converting.
- *Bonus Workspace Drop interop*: Open Office attachments straight from Gmail in Office Editing Mode (with Docs cross-references and Sheets charts/pivot tables) and use 1-click **"email latest version back to sender"** in the Share menu.

## 6. One-Click Reusable Prompt Workflows: Skills in Chrome (Tip 6)

> **Important Distinction**: Use **Gemini in Chrome** (toolbar icon or shortcut)—NOT `gemini.google.com` or `@gemini` omnibox chat, which lack tab-content sharing and Skills.

**Workflow**:
1. **Launch**: Click the **Gemini icon** in the Chrome desktop toolbar (or configured keyboard shortcut on Mac/Windows/ChromeOS).
2. **Create / Save**: Save any effective prompt straight from your **Gemini in Chrome chat history** as a Skill, create a new one, or add & remix one from the built-in **Skills Library**.
3. **Invoke**: Type **`/`** (forward slash) or click **`+`** → pick a Skill. It runs against the **active page PLUS any additional open tabs you select** (e.g., side-by-side product spec tables across shopping tabs, protein macros on any recipe page).
4. **Manage & Sync**: Type **`/`** → click the **compass icon** to browse/edit Skills. Skills automatically sync across signed-in Chrome desktop devices.
5. **Safety**: Confirms before sensitive actions (calendar events, emails); on-demand only; delete history in Gemini Apps Activity.
6. **Requirements**: Desktop only (**Mac, Windows, ChromeOS**), **English-US**, 18+.

## 7. Natural-Language Inbox Search: Gmail AI Overviews (Tip 7)

Ask plain-language questions right in the **Gmail search bar** for instant AI Overviews (plus AI thread summaries on personal Gmail).

**Troubleshooting Checklist (if AI Overviews don't appear)**:
1. Confirm Gmail UI language is set to **English**.
2. Verify **BOTH** end-user toggles are **ON**:
   - `Smart features in Gmail, Chat, and Meet`
   - `Google Workspace smart features`
3. Verify account eligibility: Workspace Business/Enterprise Starter/Standard/Plus, Frontline Plus, AI Pro for Education, AI Expanded Access, or consumer **AI Plus/Pro/Ultra** (**excludes personal accounts in EEA, UK, Switzerland, and Japan**).

## 8. Google Meet Quick Notes & Post-Call Workspace Studio Routines (Tip 8)

- **Quick Notes**: `"Take notes for me"` now defaults to a strict **1-page `Quick notes`** tab (decisions, action items, talking points) and uses it as the default post-meeting email summary. Detailed notes remain in the **`Full notes`** tab (full transcripts in document tabs).
- **One-Click Post-Call Routines**:
  - **Hard Prerequisite**: `"Take notes for me"` **must be turned on during the call**.
  - On the **Meet post-meeting screen**, open **`"Routines for this meeting"`** to 1-tap enable:
    1. **Draft a follow-up email** in Gmail.
    2. **Sync action items to Google Tasks**.
  - Scope routines to one-off calls, recurring series, or all meetings with note-taking enabled. Manage later in the **Workspace Studio Flows library** (`workspace.google.com/studio/`).
  - *Plans*: Quick notes includes consumer AI Pro/Ultra + Workspace Standard/Plus; Meet Routine Next Steps targets **Workspace Business/Enterprise Standard/Plus & AI Pro for Education**.

## 9. Longer AI Video Clips with Omni 1.2 Flash in Google Vids (Tip 9)

- **Fast launch**: Type **`vids.new`** in the browser.
- **Capabilities**: Generate **single-take 15-second AI video clips** with precise duration control, **1080p upscaling**, natural speech narration, and **reference image-to-video consistency** (upload static photos and preserve characters/scenes first-to-last frame).
- **Free Quotas**: Standard free quota is **3 × 15s videos/month** for any Google Account or Workspace user; **promotional boost (through January 31, 2027)** expands anyone with a Google Account to **25 AI videos/month** (up from 4).

## Additional References

- For verbatim Chrome Skill ideas, Workspace Studio automation templates, detailed plan gates, and all primary official URLs, read [references/prompts-and-rollout.md](references/prompts-and-rollout.md).
