# STATUS — Medication Interaction QA CLI

## What was built

A Python command-line tool that answers medication interaction questions using local LLMs. Runs fully offline — no API keys, no cloud, no data leaves the machine.

**Files created:**

| File | Purpose |
|---|---|
| `LICENSE` | MIT license, Copyright (c) 2026 Asdale Dynamics, LLC |
| `README.md` | Usage docs, disclaimer, config guide, testing info |
| `idea.md` | Idea definition with problem, who, today, alternatives, verdict |
| `config.example.yaml` | Example config pointing to localhost:11434/v1 |
| `medinteract/__init__.py` | Package init, version 1.0.0 |
| `medinteract/__main__.py` | Entry point for `python -m medinteract` |
| `medinteract/cli.py` | Core CLI: arg parsing, LLM prompt, output formatting |
| `medinteract/config.yaml` | Default config with localhost:11434/v1 + llama3 |
| `tests/test_cli.py` | 9 pytest tests, all pass offline, mocked requests |
| `.gitignore` | Excludes __pycache__ and pytest cache |
| `.git/` | Git repo, initial commit |

**How it works:**

1. User provides medications (comma-separated) and a question via `--meds` and `--question` or interactive mode
2. Config is read from `medinteract/config.yaml` (endpoint, model, temperature, max_tokens)
3. A prompt is sent to any OpenAI-compatible local LLM (Ollama, LM Studio, etc.)
4. The model returns a plain-English verdict with disclaimer text
5. CLI prints the verdict + medications + question + mandatory disclaimer

## How to run it

### Prerequisites

- Python 3.9+
- A local LLM server exposing an OpenAI-compatible API
  - Ollama: install [Ollama](https://ollama.ai), run `ollama serve`, pull a model (e.g., `ollama pull llama3`)
  - LM Studio: start the local server
- `pip install requests` (stdlib-compatible, requests is the only dependency)

### Install

```bash
pip install requests
```

### Configure

```bash
# config.yaml already exists in the package with defaults:
endpoint: http://localhost:11434/v1
model: llama3
temperature: 0.3
max_tokens: 500
```

Edit `medinteract/config.yaml` if your model uses a different name or port.

### Run the CLI

```bash
# Non-interactive mode
python -m medinteract --meds "warfarin, amiodarone" --question "Do warfarin and amiodarone interact?"

# Interactive mode
python -m medinteract
```

### Example output

```
Medication Interaction Check — Education Only

Medications: warfarin, amiodarone
Question: Do warfarin and amiodarone interact?

Verdict: Amiodarone can increase warfarin's blood-thinning effect, raising bleeding risk. Your INR should be monitored more closely if you take both together.

Disclaimer: This is educational information only and is not medical advice. Always consult your pharmacist or doctor before starting, stopping, or changing any medication.
```

### Testing

```bash
pip install pytest
pytest
```

All 9 tests pass offline with mocked network responses. No API keys or external services required.

## Verification results

- **Tests:** 9/9 passed with `python3 -m pytest tests/ -v`
- **CLI help:** `python -m medinteract --help` works
- **Error handling:** Missing args exits with code 1, clear error messages
- **Config loading:** YAML config loads correctly with fallback defaults
- **Mocked LLM interaction:** `check_interaction()` works with mocked `requests.post`
- **Disclaimer:** Prompt construction explicitly requires the disclaimer text

## Known gaps

- No live LLM server running in this environment — integration test against a real local LLM not verified
- Only tested with mocked `requests.post`; actual Ollama/LM Studio connectivity depends on local setup
- Config file defaults to Ollama on port 11434; other endpoints require editing `medinteract/config.yaml`
- No Windows-specific testing performed
- The LLM's actual response quality depends on the model installed locally (llama3, mistral, etc.)
- No coverage threshold enforced beyond "all tests pass"
- No `.github/workflows` (per requirements)