# Gemini Agents & Live Prompts, Safety Rules & Sources (Tips 10–19)

## Verbatim Prompts & Workflow Examples

### Tip 10 — Notebooks in Gemini + NotebookLM Sync
- Student loop: Add class notes & PDFs to a Notebook → generate a **Cinematic Video Overview** in NotebookLM/Gemini Notebook → next day in Gemini app prompt: `"draft an essay outline on that exact material"`.

### Tip 12 & 13 — Gemini Live (Visual, Daily Brief, Inbox, Tasks in Gemini)
- Camera + Nano Banana: `"Reimagine this scene"`
- Daily Brief: `"What’s my daily brief?"`
- Chained Daily Brief → Tasks in Gemini (ex-Spark):
  1. `"What does my day look like?"`
  2. `"Can you grab those event invites from my email, create family calendar events for them, and include the driving times?"`
- Inbox triage: `"Any new emails?"` | `"Are there any urgent emails from the kids’ school today?"`
- Personal Intelligence recall: `"What was the name of that restaurant we went to when we visited New York last summer?"` | `"Can you pull up the recipe we talked about yesterday?"`
- Background Tasks in Gemini jobs: Turn a rambling voice brainstorm into a structured Google Doc outline; maintain a weekly high-protein vegetarian meal plan + grocery list from Docs recipes.

### Tip 14 & 17 — Gemini Intelligence (Create My Widget, Rambler, Device Assistance)
- Create My Widget descriptions: `"a dashboard for your upcoming trip"` | `"a monthly spending tracker"` | `"a race day countdown"`
- Device Assistance (Android 17+): `"clear up space on your device"` | `"check which apps can access your location"` | `"mute distractions while making sure important calls still come through"`

### Tip 15 — Chrome Auto Browse Delegated Tasks
- Android/Mobile chores: `"book parking for an event"` | `"update a recurring online order"` | `"organize travel for your next vacation"`
- Desktop categories: Compare products & add to cart; find/book travel by criteria; manage dining reservations & food delivery; search event tickets; draft communications & organize calendars; research job markets; fetch online finance receipts; administrative web chores.

### Tip 18 — Search Live Visual Responses
- Camera DIY: `"how to install a new shelving unit"`
- Visual card + local help: `"building a gingerbread house"` | `"want a local shop to mend your suede jacket"`

### Tip 19 — AI Mode Info Monitoring (`@rmstein`)
- `"New restaurants or pop-ups open near me"`
- `"Local holiday stuff to do with the kids"`
- `"Back in stock & price drop updates"`

## Chrome Auto Browse & Gemini Agent Safety Checklist

| Action Category | Auto Browse (Chrome) Behavior | Gemini Agent Tab Behavior |
| :--- | :--- | :--- |
| **Financial checkout / payment** | Mandatory manual **`Take over task`** | Voice or 1-tap approval (Google Pay / UCP in U.S.) |
| **Accepting Terms of Service / Creating accounts** | Mandatory manual **`Take over task`** | User confirmation / takeover |
| **Sending emails/messages, submitting forms, modifying data, scheduling events** | Mandatory user review & confirmation | Voice or 1-tap approval |
| **Sensitive financial or health sites** | Explicit confirmation before access | Explicit confirmation + hardware-isolated ACE VM |
| **Credential sign-in** | Uses Google Password Manager / Sign in with Google only with permission; raw passwords hidden | Uses Google Password Manager without revealing raw passwords |
| **Prompt injection / out-of-scope actions** | Dedicated prompt-injection detection & site/action scoping | Live monitoring & takeover via **Activity** view |

## Official Sources

- Tip 10: https://blog.google/innovation-and-ai/products/gemini-app/notebooks-gemini-notebooklm/
- Tip 11: https://blog.google/innovation-and-ai/products/gemini-app/switch-ai-assistants-transfer-history | https://gemini.google/import-memory/
- Tip 12: https://blog.google/products-and-platforms/products/gemini/gemini-live-camera-how-to/
- Tip 13: https://blog.google/innovation-and-ai/products/gemini-app/productivity-features-gemini-live/
- Tips 14 & 17: https://blog.google/products-and-platforms/platforms/android/gemini-intelligence-november-features-devices
- Tip 15: https://support.google.com/chrome/answer/16821166 | https://blog.google/products-and-platforms/products/chrome/gemini-in-chrome-android-auto-browse
- Tip 16: https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/ | https://gemini.google/overview/agent/
- Tip 18: https://blog.google/products-and-platforms/products/search/search-live-global-expansion/ | https://blog.google/products-and-platforms/products/search/search-live-visual-responses-gemini-4-live/
- Tip 19: https://x.com/rmstein/status/2104720139971404016
