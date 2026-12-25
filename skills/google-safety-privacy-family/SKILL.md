---
name: google-safety-privacy-family
description: >-
  Security hardening, scam defense, AI provenance verification, ad transparency, and family
  parental-control runbooks across Google's 2026 ecosystem (Tips 62–70): Ask Family Link
  conversational parental controls, SynthID Detector & C2PA media verification, Google Ads
  "How this ad was made" & My Ad Center, 2-minute Google Security Checkup + Passkeys
  (g.co/passkeys) + 2SV defense-in-depth, 6-step modern ad-scam defense playbook, Pixel 11
  on-device Gemini Nano Conversational Call Screen & Android 17 Dec QPR security suite (blocking
  Developer Options during unknown calls, Advanced Protection Expert Features & 3-hour pause),
  Circle to Search / Lens scam text inspection, Android 17 built-in PIN-locked Parental Controls,
  and Google Account Recovery Contacts (up to 10 trusted people). Use when auditing Google
  account security, verifying AI-generated media, defending against call/SMS/ad scams, or setting
  up child screen-time controls (账号安全体检、通行密钥 Passkeys、防诈骗短信电话广告、AI水印检测 SynthID、家长控制、账号恢复联系人).
---

# Google Online Safety, Privacy, Security & Family Controls (Tips 62–70)

Executable checklists and exact defense workflows for account security, scam prevention, AI content verification, and family device management.

## 1. Conversational Parental Controls: Ask Family Link (Tip 62)

Built inside the **Google Family Link** app (`families.google/familylink/`, launching U.S. English):
- Inspect screen time & per-app habits, receive age-appropriate guidance (including **School Time** and **Parent-Managed Contacts**), and **modify device controls directly in chat**:
  - `"Lock Alex's phone for dinner"`
  - `"Adjust downtime to 8 p.m."`
  - `"Grant 30 minutes of bonus screen time"`
- *Privacy*: Parents can view/delete chat history anytime; **child screen-time data and parental control settings are NOT used to train generative AI models**.

## 2. Verify AI-Generated or Altered Media: SynthID Detector & C2PA (Tip 63)

Upload an **image, video, audio clip, or text** to **SynthID Detector** (`synthid.com`) — or verify directly inside the **Gemini app**, **Google Search**, and **Gemini in Chrome**:
- Scans both full files and sub-regions, pinpointing **specific visual regions** (images) or **timestamps/segments** (audio) carrying imperceptible **SynthID** watermarks (plus **C2PA Content Credentials** on Nano Banana 3 and Gemini Omni outputs).
- Covers Google AI models (**Gemini, Imagen, Lyria, Veo, Omni, Nano Banana**) and SynthID partners (e.g., **NVIDIA Cosmos** NIM, **GetReal Security**; text watermarking is open-sourced).
- *Scope caveat*: A clean SynthID scan confirms the absence of a SynthID watermark—not guaranteed human origin—since unwatermarked third-party models do not embed SynthID.

## 3. Audit Ads & Spot Modern Ad Scams (Tips 64 & 66)

- **Inspect AI Disclosures & Advertiser Identity (Tip 64)**: Click the **three-dot menu (`⋮`)** or **`i` icon** on any ad across **Search, YouTube, or Discover** → opens **My Ad Center** (`myadcenter.google.com`) → check **`"How this ad was made"`** (discloses generative AI creation/editing), registered business name, location, and verification status (full history in **Ads Transparency Center**). Manage ad topics anytime in My Ad Center.
- **6-Step Anti-Scam Ad Playbook (Tip 66)**:
  1. **Spot AI deepfake/impersonation red flags**: Prominent figures creating false urgency, demanding upfront payment, or promising outsized payouts → verify on official channels.
  2. **Scrutinize extreme deals**: Guaranteed stock of sold-out items or impossible shipping promises → check independent reviews.
  3. **Verify the advertiser** via `⋮` → My Ad Center / Ads Transparency Center.
  4. **Check URLs & checkout screen**: Catch lookalike domains in the address bar and confirm who handles booking, fees, and support.
  5. **Report suspicious ads** immediately via the **`⋮`** menu.
  6. **Sign in with Passkeys**: Cryptographically bound to the real domain — phishing lookalike sites cannot trick a passkey into authenticating.

