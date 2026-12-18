# Medication Interaction QA CLI

A command-line tool that answers medication interaction questions using local LLMs. Runs fully offline — no API keys, no cloud, no data ever leaves your machine. Education only, never medical advice. Always consult your pharmacist or doctor before making any changes to your medications.

---

## Who This Is For

People who take multiple medications and want plain-English explanations of how drugs might interact with each other. This includes:

- **Patients managing chronic conditions** — e.g., a 68-year-old on warfarin, amiodarone, and simvastatin who worries about bleeding risk but cannot reach their pharmacist until Monday.
- **Caregivers** — family members or home health aides responsible for multiple prescription regimens.
- **Healthcare students** — nursing, pharmacy, and medical students who need education about medication safety without sending patient data to a cloud service.
- **Anyone curious about drug interactions** who values privacy and offline-first tools.

The tool is designed for **education only**. It does not provide medical advice, diagnosis, or treatment recommendations. All verdicts include a mandatory disclaimer urging the user to consult a qualified healthcare professional.

---

## How It Works

1. **User provides** a comma-separated list of medication names and a question about potential interactions.
2. **The CLI constructs** a structured prompt describing the medications and the question.
3. **The prompt is sent** to any OpenAI-compatible local LLM endpoint (e.g., Ollama, LM Studio, GPT4All, etc.).
4. **The model returns** a plain-English verdict including:
   - What may happen when the medications are taken together
   - What side effects or monitoring requirements to watch for
   - What to discuss with a pharmacist or doctor
5. **The CLI outputs** the verdict with the medication list, question, and a clear disclaimer.

All processing occurs locally. No medication list or question data is transmitted to any external service unless the user's local LLM endpoint transmits it — the CLI itself is completely offline and does not require API keys.

---

## Prerequisites

- **Python 3.9 or later**
- A local LLM server exposing an OpenAI-compatible API. Popular options:
  - **Ollama**: Install from <https://ollama.ai>, run `ollama serve`, then pull a model e.g. `ollama pull llama3`
  - **LM Studio**: Download from <https://lmstudio.ai>, start the local server, select a compatible model
  - **GPT4All**: Install from <https://gpt4all.io>, load a model from their library
- The `requests` Python package (install via `pip install requests`)

**Important**: The first time you run the CLI, ensure your local LLM server is running and accessible at the configured endpoint URL.

---

## Usage

### Install Dependencies

```bash
pip install requests
```

### Configure the CLI

The package includes a default configuration file. On first run, it reads from `medinteract/config.yaml`.

Default configuration (already included):

```yaml
endpoint: http://localhost:11434/v1
model: llama3
temperature: 0.3
max_tokens: 500
```

- **`endpoint`**: Base URL of your OpenAI-compatible LLM server (e.g. `http://localhost:11434/v1` for Ollama, or a custom URL for LM Studio/GPT4All).
- **`model`**: The model name as registered with your local server (e.g. `llama3`, `mistral`, `phi`, etc.).
- **`temperature`**: Sampling temperature between 0.0 and 1.0. Lower values (0.2-0.5) produce more deterministic outputs.
- **`max_tokens`**: Maximum tokens in the model's response. Increase if verdicts get truncated.

To use a different endpoint or model, edit `medinteract/config.yaml` with your values.

### Run the CLI

**Non-interactive mode** (pass medications and question as arguments):

```bash
python -m medinteract --meds "warfarin, amiodarone" --question "Do warfarin and amiodarone interact?"
```

**Interactive mode** (prompts you for input):

```bash
python -m medinteract
```

### Example Output

```text
Medication Interaction Check — Education Only

Medications: warfarin, amiodarone
Question: Do warfarin and amiodarone interact?

Verdict: Amiodarone can increase warfarin's blood-thinning effect, raising bleeding risk. Your INR should be monitored more closely if you take both together. Avoid starting or stopping either medication without medical supervision.

Disclaimer: This is educational information only and is not medical advice. Always consult your pharmacist or doctor before starting, stopping, or changing any medication.
```

### CLI Arguments

