# Gemini Docs MCP, Agent Skills & Machine-Readable Docs Setup (Tip 31)

Benchmark: Combining **Gemini Docs MCP** + **Gemini Agent Skills** yields a **96.3% pass rate** and **63% fewer tokens per correct answer** vs. vanilla prompting (Google April 2026 evals).

## 1. Gemini Docs MCP Server Configuration

Endpoint: `https://gemini-api-docs-mcp.dev`  
Tools exposed: `gemini_search_docs` (topic/query search) and `gemini_get_doc` (full Markdown page read).

### Auto-Detect Installer
```bash
npx add-mcp "https://gemini-api-docs-mcp.dev"
```

### Claude Code
```bash
claude mcp add --transport http geminiDocs https://gemini-api-docs-mcp.dev
```
Verify: `/mcp` and `/skills`.

### Cursor (`~/.cursor/mcp.json` or `.cursor/mcp.json`)
```json
{
  "mcpServers": {
    "geminiDocs": {
      "url": "https://gemini-api-docs-mcp.dev"
    }
  }
}
```
Verify: `Settings > Features > MCP` and `Settings > Rules`.

### OpenAI Codex
```bash
codex mcp add geminiDocs --url https://gemini-api-docs-mcp.dev
```
Or in `~/.codex/config.toml`:
```toml
[mcp_servers.geminiDocs]
url = "https://gemini-api-docs-mcp.dev"
```
Verify: `codex mcp list` and `.codex/skills/` or `~/.codex/skills/`.

### VS Code (Copilot) (`.vscode/mcp.json`)
```json
{
  "servers": {
    "geminiDocs": {
      "type": "http",
      "url": "https://gemini-api-docs-mcp.dev"
    }
  }
}
```
Verify: `Extensions > MCP` and **Select Tools** in Copilot Chat.

### Google Antigravity (All-in-One Plugin: MCP + All 5 Official Skills)
- **UI**: `Settings > Customizations > Build with Google Plugins` → install **Gemini API**.
- **CLI**:
```bash
agy plugin install https://github.com/google-gemini/gemini-skills
```
Verify: `Customizations > Connections` and `/skills list`.

## 2. Official Gemini Agent Skills (`google-gemini/gemini-skills`)

```bash
# List available skills
npx skills add google-gemini/gemini-skills --list

# Install globally via skills.sh
npx skills add google-gemini/gemini-skills --skill <skill-name> --global

# Project-local install (if resolving global skill conflicts)
npx skills add google-gemini/gemini-skills --skill gemini-api-dev

# Alternative: Context7
npx ctx7 skills install /google-gemini/gemini-skills <skill-name>

# Offline CLI skill install (no Node/npx required)
gemini-api install-skill --agent antigravity --global
```

| Skill Name | Purpose |
| :--- | :--- |
| `gemini-api-dev` | Interactions API + `google-genai` (Py) / `@google/genai` (TS); streaming, structured output, tool calling, image/TTS, Deep Research, server-side state, legacy migration |
| `gemini-api-cli` | Stateless `gemini-api` CLI for shell agents & CI (media gen, YouTube/PDF/audio/video analysis, `--usage`/`--schema`/`--dry-run`) |
| `gemini-live-api-dev` | Real-time WebSocket audio/video via Gemini Live API (ephemeral tokens, session resumption, VAD/barge-in, async tool calls, live translation) |
| `gemini-omni-flash-api` | Gemini Omni Flash video gen/editing via Interactions API + helper scripts (`upload_file.py`, `generate_video.py`, `prep_video.py`, `inspect_video.py`) |
| `genie-4-live-world` | Interactive world workflows (bundled in Antigravity Gemini API plugin) |

*Fallback*: If MCP is unavailable, skills fall back to `https://aistudio.google.com/llms.txt`.

## 3. Mount Skills in Managed Agents (Interactions API Python SDK)

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

interaction = client.interactions.create(
    agent="antigravity-preview-09-2026",
    input="Build a script that generates a 5-second video of a neon cityscape.",
    environment={
        "type": "remote",
        "sources": [
            {
                "type": "repository",
                "source": "https://github.com/google-gemini/gemini-skills",
                "target": ".agents",
            }
        ],
    },
)
```

## 4. Machine-Readable Docs Endpoints

```bash
# Content negotiation
curl --header "Accept: text/markdown" https://aistudio.google.com/docs/interactions-overview

# Direct .md paths
# https://aistudio.google.com/docs/coding-agents.md
# https://aistudio.google.com/docs/agent-setup-prompt.md
# https://aistudio.google.com/llms.txt
# https://aistudio.google.com/llms-full.txt
```

## 5. Verbatim Project Rules Template (`AGENTS.md` / `CLAUDE.md` / `.cursorrules`)

Place in the repository root and restart your editor/terminal after adding MCP or skills:

```markdown
# Gemini API Guidelines

- Before writing Gemini API code, consult the `geminiDocs` MCP server (`gemini_search_docs` / `gemini_get_doc`) or `https://aistudio.google.com/llms.txt`.
- Always use the current Google Gen AI SDK (`google-genai` for Python, `@google/genai` for TypeScript/JavaScript). Never use legacy SDKs (`google-generativeai` or `@google/generative-ai`).
- Use the Interactions API (`client.interactions.create`) for new applications unless a specific feature requires `generateContent`.
- Use current recommended models (see https://aistudio.google.com/docs/models) and avoid deprecated models.
```

**Verification Prompt**:
> `Look up the request schema for the Gemini Interactions API in the documentation.`

Expected behavior: Agent invokes `gemini_search_docs` on `geminiDocs` and writes `client.interactions.create` using `google-genai` or `@google/genai`.

## Official Sources

- https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-docsmcp-agent-skills/
- https://aistudio.google.com/docs/coding-agents
- https://github.com/google-gemini/gemini-skills
- https://aistudio.google.com/learn/gemini-api-skills
