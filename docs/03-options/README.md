# 03 · Options: placing the six break types on the solution spectrum (Day 4, Try it 1)

> **SYNTHETIC.** Built from [`../01-discovery/README.md`](../01-discovery/README.md) and
> [`../02-value/README.md`](../02-value/README.md). Northbridge Securities is fictional.

**Task (slide 21):** for each of the six break types, choose the lowest rung on the spectrum
that could handle it, and give a one-line reason.

**Done when:** every break type has a rung and a reason, and at least one is placed lower than
the team first thought. **Output:** this table, which feeds the Day 5 options matrix (1.8).

## The spectrum (slide 10)

| Rung | What it is | Buys | Costs |
|------|------------|------|-------|
| 1 · SaaS copilot | Bought and configured | Days to start; someone else patches it | Little control over actions, workflow and data handling; no custom approval flow |
| 2 · Managed AWS | Bedrock Knowledge Bases, Bedrock Agents | Managed retrieval with citations; little code | A vector store with its own running cost; less control per step |
| 3 · Workflow | Step Functions, Bedrock Flows | A fixed, auditable path; the model does one job per step; testable step by step | You must be able to draw the steps in advance |
| 4 · Agent framework | Agent on AgentCore (LangGraph, Strands …) | The model chooses steps and tools in a loop; most flexible | Highest cost, testing and security burden |
| 5 · Custom build | Your code, your design | Full control | You own maintenance and on-call; usually combined with lower rungs |

**Rule:** move right only when the rung on the left can't meet the success criteria.

We add one honest position to the left of the spectrum: **0 · No GenAI**, meaning an
existing rule, alert or system already does the job. "When not to use an agent" (slide 18)
applies even more strongly to "when not to use a model".

**Every placement must respect the three facts the copilot has to fit (slide 8):**
1. **Workload:** about 1,200 breaks a day, about 22 min each, about 35% escalated (S).
2. **Reach:** read-only trade and SSI lookups, confirmations in S3, the SOP wiki, and a core system that takes batch files only (S).
3. **Guardrail:** unapproved writes = 0 (C4).

---

## The table

| Break type | Share (S) | Input: structured or free text? | Path: fixed steps or a search? | First thought (Day 2 tag) | **Lowest rung that could work** | One-line reason |
|------------|-----------|---------------------------------|--------------------------------|---------------------------|---------------------------------|-----------------|
| SSI mismatch | 28% | **Mixed.** SSI fields are structured; the counterparty email is free text | **Fixed:** look up the trade and SSI, compare, cite the SOP, draft, approve | Workflow + model draft, human approval | **3 · Workflow** | The steps can be drawn in advance and the comparison is a rule; the model is needed only to draft the message, inside an audited approval step. |
| Missing or wrong allocation | 20% | **Structured:** block quantity vs sub-account allocations | **Fixed:** apply allocation rules | Rule | **0 · No GenAI** | "Pure rules. The engine has the data; it just waits for us to press go" (S, ops lead). Fix the trigger in the allocation engine; a model adds nothing. |
| Price or quantity mismatch | 17% | **Structured:** confirmation values vs booked trade | **Fixed:** compare, check tolerance, explain, contact | Rule + model explanation | **3 · Workflow** | The comparison and tolerance check are rules; one model step writes the explanation and the counterparty draft, so it fits the same fixed path as SSI. |
| Unmatched confirmation | 15% | **Structured** status (not affirmed); replies are free text | **Fixed:** chase on a timer, escalate after N attempts | RPA / workflow chase | **3 · Workflow, no model step required** | A timed chase with templated messages is fully deterministic. A model is optional, only to read free-text replies, and can be added later if replies prove messy. |
| Corporate-action impact | 9% | **Free text:** notices, PDFs, entitlement terms | **A search:** find the right notice and clause, read it against the position | RAG-heavy, possibly an agent | **2 · Managed AWS: knowledge base with citations** ⬇ | The analyst needs the right clause found and cited, not actions taken. Retrieval with citations is assistive, and the seniors keep the entitlement judgement. |
| Insufficient securities | 11% | **Structured:** positions vs settlement obligations | **Fixed:** detect the shortfall, alert, a human decides (borrow or fund) | Deterministic alert, human decision | **0 · No GenAI** | A position check plus an alert to treasury. The decision is a funding or borrow call that "no tool decides" (S, ops lead). |