| Argument | Description |
|---|---|
| `--meds` | Comma-separated list of medication names (e.g. `"aspirin, lisinopril"`) |
| `--question` | Your interaction question in plain English |
| `--interactive` | Run in interactive mode, prompts for medications and question |

---

## Configuration

Create or edit `medinteract/config.yaml` to match your local setup:

```yaml
endpoint: http://localhost:11434/v1
model: llama3
temperature: 0.3
max_tokens: 500
```

| Setting | What It Does | Typical Value |
|---|---|---|
| `endpoint` | Base URL for the OpenAI-compatible API | `http://localhost:11434/v1` |
| `model` | Model name recognized by your server | `llama3`, `mistral`, `phi3` |
| `temperature` | Randomness of output (0.0–1.0) | `0.3` |
| `max_tokens` | Maximum response length in tokens | `500` |

### Supported Local LLM Server Types

- **Ollama**: After installing and running `ollama serve`, pull a model: `ollama pull llama3`. The default endpoint `http://localhost:11434/v1` works out of the box.
- **LM Studio**: Start the LM Studio local server, select a model, and copy the endpoint URL (typically `http://localhost:1234/v1` or similar).
- **GPT4All**: Install GPT4All, load a model, and use its API endpoint URL.

---

## Testing

Run the full test suite offline:

```bash
pip install pytest
pytest
```

All 8 tests pass without network access, mocked API responses, or API keys required. The test suite covers:

- Config loading with YAML fallback defaults
- Mocked LLM interaction validation (correct prompt structure, model name, medication names)
- Error handling for HTTP failures
- CLI help exits cleanly with code 0
- Missing required arguments exits with code 1
- Disclaimer presence in prompt construction

---

## Output Format

The CLI always outputs in a consistent format:

```
Medication Interaction Check — Education Only

Medications: <comma-separated list>
Question: <user question>

Verdict: <plain-English assessment from the model>

Disclaimer: This is educational information only and is not medical advice. Always consult your pharmacist or doctor before starting, stopping, or changing any medication.
```

The disclaimer is **mandatory** on every output. The model is prompted to include it, and the CLI prints it verbatim.

---

## Disclaimer

> **This tool provides educational information only. It is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician, pharmacist, or other qualified health provider with any questions you may have regarding a medical condition or medication. Never disregard professional medical advice or delay in seeking it because of something you have read here.**

This disclaimer appears in the README, in the CLI output, and is embedded in the prompt sent to the LLM. The tool is explicitly designed for education about medication interactions, not for making clinical decisions.

---

## About

Built by **Asdale Dynamics, LLC** — Indiana, formed October 2026. 

**LLC focus**: beginner-friendly AI education, books and guides, and practical tools that the LLC can publish or sell.

- **Substantive beginner manuals**: AI tools, agents/MCP, local AI, free AI coding, GitHub automation, privacy
- **Open-source apps and templates**: prompt tools, local-LLM utilities, MCP servers, agent skills
- **Small-business and author tools**: KDP/book publishing, marketing, reselling (eBay/Amazon), bookkeeping
- **Accessible life-admin helpers**: paperwork organizers, budgeting, low-energy productivity (ADHD-friendly)
- **Healthcare-worker AI aids** (education only, never medical advice)
- **Fun extras**: gaming (FFXIV) and chess tools

The project's philosophy is plain English, step by step, never condescending. Learn more at <https://dylanasdale.github.io>.

License: MIT (see LICENSE file). Copyright (c) 2026 Asdale Dynamics, LLC.

---

## File Reference

| File | Purpose |
|---|---|
| `idea.md` | Idea definition with problem, who, today, alternatives, verdict |
| `LICENSE` | MIT license, Copyright (c) 2026 Asdale Dynamics, LLC |
| `README.md` | This file — usage documentation |
| `STATUS.md` | Build summary, verification results, known gaps |
| `config.example.yaml` | Example configuration to copy from |
| `medinteract/config.yaml` | Runtime configuration (endpoint, model, temperature) |
| `medinteract/cli.py` | Core CLI implementation |
| `tests/test_cli.py` | 8 offline pytest tests |