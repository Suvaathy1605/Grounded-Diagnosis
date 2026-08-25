# GROUNDed Diagnosis

## Evidence-First AI Linux Operations Assistant

> “The AI checks the machine before it answers.”

GROUNDed Diagnosis is a working local-first Linux operations assistant. Every supported diagnosis begins with a live `psutil` snapshot; the deterministic provider remains useful without an API key or external model. File search returns paths actually found on the host, and command execution is limited to a small read-only allowlist.

## Problem and Solution

Generic assistants can sound certain while guessing about a machine they cannot inspect. GROUNDed collects CPU, load, memory, disks, uptime, and process data first, validates the snapshot, and presents evidence alongside diagnosis, explanation, recommendation, risk, and confidence.

## Architecture

```mermaid
flowchart TD
  Q[Natural language query] --> I[Intent detection]
  I --> E[Evidence collector]
  E --> L[Live Linux data via psutil]
  L --> V[Evidence validation]
  V --> A[Deterministic or Ollama provider]
  A --> R[Evidence + diagnosis + risk]
  R --> C[User confirmation]
  C --> S[Fixed read-only execution]
```

## Features

- Live CPU, load average, memory, disk, partitions, uptime, and top processes.
- Evidence-first responses for slow systems, memory pressure, and disk usage.
- Real PDF, name, size, and recently modified file search under the home directory.
- `chmod -R 777` explanation with security implications and safer alternative.
- Dedicated safety engine with `LOW`, `MEDIUM`, `HIGH`, and `BLOCKED` risk levels.
- No shell interpolation, arbitrary subprocesses, secrets, or fabricated paths/statistics.

## Tech Stack

Python, FastAPI, psutil, subprocess; React, TypeScript, Vite, and Lucide icons. The `AIProvider` interface in `backend/app/ai/provider.py` is ready for an Ollama/Qwen implementation; `DeterministicProvider` is the default offline path.

## Installation and Running

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r backend/requirements.txt
python -m uvicorn app.main:app --app-dir backend --reload --port 8000
```

In another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173`. API docs are available at `http://localhost:8000/docs`.

## API

`GET /api/health`, `GET /api/system`, `POST /api/query`, `POST /api/search`, `POST /api/explain`, and `POST /api/execute`.

## Demo Scenarios

Try “Why is my system slow?”, “Why is my memory usage high?”, “How much disk space do I have?”, “Find PDF files”, and “What does chmod -R 777 do?”. A request such as `rm -rf /` is blocked by the independent safety engine.

## Safety Model

Evidence collection is read-only. Execution requires the API confirmation flag, a safety allowlist match, and a fixed argument mapping. Shell chaining, redirection, destructive filesystem tools, shutdown/reboot, formatting, and unknown commands are rejected.

## Future Scope

Add a local Ollama adapter, richer intent extraction, historical metric comparisons, systemd read-only inspection, and signed operator approval workflows.# Grounded-Diagnosis