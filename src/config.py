# src/config.py
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_URL      = os.getenv("OMNI_BASE_URL", "http://localhost:9931/v1")
MODEL         = os.getenv("OMNI_MODEL", "ggml-org/LFM3-Omni-2B-GGUF:Q4_K_M")
TIMEOUT       = int(os.getenv("OMNI_TIMEOUT", "300"))
TEMPERATURE   = float(os.getenv("OMNI_TEMPERATURE", "0.1"))
MAX_TOKENS    = int(os.getenv("OMNI_MAX_TOKENS", "4096"))
PDF_DPI       = int(os.getenv("PDF_DPI", "150"))
INPUT_DIR     = Path(os.getenv("INPUT_DIR", "data/input"))
OUTPUT_DIR    = Path(os.getenv("OUTPUT_DIR", "data/output"))
OMNI_PROMPT   = os.getenv(
    "OMNI_PROMPT",
    "Convert this PDF page to clean GitHub-flavored Markdown.",
)