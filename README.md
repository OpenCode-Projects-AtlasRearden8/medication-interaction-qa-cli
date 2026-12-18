# Medication Interaction QA CLI

A command-line tool that answers medication interaction questions using local LLMs. Runs fully offline — no API keys, no cloud, no data ever leaves your machine. Education only, never medical advice. Always consult your pharmacist or doctor before making any changes to your medications.

## Who this is for

People who take multiple medications and want plain-English explanations of how drugs might interact with each other. Caregivers, patients managing chronic conditions, and healthcare students who need education about medication safety — without sending their medication list to a cloud service.

## How it works

You provide a list of medications and a question. The CLI sends a prompt to any OpenAI-compatible local LLM endpoint (such as Ollama or LM Studio). The model returns a plain-English verdict: what may interact, what to watch for, and what to discuss with a pharmacist or doctor — always with a clear disclaimer that this is education, not medical advice.

## Prerequisites

- Python 3.9+
- A local LLM server exposing an OpenAI-compatible API (e.g., Ollama with `ollama serve` on port 11434, LM Studio local server, or similar)
- The `requests` Python package

## Usage

Install dependencies:

```bash
pip install requests
```

Copy the example config file:

```bash
cp config.example.yaml config.yaml
```

Edit `config.yaml` to point to your local LLM endpoint (default: `http://localhost:11434/v1` for Ollama).

Run the CLI:

```bash
python -m medinteract --meds "warfarin, amiodarone" --question "Do warfarin and amiodarone interact?"
```

Or run interactively:

```bash
python -m medinteract
```

Example output:

```
Medication Interaction Check — Education Only

Medications: warfarin, amiodarone
Question: Do warfarin and amiodarone interact?

Verdict: Amiodarone can increase warfarin's blood-thinning effect, raising bleeding risk. Your INR should be monitored more closely if you take both together.

Disclaimer: This is educational information only and is not medical advice. Always consult your pharmacist or doctor before starting, stopping, or changing any medication.
```

## Configuration

Create a `config.yaml` file with:

```yaml
endpoint: http://localhost:11434/v1
model: llama3
temperature: 0.3
max_tokens: 500
```

- `endpoint`: Base URL of your OpenAI-compatible LLM server
- `model`: Model name to use (as registered with your server)
- `temperature`: Sampling temperature (0.0–1.0)
- `max_tokens`: Maximum tokens in the response

## Testing

Run the test suite:

```bash
pip install pytest
pytest
```

All tests run offline with mocked API responses — no network or API keys required.

## Disclaimer

This tool provides educational information only. It is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician, pharmacist, or other qualified health provider with any questions you may have regarding a medical condition or medication. Never disregard professional medical advice or delay in seeking it because of something you have read here.

## About

Built by Asdale Dynamics, LLC — Indiana, formed October 2026. Beginner-friendly AI education, local-first tools, and plain-English guides. Learn more at dylanasdale.github.io.

License: MIT (see LICENSE file)