⬇ = placed **lower than the team first thought.**

### Placed lower than we first thought

**Corporate-action impact** moves from "possibly an agent" (rung 4) to **rung 2, a managed
knowledge base with citations**. The Day 2 tag reacted to "you have to read the notice
properly". Reading and finding the clause is a retrieval job. The judgement stays with the
two senior analysts, and nothing needs to act: no tool calls, no writes, no loop. If a
cited-answer knowledge base doesn't move escalation or minutes for corporate actions, only
then do we move right.

Also lower than the sponsor's starting point: his "full automation" implied an agent across
the desk. **No break type needs rung 4.**

### The placement we are least sure of

**Corporate-action impact at rung 2.** Working out an entitlement can need several hops: the
notice, the record date versus the trade and settlement dates, the position, and sometimes
a second notice that amends the first. If analysts still have to do most of that by hand,
answer-only retrieval may not move C1 or C3, and the honest placement becomes **rung 3**
(a fixed sequence of lookups plus a cited answer) or **rung 4**.

**How we'll find out:** run 10 real-looking corporate-action breaks from the synthetic data
pack through a knowledge base in the sandbox. Score whether the cited clause was correct and
how many minutes the senior analyst still spent. Out of the pilot scope; revisit after the
pilot.

**Runner-up:** unmatched confirmation at "no model step". If counterparty replies are messy
free text, reading them is a language job, and the chase needs one model step.

---

## What the placements tell us

| Rung | Break types | Share of volume |
|------|-------------|-----------------|
| 0 · No GenAI | Allocation, insufficient securities | **31%** |
| 2 · Managed AWS (knowledge base) | Corporate-action impact | **9%** |
| 3 · Workflow | SSI mismatch, price/quantity mismatch, unmatched confirmation | **60%** |
| 4 · Agent framework | None | **0%** |
| 1 · SaaS / 5 · Custom | Not as a whole answer (see below) | n/a |

- **The pilot slice sits on rung 3.** SSI and price/quantity (45% of volume) are both fixed-path workflow types. That matches the Option B lean from the Day 3 process maps, now backed by the spectrum rule: *if you can draw the steps in advance, a workflow beats an agent.*
- **Why not rung 1 (SaaS)?** No bought product gives us the controls we must have:
  - a custom draft-and-approve step with a full audit trail (compliance);
  - data kept in the approved region (S);
  - a link to a core system that takes batch files only.
- **Where rung 5 (custom) still appears:** per the build-versus-buy rule, we *buy the commodity parts* (model access, managed retrieval, the workflow engine) and *build only the integration and controls*. That means:
  - the approval record;
  - read-only lookups into trade capture and the SSI database;
  - confirmation matching from the mailbox;
  - later, the Settlement Core batch-file round trip.
- **The sponsor's "full automation" test:** a third of the desk's breaks need no model at all, and none needs an agent. That is the clearest way to explain *when not to use an agent*.

### How this maps to the three project options (slide 20)

| Project option | Rung | Fits which break types here | What to test on Day 5 |
|----------------|------|-----------------------------|------------------------|
| A. Knowledge-base copilot | 2 · Managed AWS | Corporate actions; also SOP look-ups for every type | Does answer-only move the criteria? The process map says it only cuts the ~4 min SOP step. |
| B. Deterministic workflow | 3 · Workflow | SSI, price/quantity, unmatched confirmation (60%) | Does it handle messy breaks well enough? Watch the coverage share in ROI v1. |
| C. Agent with approval | 4 · Agent on AgentCore | None on today's evidence | Is the cost and control worth it? Only if B's coverage stalls on messy cases. |

### Feeds next

- **Day 4 Try it 2, the token model (1.7):** cost the rung-3 steps for SSI and price/quantity. One classify call and one draft call per covered break, plus the retrieval for the SOP citation.
- **Day 5 options matrix (1.8):** score A, B and C on fit, cost, feasibility, adoption and security, starting from these placements.
- **Value README:** if corporate actions move up a rung after the 10-break test, update ROI v1's scope note.
