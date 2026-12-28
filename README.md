# OmniDoc

Convert PDF files to clean Markdown using a locally-hosted **LFM3-Omni-2B** multimodal model (via `llama.cpp` server). Pages are rendered to images and sent to the model, preserving layout, headings, math, and tables — while skipping figure-heavy pages to avoid hallucinated content.

## Features

- 📄 **PDF → Markdown** with per-page conversion
- 🧮 **Math-preserving** — inline and display LaTeX kept intact
- 📊 **Table-aware** — simple tables come through as GitHub-flavored Markdown
- 🖼️ **Figure-safe** — pages dominated by images/diagrams are skipped automatically
- 🔌 **Local-only** — no cloud API calls; talks to your local `llama.cpp` server
- 🧩 **Simple CLI** — one command, one output file

## How it works

```
PDF ──► PyMuPDF ──► page PNGs ──► page filter ──► LFM3-Omni-2B (HTTP) ──► Markdown
                                      │
                                      └── skips figure-heavy pages
```

1. Each PDF page is rendered to a PNG at configurable DPI (`PDF_DPI`).
2. A lightweight heuristic checks whether the page is mostly images; if so, it's skipped with a placeholder comment.
3. Remaining pages are base64-encoded and sent to the model's `/v1/chat/completions` endpoint with a Markdown-extraction prompt.
4. Per-page Markdown is concatenated with `<!-- page N -->` markers and `---` separators.

## Requirements

- **Python 3.10** (via Conda — see setup below)
- A running **llama.cpp server** exposing an OpenAI-compatible API with the `LFM3-Omni-2B-GGUF` model loaded, including its `mmproj` vision projector
- Default endpoint: `http://localhost:9931/v1`

## Setup

### 1. Create and activate the environment

```bash
conda create -n OmniDoc python=3.10 -y
conda activate OmniDoc
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure

Copy `.env.example` to `.env` and adjust if needed:

```bash
cp .env.example .env
```

Key variables (see `.env.example` for the full list):

| Variable | Default | Description |
|---|---|---|
| `OMNI_BASE_URL` | `http://localhost:9931/v1` | Base URL of the llama.cpp server |
| `OMNI_MODEL` | `ggml-org/LFM3-Omni-2B-GGUF:Q4_K_M` | Model ID (must match `/v1/models`) |
| `OMNI_TIMEOUT` | `300` | Request timeout (seconds) |
| `OMNI_TEMPERATURE` | `0.1` | Low = more deterministic extraction |
| `OMNI_MAX_TOKENS` | `4096` | Max tokens per page response |
| `PDF_DPI` | `150` | Render DPI for PDF pages |
| `INPUT_DIR` | `data/input` | Default input folder |
| `OUTPUT_DIR` | `data/output` | Default output folder |

### 4. Verify the model server is reachable

```bash
curl http://localhost:9931/v1/models
```

You should see the `LFM3-Omni-2B` model listed with `"status": {"value": "loaded"}`.

## Usage

### Convert a single PDF

```bash
python -m src.cli path/to/your.pdf
```

Output is written to `data/output/<name>.md` by default.

### Convert with an explicit output path

```bash
python -m src.cli path/to/your.pdf -o path/to/output.md
```

### Example

```bash
python -m src.cli tests/samples/1706.03762.pdf
# → data/output/1706.03762.md
```

## Project structure

```
OmniDoc/
├── .env                    # Runtime config (gitignored)
├── .env.example            # Template config
├── .gitignore
├── README.md
├── requirements.txt
├── src/
│   ├── __init__.py
│   ├── config.py           # Loads .env → module constants
│   ├── pdf_render.py       # PDF → PNG per page (PyMuPDF)
│   ├── page_filter.py      # Figure-heavy page detection
│   ├── client.py           # HTTP wrappers for the model endpoint
│   ├── converter.py        # Orchestration: PDF → Markdown
│   └── cli.py              # Entry point
├── tests/
│   ├── __init__.py
│   ├── test.py             # Text-only endpoint smoke test
│   ├── test_vision.py      # Image endpoint smoke test
│   └── samples/
└── data/
    ├── input/              # Source PDFs 
    └── output/             # Generated Markdown 
```

## Testing

Run the smoke tests from the project root:

```bash
# Text-only endpoint check
python -m tests.test

# Vision endpoint check (requires a sample PDF in tests/samples/)
python -m tests.test_vision
```

## Known limitations

- **Figures and diagrams are not transcribed.** Pages dominated by images are skipped (`<!-- page N: figure-heavy, skipped -->`) to prevent hallucinated content. Captions on mixed text/figure pages are preserved as part of the normal text extraction.
- **Complex tables** (merged cells, multi-level headers) may lose column alignment when emitted as Markdown tables. Simple tables convert cleanly.
- **Footnote placement** may drift slightly from the original page position, though the footnote text itself is preserved.
- **Scanned PDFs without a text layer** will work, but quality depends on the scan clarity — the model receives rendered images, so it doesn't rely on embedded text.

## Requirements file

`requirements.txt`:

```
pymupdf
requests
python-dotenv
tqdm
pillow
```