## 4. 5-Layer Google Account Security & Recovery Stack (Tips 65 & 70)

Run this 5-layer hardening audit on `myaccount.google.com`:

1. **2-Minute Security Checkup** (`myaccount.google.com/security-checkup`): (a) Revoke unrecognized signed-in devices, (b) remove stale third-party OAuth/Gmail app access, (c) verify recovery email and phone.
2. **Passkeys (`g.co/passkeys` → `"Create a passkey"`)**: Authenticate via local fingerprint, face scan, or device PIN (biometrics never leave your device); phishing-resistant.
3. **Keep 2-Step Verification (2SV) Enabled Alongside Passkeys**: Defense-in-depth — prevents attackers from impersonating you and claiming a lost passkey.
4. **Recovery Contacts** (`myaccount.google.com/signinoptions/recoverycontacts`): Add **up to 10 trusted friends/family** to confirm your identity via a Google prompt/email if you lose your phone or get locked out. **Zero-access guarantee**: Recovery contacts never gain access to your account or personal data.
5. **Sign in with Google + Google Password Manager**: Minimize password sprawl across third-party retailers; sync and autofill strong passwords and passkeys cleanly.

## 5. Pixel 11 Call Screening & Android 17 Security Suite (Tip 67)

Key **Dec 2026 Android 17 QPR** & **Pixel 11** protections:
- **Conversational Call Screen (On-Device Gemini Nano)** *(Pixel 11+ & paired Pixel Watches, U.S.)*: In **Phone by Google** (automatic or manual), Gemini interrogates vague unknown callers conversationally on-device while streaming a live transcript so you pick up or hang up on your terms.
- **Take a Message**: Private on-device voicemail scam/spam screening (expanded Dec 2026 to India EN/HI, Japan, Germany, France, Spain, Italy, Canada FR).
- **Fake Call Detection** *(Android 12+ worldwide)*: Flags spoofed calls impersonating trusted contacts.
- **In-Call Social Engineering Lockdowns**: While on a call with an unknown number, Android blocks enabling **Accessibility**, disabling **Google Play Protect**, AND *(new Dec 2026)* enabling **Developer Options**.
- **Lock-Screen Quick Settings Auth** *(Dec 2026)*: Require unlock before toggling sensitive Quick Settings tiles while locked.
- **Android 17 Advanced Protection Upgrades**:
  - Single OS-wide switch hardening Chrome, Messages, Phone, and Play Protect.
  - **Expert Features Tier** (individual opt-in for high-risk users): **Intrusion Logging**, **USB Protection**, and **disabling Wi-Fi auto-reconnect**.
  - **3-Hour Temporary Pause**: Pause Advanced Protection for 3 hours with automatic re-enable.
  - **Android Enterprise Support**: Admins can enforce core Advanced Protection by policy (Expert features excluded from Enterprise for now).

## 6. Inspect Suspicious Texts with Circle to Search or Lens (Tip 68)

**Never tap links or reply to suspicious SMS/chat messages.** Instead:
- **Android (Circle to Search)**: Long-press the home button or navigation bar → **circle the suspicious message** → inspect the AI Overview for red flags and next steps → delete & block if flagged.
- **Android & iOS (Google Lens)**: Take a screenshot of the message → open **Google Lens** in the Google app → tap the screenshot for the same AI Overview analysis.

## 7. Android 17 Built-in Parental Controls vs. Family Link (Tip 69)

All devices updating to **Android 17** include a single **PIN-protected Parental Controls** hub directly in **Android Settings** (no parent app required):
- **On-device controls**: Daily screen-time limits, night **downtime schedules**, **Google Play content rating filters**, and per-app limits or blocks.
- **Upgrade to Google Family Link** (from the same screen) when you need remote management from a parent's phone: **School Time**, **Google Play purchase approvals**, **location alerts**, and **Ask Family Link** chat (Tip 62).

## Additional References

- For quick-audit checklists, URLs (`g.co/passkeys`, Security Checkup, Recovery Contacts, SynthID Detector), and all primary official sources, read [references/security-checklists-and-sources.md](references/security-checklists-and-sources.md).
