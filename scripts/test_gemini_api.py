"""Quick smoke test to confirm Gemini text + embedding APIs respond."""
from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv
import google.generativeai as genai

ROOT_DIR = Path(__file__).resolve().parents[1]
ENV_PATH = ROOT_DIR / ".env"


def main() -> None:
    if ENV_PATH.exists():
        load_dotenv(ENV_PATH)

    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise RuntimeError("GOOGLE_API_KEY missing; populate .env before running this test.")

    genai.configure(api_key=api_key)

    model = genai.GenerativeModel(os.getenv("GEMINI_MODEL", "gemini-2.0-flash"))
    response = model.generate_content(
        "One-sentence greeting that references sustainable aviation fuel research."
    )
    print("Gemini completion:\n", response.text)

    embed_model = os.getenv("GEMINI_EMBEDDING_MODEL", "text-embedding-004")
    embedding = genai.embed_content(model=embed_model, content="Sustainable aviation fuel from algae feedstocks.")
    vector = embedding["embedding"]
    print("Embedding length:", len(vector))


if __name__ == "__main__":
    main()
