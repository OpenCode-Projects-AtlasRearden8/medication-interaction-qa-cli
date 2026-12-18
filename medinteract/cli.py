"""Medication Interaction QA — local-LLM CLI for education only."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import requests

BASE_DIR = Path(__file__).parent


def load_config() -> dict:
    """Load config from config.yaml in the package directory."""
    config_path = BASE_DIR / "config.yaml"
    if config_path.exists():
        import yaml
        with open(config_path) as f:
            return yaml.safe_load(f)
    return {}


def check_interaction(medications: list[str], question: str, config: dict | None = None) -> str:
    """Send a medication interaction question to an OpenAI-compatible LLM and return the verdict."""
    if config is None:
        config = load_config()

    endpoint = config.get("endpoint", "http://localhost:11434/v1")
    model = config.get("model", "llama3")
    temperature = config.get("temperature", 0.3)
    max_tokens = config.get("max_tokens", 500)

    prompt = f"""You are a medication interaction educator. Answer the user's question in plain English.

Medications: {', '.join(medications)}
Question: {question}

Provide:
1. A brief plain-English verdict on what may happen when these medications are taken together.
2. What to watch for (side effects, monitoring, etc.).
3. What to discuss with a pharmacist or doctor.

End with a clear statement: "Disclaimer: This is educational information only and is not medical advice. Always consult your pharmacist or doctor before starting, stopping, or changing any medication."
"""

    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": temperature,
        "max_tokens": max_tokens,
    }

    url = f"{endpoint}/chat/completions"

    response = requests.post(url, json=payload)
    response.raise_for_status()

    data = response.json()
    content = data["choices"][0]["message"]["content"]
    return content.strip()


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        description="Check medication interactions using a local LLM.",
    )
    parser.add_argument(
        "--meds",
        required=False,
        help="Comma-separated list of medication names",
    )
    parser.add_argument(
        "--question",
        required=False,
        help="Your interaction question",
    )
    parser.add_argument(
        "--interactive",
        action="store_true",
        default=False,
        help="Run in interactive mode",
    )
    args = parser.parse_args(argv)

    if args.interactive or (not args.meds and not args.question):
        meds_input = input("Enter medications (comma-separated): ").strip()
        question_input = input("Enter your question: ").strip()
        meds = [m.strip() for m in meds_input.split(",") if m.strip()]
    else:
        meds = [m.strip() for m in args.meds.split(",") if m.strip()]
        question_input = args.question

    if not meds or not question_input:
        print("Error: medications and question are required.", file=sys.stderr)
        sys.exit(1)

    config = load_config()
    try:
        verdict = check_interaction(meds, question_input, config)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)

    print("\nMedication Interaction Check — Education Only")
    print(f"Medications: {', '.join(meds)}")
    print(f"Question: {question_input}")
    print()
    print(verdict)


if __name__ == "__main__":
    main()