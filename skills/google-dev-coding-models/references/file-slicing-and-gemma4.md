# Gemini API File Slicing Controls & Gemma 4 Offline Deployment (Tips 32–33)

## 1. Gemini API Native File Slicing Controls (Tip 32)

Upload files once via `client.files.upload` and request specific pages, tabs, cells, timestamps, and content layers server-side (no client-side LibreOffice, PDF renderers, or `ffmpeg`). Supported across **all Gemini 4 models** on Google AI Studio and Google Cloud's Gemini platform. Tokens are billed strictly for the requested slices.

### Supported Parameters by Media Type

| Media Type | Formats | Slice & Quality Controls | `content_layers` | Default (when omitted) |
| :--- | :--- | :--- | :--- | :--- |
| **Documents & Slides** | PDF, Office (`.docx`, `.pptx`), OpenDocument | `start_page`, `end_page`, `resolution` (`low`, `medium`, `high`) | `page_text`, `page_image` | Layout-preserving page images |
| **Spreadsheets** | `.xlsx`, `.xls`, `.ods` | `sheet_index`, `visible_cells`, `resolution` (`low`, `medium`, `high`) | `data`, `formulas`, `visuals` | Evaluated values, formulas, and sheet names across all tabs |
| **Video** | Standard video | `start_offset`, `end_offset`, `fps`, `resolution` (`low`, `high`) | `transcript`, `frames`, `audio` | Standard video processing |
| **Audio** | Standard audio | `start_offset`, `end_offset` | Audio stream | Full audio |

*Note*: Existing Files API size and page limits still apply to the uploaded file. File URIs can also be passed inside `function_result` payloads so agents dynamically inspect targeted slices.

### Verbatim Python Pattern: "Skim Cheap, Then Zoom In"

```python
from google import genai

client = genai.Client()
doc = client.files.upload(file="quarterly_report.docx")

# 1. Skim the whole document cheaply as extracted text.
skim = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {
            "type": "document",
            "uri": doc.uri,
            "mime_type": doc.mime_type,
            "processing": {
                "type": "static",
                "page_options": {"content_layers": ["page_text"]},
            },
        },
        {
            "type": "text",
            "text": "Which page has the revenue bridge chart?",
        },
    ],
)
print(skim.output_text)

# 2. Zoom into the target page at high resolution (reusing the same URI).
detail = client.interactions.create(
    model="gemini-4-neon",
    input=[
        {
            "type": "document",
            "uri": doc.uri,
            "mime_type": doc.mime_type,
            "resolution": "high",
            "processing": {
                "type": "static",
                "page_options": {
                    "start_page": 3,
                    "end_page": 3,
                    "content_layers": ["page_image"],
                },
            },
        },
        {
            "type": "text",
            "text": "Read the revenue bridge chart and footnotes on page 3.",
        },
    ],
)
print(detail.output_text)
```

---

## 2. Gemma 4 Open Models Offline Deployment Guide (Tip 33)

License: **Apache 2.0** across all 5 variants (built from Gemini 3 research; 140+ languages; native function calling, structured JSON, system instructions, OCR/chart reading).

### Variant Architectural Highlights
- **Gemma 4 E2B & E4B** (128K context, Text + Vision + **Native Audio**): Co-engineered with Pixel, Qualcomm, and MediaTek for phones, Raspberry Pi, and NVIDIA Jetson Orin Nano; AICore Developer Preview forward-compatible with **Gemini Nano 4**.
- **Gemma 4 12B** (Jun 2026, Text + Vision + **Native Audio**): First mid-sized Gemma with native audio; **unified encoder-free multimodal architecture** (vision uses a single matmul + positional embedding + normalizations; raw audio projected directly into text-token space) + **MTP (Multi-Token Prediction) drafters**. Runs on **16 GB VRAM or unified laptop memory** (<50% memory footprint of 26B MoE) with quality nearing 26B MoE.
- **Gemma 4 26B MoE** (256K context, **3.8B active**, Text + Vision): High tokens/sec latency-optimized MoE; **#6 open model** on Arena AI text leaderboard (Apr 2026); unquantized `bfloat16` fits on a single 80GB H100; quantized runs natively on consumer GPUs.
- **Gemma 4 31B Dense** (256K context, Text + Vision): Highest raw quality & fine-tuning base; **#3 open model globally** on Arena AI text leaderboard (Apr 2026); unquantized `bfloat16` fits on a single 80GB H100; quantized runs on consumer GPUs.

### Supported Runtimes, Weights & Tooling
- **Model Weights**: Hugging Face (pre-trained & instruction-tuned), Kaggle, Ollama.
- **Local / Edge Apps**: LM Studio, Ollama, **LiteRT-LM / LiteRT-LM CLI**, Google AI Edge Gallery App (E2B/E4B/12B), Google AI Edge Eloquent app (12B), Google AI Studio (31B / 26B MoE).
- **Serving & Fine-Tuning Frameworks**: `vLLM`, `llama.cpp`, `MLX`, `SGLang`, `Unsloth`, Hugging Face (`Transformers`, `TRL`, `Transformers.js`, `Candle`), `NVIDIA NIM` & `NeMo`, `Cactus`, `Baseten`, `Docker`, `MaxText`, `Tunix`, `Keras`.
- **Android & Agent Dev**: Android Studio Agent Mode, ML Kit GenAI Prompt API, AICore Developer Preview, official **Gemma Skills Repository** (for coding agents building with Gemma).
- **Cloud & Accelerators**: Google Colab, Vertex AI, Cloud Run, GKE, Sovereign Cloud; NVIDIA (Jetson Orin Nano → H100 → Blackwell), AMD ROCm, Google Trillium & Ironwood TPUs.

## Official Sources

- Tip 32: https://blog.google/innovation-and-ai/technology/developers-tools/file-slicing-controls/
- Tip 33: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/ | https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12b/
