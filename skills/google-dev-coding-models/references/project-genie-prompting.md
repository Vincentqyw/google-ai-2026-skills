# Antigravity, AI Studio & Project Genie Deep Reference (Tips 27–30)

## 1. Google Antigravity Prompting & Plans Quick Reference (Tip 27)

- **Varun Mohan's Rule of Thumb**:
  > *"Build intuition for the capabilities of the models by prompting very ambitiously. Most people try to ask the model for small things — but the power comes when you can iterate over large components while giving the model clear ways to verify its output. Rule of thumb: Try to do something you feel it would not be possible for the agent to do for you and see how far you get!"*
- **Plugin Ecosystem (>50 tools)**: Canva, Figma, Vercel, Notion, Mobbin, Supabase, Context7, Netlify, Google Workspace (Gmail/Docs/Sheets/Slides), Google Cloud: Antigravity Apps (personal plans), MCP Apps, and the Gemini API plugin.
- **Mobile UI Highlights**: Pinned threads, `Needs you` filter, native push notifications only when blocked/finished, full-screen plan/doc viewer with inline passage commenting, line-by-line syntax-highlighted **Review Changes** code diffs, and pre-push terminal approvals.

## 2. Google AI Studio Build Mode Showcase & Patterns (Tip 29)

- **Frameworks**: React, Angular, Next.js (configurable in Settings).
- **Auto-Provisioned Backend**: Cloud Firestore + Firebase Auth (Sign-in with Google) + Secrets Manager (BYO third-party API keys).
- **Verbatim Prompt Example**: `"multiplayer experience using 3D particles"` (imports Three.js, writes real-time syncing logic, renders shared curl-noise 3D particles per user cursor).
- **Official Remixable Examples**: *Cosmic Flow* (3D multiplayer), *Neon Arena* (multiplayer FPS + AI bots + leaderboard), *Neon Claw* (3D physics claw machine), *GeoSeeker* (BYO Google Maps API + DB), *Heirloom Recipes* (collaborative Gemini catalog).
- **Android Build Flow**: Build tab → **`Build an Android app`** → Kotlin + Jetpack Compose → test in browser Android Emulator → install via ADB → publish to Google Play Internal Test Track.

## 3. Project Genie 5-Part Prompt Writing Guide (Tip 30)

*Access*: Google AI Ultra subscribers in the **U.S., 18+**.

1. **Describe the environment concretely**: Specify setting (forest, city, moon), modifiers (lush vs. wintry, bustling vs. empty, *"moon is made of cheese"*), structures/objects, weather (wind, snow), and art style (photo-realistic, cartoon, video game).
2. **Design the navigable character**: Define entity (*"a tiny blue giraffe"*, *"a giant pixelated doll"*), locomotion (flies, rolls on wheels, runs backwards), and secondary motion effects (*"every time it hops forward, a puff of smoke follows behind it"*).
3. **Seed worlds from your own photos**: Upload a photo where **the character is centered in the frame** and **enough background is visible** to anchor the world; then add style/environment modifiers (*"dark and stormy"*, *"made of a slimy substance"*).
4. **Write short, declarative, sensory prompts**: Direct statements beat long prose.
   - Verbatim example: environment `"an underwater scene with lots of coral"` + character `"goldfish"`.
   - Tip: Refine wording in the **Gemini app** first, then validate with the **Nano Banana Pro** live preview before exploring.
5. **Toggle camera perspectives**: Use the **perspective button** to switch seamlessly between first-person and third-person views.

## Official Sources

- Tip 27: https://antigravity.google/ | https://blog.google/innovation-and-ai/technology/developers-tools/google-antigravity-varun-mohan/ | https://antigravity.google/blog/antigravity-mobile/
- Tip 28: https://blog.google/innovation-and-ai/products/gemini-app/turn-drawings-into-apps-gemini
- Tip 29: https://blog.google/innovation-and-ai/technology/developers-tools/full-stack-vibe-coding-google-ai-studio/ | https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-studio-io-2026/
- Tip 30: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/tips-prompt-writing-project-genie | https://deepmind.google/models/nano-banana/nano-banana-3/
