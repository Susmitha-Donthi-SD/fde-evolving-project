# 01 · Pain-point log and "is it an agent?" screen (Increment 1.2)

| | |
|-|-|
| **Drafted by** | **M1 · Client Lead, Sprint 1 · Susmitha Donthi**, from the Day 2 interviews |
| **Increment** | 1.2 (acceptance: every pain point tagged **Rule, RPA, Workflow, RAG or Agent**, with one line of why; **at least 2 explicitly rejected as agent candidates**) |
| **Review** | AI Builder (Pranav Achrekar) and the Sprint 1 Solution Architect: check the tags against the rung placements in [`../03-options/README.md`](../03-options/README.md) |
| **Replaces** | The first-pass "Break types tagged with evidence" table in [`README.md`](README.md), which used mixed labels ("Workflow + LLM draft", "Deterministic alert"). This screen uses **one tag from the five** per pain point |

> **SYNTHETIC.** Evidence is from the role-played interviews: **(S)** said, **(A)** assumed.

## The five tags (lowest that works wins)

| Tag | Use it when |
|-----|-------------|
| **Rule** | The decision is a fixed condition on structured data, or a one-off decision by a content owner |
| **RPA** | A person copies data between screens that have no API, step by step |
| **Workflow** | The steps can be drawn in advance. A model may do **one bounded job** inside a step (classify, extract, draft), with a human approval where needed |
| **RAG** | The job is to **find and cite** the right passage in documents; a human still decides |
| **Agent** | The steps **can't** be drawn in advance: the model must choose tools and the next step in a loop |

## A · Break types (the six on the ops dashboard)

| # | Pain point | Share (S) | Tag | One line of why | Agent candidate? |
|---|------------|-----------|-----|-----------------|------------------|
| B1 | SSI mismatch | 28% | **Workflow** | Fixed steps: look up the trade and SSI, compare, cite the SOP, draft; the model only drafts, and the analyst approves | ❌ **Rejected.** Every step can be drawn in advance |
| B2 | Missing or wrong allocation | 20% | **Rule** | "Pure rules. The engine has the data; it just waits for us to press go" (S, ops lead) | ❌ **Rejected.** No language or judgement involved |
| B3 | Price or quantity mismatch | 17% | **Workflow** | The compare and tolerance check are rules; one model step explains the difference and drafts the message | ❌ **Rejected.** Same fixed path as B1 |
| B4 | Unmatched confirmation | 15% | **Workflow** | A timed chase with templated messages that escalates after N attempts; no model step needed today | ❌ **Rejected.** Deterministic timer and templates |
| B5 | Corporate-action impact | 9% | **RAG** | The analyst needs the right notice and clause found and cited; "you have to read the notice properly. That's judgement" (S), and the judgement stays with the seniors | ⚠️ **Not now.** It was first tagged "possibly agent". Revisit only if cited answers don't cut minutes (10-break test, 03-options) |
| B6 | Insufficient securities | 11% | **Rule** | A position check plus an alert to treasury; "a funding or borrow decision with treasury. No tool decides that" (S) | ❌ **Rejected.** The decision belongs to a human by policy |

## B · Process pain points (inside the as-is steps)

| # | Pain point | Evidence | Tag | One line of why | Agent candidate? |
|---|------------|----------|-----|-----------------|------------------|
| P1 | Finding the confirmation PDF in the shared mailbox | 6 of ~25 min; "the mailbox is the real system of record and it's a mess" (S) | **Workflow** | Match on trade reference, ISIN and counterparty; one extraction step for PDFs and emails | ❌ **Rejected.** The matching keys are known in advance |
| P2 | Opening four systems for one break | Trade capture, SSI database, mailbox, wiki (S) | **Workflow** | Read-only lookups exist (mock REST, systems inventory), so a fixed case pack replaces the hunting. No screen-scraping, so not RPA | ❌ **Rejected** |
| P3 | Two SSI SOP versions disagree | "They disagree on when to call versus email" (S) | **Rule** | A content-owner decision (U7): name the current version and keep the superseded one out of retrieval. No model can resolve it | ❌ **Rejected** |
| P4 | Juniors escalating "which SOP applies?" | ~35% escalated, about half on SOP questions (A, ops lead) | **RAG** | Find the governing SOP section and cite it; the junior still decides | ❌ **Rejected.** Retrieval, not action |
| P5 | Four-eyes approval is a reply-all "OK" with no evidence | "A terrible audit trail" (S, compliance) | **Workflow** | A recorded approve, edit or reject step: approver, exact text, sources, timestamps (C4) | ❌ **Rejected.** A control must be deterministic |
| P6 | Drafting the counterparty email, plus the wait for the checker | 6 min (S) | **Workflow** | One bounded drafting step inside the fixed path; the analyst approves | ❌ **Rejected** |
| P7 | Counterparty emails with forwarded chains, "three forwards down" | Ops lead (S); 52% of in-scope pack breaks have an email | **Workflow** | Extract the instruction with one model step. Low confidence or suspected injection goes to the manual path | ⚠️ **The strongest agent argument, rejected for now.** Revisit if coverage stalls below 60% on email breaks (03-options §17, "choose C") |
| P8 | Bad SSI records, ~2 a week, ~1-day fix by reference data | Ops lead (S) | **Rule** | Flag records past a staleness rule (`stale_unverified` in the pack). Reference data keeps the fix (scope out) | ❌ **Rejected** |
| P9 | Chasing counterparty replies (~2.5 h elapsed) | Ops lead's walk-through (S) | **Workflow** | Timed reminders with templates, the same pattern as B4; out of the pilot's scope | ❌ **Rejected** |
| P10 | Settlement Core accepts only batch files | No API (S, systems inventory) | **RPA** | If writes ever come into scope, generating and dropping the batch file is a scripted handoff. **Out of scope:** no writes in the pilot | ❌ **Rejected.** And writes are scope out |

## Result of the screen

| Tag | Pain points | Count |
|-----|-------------|-------|
| Rule | B2, B6, P3, P8 | 4 |
| RPA | P10 | 1 |
| Workflow | B1, B3, B4, P1, P2, P5, P6, P7, P9 | 9 |
| RAG | B5, P4 | 2 |
| **Agent** | **None on today's evidence** | **0** |

**Acceptance check:**
- ✅ All 16 pain points have one tag and one line of why.
- ✅ **14 are explicitly rejected as agent candidates**, more than the 2 required: B1–B4, B6 and P1–P6, P8–P10.
- ✅ Two are held as "not now" with a test that would change the tag (B5, P7).

This matches the rung placements in `03-options` (no break type needs rung 4) and the Day 5
recommendation (Option B, a deterministic workflow).
