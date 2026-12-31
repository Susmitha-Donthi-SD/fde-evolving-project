# Settlement Desk Copilot (SDC)

A copilot that helps Northbridge Securities settlement analysts clear **trade breaks** faster,
without adding risk. It triages a break, grounds its answer in the SOPs, looks up trade and
SSI data, drafts a counterparty message, and **waits for a human to approve** before it acts.

Project brief: [`docs/Evolving_Project_Settlement_Desk_Copilot.pdf`](docs/Evolving_Project_Settlement_Desk_Copilot.pdf)

## Team and roles (rotate every sprint)

8 members. Role numbers follow the brief: 1 Client Lead, 2 Solution Architect, 3 AI Builder,
4 Platform and DevOps, 5 Trust and Eval. Each member links their own role log in
[`docs/role-logs/`](docs/role-logs/).

| Member | Sprint 1 (Week 1) | Sprint 2 | Sprint 3 | Sprint 4 |
|--------|-------------------|----------|----------|----------|
| M1 · Susmitha Donthi | 1 · Client Lead ([role log](docs/role-logs/sprint-1-M1-client-lead-susmitha-donthi.md)) | | | |
| M2 · Pranav Achrekar | 3 · AI Builder | | | |
| M3 · Mohit Gupta | 4 · Platform and DevOps | | | |
| M4 · Mohan Nediyam | 5 · Trust and Eval | | | |
| M5 · Vijay Ingawale | To be allocated | | | |
| M6 · Shivendra Mishra | To be allocated | | | |
| M7 · Prabhat Chaurasiya (new addition) | To be allocated | | | |
| M8 · Amar Singh | To be allocated | | | |

> **Open:** no one holds **2 · Solution Architect** in Sprint 1 yet. Its deliverables (solution
> spectrum scan, options matrix, cost model with the Pricing Calculator) are drafted in
> `docs/03-options/` and need an owner from M5–M8.

## Layout

```
backend/                 Python (uv, FastAPI, ruff, pytest, mypy)
  src/sdc/
    domain.py            BreakType, TradeBreak, TriageResult, Approval ...
    config.py            settings from SDC_* env vars
    api/                 FastAPI app + routes (front door for the ops console)
    agent/               state.py, graph.py, nodes/ (intake → classify → retrieve → lookup → propose → [approval] → act)
    rag/                 ingest.py, retriever.py (local baseline → Bedrock Knowledge Base)
    llm/bedrock.py       Bedrock Converse wrapper
    mcp_servers/         trade_lookup/, ssi_lookup/ (read-only tools → MCP → AgentCore Gateway)
    services/            mock trade capture + SSI database
    integrations/        settlement_batch.py (legacy Settlement Core flat-file round trip)
    guardrails/          redaction + prompt-injection pre-filter
    observability/       redacting logging (→ Langfuse / OTel)
  tests/                 unit/ + api/
frontend/                React + TypeScript (Vite, Vitest, Testing Library, oxlint)
  src/api/               typed client for the backend
  src/components/        BreakList, ApprovalPanel
data/                    synthetic data only (sample breaks, trades, SSIs, SOPs)
docs/                    01-discovery … 07-runbook, role-logs/
evals/                   golden_set.jsonl, run_evals.py (offline eval gate)
infra/                   CDK or Terraform (Sprint 4)
.github/workflows/ci.yml lint + test + eval gate for both apps
```

## Getting started

Prerequisites: [uv](https://docs.astral.sh/uv/), Node 22+.

```bash
make install           # uv sync + npm install

make dev-backend       # http://127.0.0.1:8000  (OpenAPI docs at /docs)
make dev-frontend      # http://localhost:5173  (proxies /api to the backend)

make check             # ruff + mypy + oxlint, pytest + vitest, offline evals
```

Backend only:

```bash
cd backend
uv add <package>             # runtime dependency
uv add --dev <package>       # dev dependency
uv run ruff format . && uv run ruff check --fix .
uv run pytest                # -m "not integration" to skip AWS-dependent tests
```

Frontend only:

```bash
cd frontend
npm run dev | npm test | npm run test:watch | npm run lint | npm run build
```

AWS: the app runs offline by default (rule-based classifier, local SOP retrieval). For
Bedrock calls, use the sandbox's IAM role or `aws sso login`; copy `.env.example` to
`backend/.env` to set the model, Knowledge Base and Guardrail IDs.

## What the skeleton does today

- `GET /api/breaks` lists sample breaks; `POST /api/breaks/{id}/triage` runs the agent up to
  the approval interrupt; `POST /api/breaks/{id}/approval` approves / edits / rejects.
- Low confidence or suspected prompt injection in an email → **escalated**, no proposal.
- Account numbers are masked in all logs. Batch files to Settlement Core require an approver.

## Where each increment plugs in

| Increment | Where |
|-----------|-------|
| 1.0 First Converse call | `sdc/llm/bedrock.py` |
| 2.1 Structured triage JSON | `agent/nodes/classify.py` → return `TriageResult` from the LLM |
| 2.2 / 2.7 Tools → MCP | `mcp_servers/*/server.py`, `agent/nodes/lookup.py` |
| 2.3–2.5 SOP KB, retrieval baseline | `rag/`, `evals/` |
| 2.6 / 2.8 LangGraph + human approval | `agent/graph.py` (`StateGraph`, checkpointer, `interrupt()`) |
| 3.3 Front door / batch | `api/`, `infra/` |
| 3.4 Legacy integration | `integrations/settlement_batch.py` |
| 3.7 / 3.8 Guardrails, red-team | `guardrails/`, `docs/05-security` |
| 4.1–4.4 Golden set, evals, Langfuse | `evals/`, `observability/` |
| 4.6 CI/CD + IaC | `.github/workflows/`, `infra/` |

## Conventions

- Small PRs, one per increment, reviewed by someone in a **different role**.
- Disclose AI-assisted commits in the PR description; the author must be able to explain every line.
- No real client data, no secrets in the repo, no model keys in notebooks or logs.
- PRs that change prompts or retrieval must pass the offline eval (`make evals`).
