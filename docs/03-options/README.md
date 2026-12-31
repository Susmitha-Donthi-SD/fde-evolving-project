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

---

# Cost model: tokens and AWS services for Options A, B and C (Day 4, Try it 2 and 3 · Increment 1.7)

> **SYNTHETIC.** This replaces the Day 3 placeholder run cost (₹5 per break) and the deck's
> teaching numbers with a cost model built from **our** placements above and **our**
> synthetic data pack. Sections 2–6 cost the **tokens**. Section 7 costs the **AWS services**
> each option runs on: vector store, Flows, Guardrails, Lambda, networking, logging,
> encryption and so on. Section 8 adds the two together for an **all-in** run cost. Every
> input is marked **(M)** measured on the pack, **(S)** said by the client, **(A)** assumed,
> **(D)** taken from the Day 4 deck, or **(P)** read from the AWS Price List API. Token
> prices are Bedrock on-demand list prices. Check every price in the AWS Pricing Calculator
> for the approved region before you rely on it.

**Each option maps to one Bedrock service:**

| Option | Rung | Bedrock service | What the model does per break |
|--------|------|-----------------|-------------------------------|
| A. Knowledge-base copilot | 2 | **Bedrock Knowledge Bases** (`RetrieveAndGenerate`) | Answers the analyst's SOP questions with citations. Takes no action and drafts nothing |
| B. Deterministic workflow | 3 | **Bedrock Flows** (prompt nodes, KB node, Lambda nodes, condition nodes) | One fixed job per node: classify, propose and cite, draft. Lookups and comparisons are Lambda code, not model calls |
| C. Agent with approval | 4 | **Bedrock Agents** (action groups, associated KB, user confirmation before any send) | The model plans each break in a ReAct loop, chooses tools, reads results, then proposes and drafts |

## 1 · What is in and out of this model

| Tokens (sections 2–6) | AWS services (section 7) |
|-----------------------|--------------------------|
| Input tokens (uncached) | Vector store floor, e.g. OpenSearch Serverless OCUs or S3 Vectors (the deck's $500/mo placeholder) |
| Cache **write** and cache **read** tokens | Bedrock Flows node transitions (charged per 1,000 transitions) |
| Output tokens | Bedrock Guardrails text units (prompt-injection and PII filters, Sprint 3) |
| **Reasoning** (extended-thinking) tokens, **billed as output** | Lambda, Step Functions, S3, CloudWatch logs, KMS |
| Embedding tokens (KB ingestion and query) | AgentCore or Agents runtime charges, if any |
| Golden-set eval re-runs at **batch** prices | Networking (VPC endpoints), WAF, API Gateway, EventBridge and SQS, DynamoDB, Secrets Manager, CloudTrail, UI hosting |

**Still out of both:** people (build, support, model upgrades; see ROI v1's build line), the
existing link to on-premises trade capture and the SSI database (Direct Connect or VPN), the
shared mailbox, and account-level security tooling the bank already pays for (Config,
Security Hub, GuardDuty).

## 2 · Assumptions sheet

### 2.1 Prices (US$ per 1M tokens, Bedrock on-demand list)

| Model | Used for | Input | Output (incl. reasoning) | Cache write (5-min) | Cache read | Batch |
|-------|----------|-------|---------------------------|---------------------|------------|-------|
| Claude Sonnet 4.5 | A answers; B propose, draft, CA answer; C orchestration | 3.00 | 15.00 | 3.75 (1.25× input) | 0.30 (0.1× input) | 50% off |
| Claude Haiku 4.5 | B classify | 1.00 | 5.00 | 1.25 | 0.10 | 50% off |
| Titan Text Embeddings V2 | KB ingestion and query embedding | 0.02 | n/a | n/a | n/a | n/a |

Sources and caveats:
- **Sonnet 4.5** is the model already configured in `backend/src/sdc/config.py`. **Haiku 4.5** is the deck's "small model for six labels" rule (slide 27).
- **Rates.** These are list prices for the standard on-demand tier. Confirm them on the Bedrock pricing page and in the calculator **(A)**.
- **Region (open item O1).** Data must stay in the approved region (S, compliance). The repo currently uses a `us.` cross-region profile, and a global profile would route outside the region. An in-region or geography-scoped endpoint can cost more than global routing, so a **+10%** line is in the sensitivity table.
- **FX:** ₹83 = $1, the data pack's fixed synthetic rate (`scripts/generate_synthetic_data.py`).

### 2.2 Volume

| Input | Value | Source |
|-------|-------|--------|
| Breaks per day | 1,200 (peak 1,800) | S, ops dashboard; sponsor |
| Working days per month | 22, so **26,400 breaks a month** | D, Day 4 demo |
| Break-type mix | SSI 28% · allocation 20% · price/qty 17% · unmatched 15% · insufficient 11% · corporate action 9% | S, ops dashboard; M, `breaks.jsonl` matches exactly |
| Email-sourced breaks | 40% in the pack (120 of 300), 35% of those with forwarded chains | M, `breaks.jsonl` |
| Coverage (in-scope breaks given a confident proposal, so drafted) | 60% | A, Day 2 example; same as ROI v1 |
| Analyst SOP questions (Option A) | 3 per break on 80% of breaks = **2.4 per break** | D, Day 4 demo |
| Shift spread | ~16 h over two shifts, so ~1.25 breaks a minute | S, two shifts; A, even spread |

### 2.3 Token sizes, measured on the synthetic pack (≈ 4 characters per token)

| Item | Measured (chars) | Tokens used in the model | Source |
|------|------------------|--------------------------|--------|
| Break ticket fields (no email) | mean 456, p90 495 | **~150** | M, `breaks.jsonl` |
| Counterparty email | mean 223, p90 367, max 483 | **~350 when present** (real chains run "three forwards down"), so ~140 averaged over all breaks | M, pack; A, uplift for real forwards (S, ops lead) |
| Trade record | mean 508 | ~130 | M, `captured_trades.csv` |
| SSI record (account numbers redacted) | mean 521 | ~130 | M, `ssi.csv` |
| Confirmation record | mean 406 | ~100 | M, `confirmations.csv` |
| One synthetic SOP | 307–520 (~120 tokens each, 7 SOPs ≈ 765 total) | Too small to size production retrieval | M, `data/sops/` |
| **Retrieved SOP text in production** | 40+ wiki pages | **1,500** = 5 chunks × 300 tokens (Bedrock KB default fixed-size chunking) | S, 40+ pages; A, KB defaults. Sensitivity: ×2 |
| KB ingestion | ~40 pages × ~600 tokens ≈ 24K tokens, re-synced monthly | < $0.01 a month | A |

**Why retrieved text is assumed, not measured:** the pack's SOPs are a few hundred
characters each, so top-5 retrieval on them returns ~600 tokens. Production SOPs are pages
long, so we use the KB's 300-token chunk default and five results. **AI Builder action:**
log `usage` from three real `RetrieveAndGenerate` calls to replace this number (Day 4 assignment, item 03).

### 2.4 Caching and reasoning policy

| Lever | Where it applies | Assumption |
|-------|------------------|------------|
| **Prompt cache** (5-min TTL) | Static prefix first, dynamic text last (slide 28). B's propose and draft prompt nodes; C's orchestration prefix (base template, instructions, action-group schemas, KB description) | **98% hit rate (A).** About 1.25 breaks a minute keeps the 5-min cache warm, and the 2% of writes covers shift starts, deploys and quiet spells. Prefixes are ≥ 1,024 tokens, Sonnet's minimum |
| No cache | A (`RetrieveAndGenerate` builds its own prompt around the retrieved text); B classify (the ~900-token prefix is below the minimum cacheable length) | (A) Check whether the KB and Flows prompt configurations expose cache points |
| **Reasoning (extended thinking)** | B propose step only, for low-confidence or email-chain breaks; C on the plan and propose turns | B: 30% of propose calls × 1,200 thinking tokens. C: 2 of 6 turns × 800. Billed as output **(A)** |
| No reasoning | A answers, B classify, B draft, C tool-call turns | Bounded tasks; thinking adds cost without changing the answer **(A)** |
| **Batch inference** (50% off) | Only work nobody is waiting on (slide 29): golden-set re-runs, nightly re-scoring | 300 golden breaks × 4 runs a month. No live step is batched |

---

## 3 · Option A: Bedrock Knowledge Base copilot

**Shape:** the analyst asks → `RetrieveAndGenerate` embeds the query, retrieves the top 5
chunks and calls Sonnet 4.5 with the KB prompt template → the answer comes back with citations.
The analyst still does everything else by hand.

| Step (per question) | Model | Input tokens | Output | Reasoning | Cache |
|---------------------|-------|--------------|--------|-----------|-------|
| Query embedding | Titan V2 | ~80 | n/a | n/a | n/a |
| Answer with citations | Sonnet 4.5 | **~2,510** = KB template 400 + break context the analyst pastes 250 + question 60 + retrieved 1,500 + session history 300 (avg over Q2 and Q3) | 300 | 0 | None |

| Monthly line | Quantity | Cost |
|--------------|----------|------|
| Questions | 26,400 × 2.4 = **63,360** | n/a |
| Input tokens, Sonnet | 159.0M | $477 |
| Output tokens, Sonnet | 19.0M | $285 |
| Embeddings | ~5M | $0.10 |
| **Token total** | | **≈ $762 / month** |
| Golden-set re-runs (batch) | 1,200 breaks | ≈ $17 |

**Per break: $0.029 (₹2.40). Per year: ≈ $9,150.** Our figure is lower than the deck's $950
token line because we retrieve 1,500 tokens, not 3,000. The retrieved-×2 row in section 9 puts it back.

---

## 4 · Option B: Bedrock Flows deterministic workflow

**Flow:** Input → **[Prompt node] classify** (Haiku) → [Lambda] read-only lookups of trade, SSI
and confirmation, plus the rule compare (0 tokens) → [Condition] route by type and confidence →

| Route | Share | Next nodes |
|-------|-------|------------|
| SSI, price/qty | 45% | **[KB node] retrieve** → **[Prompt] propose + cite** (Sonnet) → [Condition] confident? → **[Prompt] draft** (Sonnet) → Output to the approval UI |
| Corporate action | 9% | **[KB node] retrieve and generate** (Sonnet) |
| Allocation, insufficient securities | 31% | Rule or alert, **no model** (rung 0) |
| Unmatched confirmation | 15% | Templated chase, **no model** |

| Node | Model | Share of breaks | Uncached input | Cached input (prefix) | Output | Reasoning (avg) |
|------|-------|-----------------|----------------|-----------------------|--------|-----------------|
| B1 Classify | Haiku 4.5 | 100% | 1,200 (labels, 6 few-shot examples 900 + ticket 150 + email avg 140) | 0 | 60 (label, confidence, extracted fields as JSON) | 0 |
| B2 Propose + cite | Sonnet 4.5 | 45% | 2,300 (ticket 150, email 200, records 360, compare result 80, SOP chunks 1,500) | 2,000 (rules, output schema, 4 resolved examples from `breaks.jsonl`) | 350 | 360 (30% × 1,200) |
| B3 Draft message | Sonnet 4.5 | 27% (45% × 60% coverage) | 950 (proposal, key facts, cited SOP section) | 1,500 (tone guide, redaction rules, 3 exemplar emails) | 300 | 0 |
| B4 CA answer (KB node) | Sonnet 4.5 | 9% | 2,600 | 0 | 400 | 0 |
| KB query embedding | Titan V2 | 54% | 80 | n/a | n/a | n/a |

| Monthly line | Input | Cache read | Cache write | Output + reasoning | Cost |
|--------------|-------|------------|-------------|--------------------|------|
| B1 Classify (Haiku) | 31.7M | n/a | n/a | 1.6M | $40 |
| B2 Propose + cite (Sonnet) | 27.3M | 23.3M | 0.48M | 4.2M + **4.3M reasoning** | $217 |
| B3 Draft (Sonnet) | 6.8M | 10.5M | 0.21M | 2.1M | $56 |
| B4 Corporate-action answer (Sonnet) | 6.2M | n/a | n/a | 1.0M | $33 |
| Embeddings | 1.1M | n/a | n/a | n/a | $0.02 |
| **Token total** | | | | | **≈ $346 / month** |
| Golden-set re-runs (batch) | | | | | ≈ $8 |

**Per break (desk-wide): $0.013 (₹1.09). Per in-scope SSI or price/qty break: $0.025 (₹2.04).
Per year: ≈ $4,150.** B costs less than the deck's $666 for two reasons. 31% of breaks never
reach a model, and 15% are a templated chase. Caching also cuts the cost of the Sonnet prefixes by 90%.

---

## 5 · Option C: Bedrock Agent with approval

**Shape:** a Bedrock Agent on Sonnet 4.5 with these parts:
- **Action groups:** `get_trade`, `get_ssi`, `get_confirmation`, `draft_message`.
- **An associated KB** for the SOPs.
- **User confirmation** turned on for `draft_message`, so the analyst approves before anything is sent.

Pre- and post-processing prompts are **off**. Each orchestration turn re-sends the
orchestration prompt plus the growing scratchpad of thoughts and tool results.

| Break class | Share | Model invocations per break | Uncached input | Cached input | Output | Reasoning |
|-------------|-------|-----------------------------|----------------|--------------|--------|-----------|
| Complex: SSI, price/qty, CA | 54% | **6 orchestration turns** + 1 KB response-generation call | **15,300**: break 300 × 6 = 1,800; scratchpad +600 per turn = 9,000; KB passages carried for 3 turns = 4,500. Plus 2,000 for KB generation | **18,000** = 3,000 prefix × 6 turns | 1,680 (thought + tool call ~230 a turn, plus a 300-token draft) + 250 for KB generation | **1,600** (plan and propose turns, 800 each) |
| Simple: allocation, insufficient, unmatched | 46% | 2 turns (look up, then hand off to the rule or alert) | 1,200 | 6,000 | 460 | 0 |

| Monthly line | Input | Cache read | Cache write | Output + reasoning | Cost |
|--------------|-------|------------|-------------|--------------------|------|
| Orchestration, complex breaks | 218.1M | 251.5M | 5.1M | 24.0M + **22.8M reasoning** | $1,450 |
| KB response generation | 28.5M | n/a | n/a | 3.6M | $139 |
| Orchestration, simple breaks | 14.6M | 71.4M | 1.5M | 5.6M | $154 |
| Embeddings | 1.1M | n/a | n/a | n/a | $0.02 |
| **Token total** | | | | | **≈ $1,744 / month** |
| Golden-set re-runs (batch) | | | | | ≈ $40 |

**Per break (desk-wide): $0.066 (₹5.48). Per in-scope break: $0.112 (₹9.25). Per year: ≈ $20,900.**

**Why C costs 4–5× B for the same SSI break:**
- The agent re-reads its own prompt, the tool schemas and its scratchpad on every turn (about 33K input tokens across 6 turns, against about 8K across B's three calls).
- It pays reasoning tokens to choose steps we could draw in advance (slide 18).
- Caching is what keeps C under $2,000 a month. Without it C reaches about $2,600.

---

## 6 · Side by side

| Per month (tokens only) | A · Knowledge Base | B · Flows | C · Agent |
|-------------------------|-------------------|-----------|-----------|
| Input (uncached) | $477 | $152 | $784 |
| Cache read and write | n/a | $13 | $122 |
| Output | $285 | $117 | $497 |
| Reasoning (billed as output) | n/a | $64 | $342 |
| Embeddings | $0.10 | $0.02 | $0.02 |
| **Live total** | **$762** | **$346** | **$1,744** |
| Golden-set evals (batch) | $17 | $8 | $40 |
| **Per year (live)** | **≈ $9,150** | **≈ $4,150** | **≈ $20,900** |
| Per break, desk-wide | $0.029 · ₹2.40 | $0.013 · ₹1.09 | $0.066 · ₹5.48 |
| **Per in-scope (SSI or price/qty) break** | $0.029 · ₹2.40 | **$0.025 · ₹2.04** | $0.112 · ₹9.25 |
| Model calls per in-scope break | 2.4 | 3 (classify, propose, draft) | 7 |
| Drafts messages? | No | Yes, with approval | Yes, with approval |
| Cuts which as-is minutes? | Step 3 only (~4 min SOP reading) | Steps 1–4 (~20 min) | Steps 1–4, plus messier cases |

**Rule check:** B costs less **and** does more than A, and C costs about 5× B with no break
type that needs it (see the placements above). Tokens don't decide between A and B, because both
are a rounding error next to ₹12 a minute of analyst time. Tokens **do** count against C.

### Feeding ROI v1 (02-value)

| ROI input | Was | Now (Option B) | Note |
|-----------|-----|----------------|------|
| Run cost per in-scope break | ₹5 (A, Day 3 placeholder) | **₹2.04 tokens + ₹3.52 AWS services = ₹5.56 all-in** (section 8) | A year at slice scale: tokens 540 × 250 × ₹2.04 ≈ ₹0.28M, plus services $504 × 12 × ₹83 ≈ ₹0.50M, so **≈ ₹0.78M all-in**, against ₹0.68M assumed. With S3 Vectors: **≈ ₹0.43M** |
| 6-week pilot (72 in-scope breaks a day × 30 days) | ₹0.01M | **≈ $698 (₹58K) all-in**: $53 tokens + $645 services | The fixed floor dominates. With S3 Vectors ≈ $214 (₹18K). A: $682 · C: $887 |
| C7 target (cost per in-scope break) | Open | **Proposed: tokens ≤ ₹5 per in-scope break** (2.5× headroom over B's base) | Trust and Eval to add to the criteria sheet |

Even at Option C's ₹9.25 per break, the token cost is under 1% of the ₹264 of analyst labour
in a 22-minute break. Payback is driven by coverage and review minutes, not tokens. Adding the
AWS services (section 8) changes the numbers but not this conclusion: C's all-in ₹12.82 per
in-scope break is still under 5% of the labour cost.

---

## 7 · AWS service costs: what each option runs on (monthly, non-token)

> **Prices (P):** read from the AWS Price List API (`aws pricing get-products`) for
> **us-east-1** on 31 Dec 2026, on-demand, with no free tier except where AWS applies it
> permanently (the DynamoDB 25 GB of storage). Mumbai (ap-south-1) is checked in the
> sensitivity rows below. **Quantities** come from the same volume sheet as the tokens
> (section 2.2): 26,400 breaks a month and 60 analysts. Lambda runs on ARM with 512 MB.

### 7.1 Architecture per option (what gets billed)

| Layer | A · Knowledge Base | B · Flows | C · Agent |
|-------|--------------------|-----------|-----------|
| Model access | `RetrieveAndGenerate` | Bedrock Flows (`InvokeFlow`) | Bedrock Agents (`InvokeAgent`); **no charge for the Agents service itself**, only for the model and KB it calls |
| Retrieval | Bedrock KB over the SOP wiki, with a vector store | Same KB, used by the KB node | Same KB, associated with the agent |
| Orchestration | None: the analyst asks | Flows nodes, plus **Step Functions** to wait for approval (task token) and to time the chase | Agent loop, plus the same Step Functions approval wait and chase |
| Compute | Lambda behind API Gateway | Lambda for the API, for the flow's lookup, rule and chase nodes, and to invoke the flow | Lambda for the API, for the action groups, and to invoke the agent (it waits for the whole loop) |
| Events | None | EventBridge (break file) → SQS + DLQ | Same as B |
| State and audit | DynamoDB: Q&A log | DynamoDB: case pack and **approval record** (C4) | Same as B |
| Safety | Guardrails on question and answer | Guardrails on inbound ticket and email, and on every model output | Same as B, plus the agent's final response |
| Platform (all three) | S3 (SOPs, confirmations, model-invocation logs, batch files) · CloudWatch · CloudTrail data events · KMS (3 CMKs) · Secrets Manager · **VPC interface endpoints in 2 AZs** so traffic stays private and in region · WAF · S3 + CloudFront UI · Cognito federated to the bank's IdP | | |

### 7.2 Line by line

| Service | Unit price (P) | Quantity basis (A unless stated) | A | B | C |
|---------|----------------|----------------------------------|---|---|---|
| **Vector store**: OpenSearch Serverless, 1 indexing + 1 search OCU with standby replicas (the production minimum) | $0.24 per OCU-hour | 2 OCU × 730 h. Same floor for every option, because all three use the KB | **$350.40** | **$350.40** | **$350.40** |
| Bedrock Knowledge Bases (service fee) | $0 | Pay only for embeddings (section 2) and the vector store | $0 | $0 | $0 |
| **Bedrock Flows** node transitions | $0.035 per 1K transitions | SSI and price/qty: Input → Classify → Lookup → Condition → KB → Propose → Condition → Draft (60%) → Output = 8.6 nodes. Other routes: 6 nodes. Average 7.17 a break × 26,400 = 189K | n/a | $6.63 | n/a |
| Bedrock Agents (service fee) | $0 | Pay only for model calls (section 5) | n/a | n/a | $0 |
| **Bedrock Guardrails**: content filter including prompt attack, plus PII filter | $0.15 + $0.10 per 1K text units (1 unit = 1,000 chars) | A: 2 units in + 2 out per question = 253K units. B: inbound 1.4 units a break (40% have email) plus outputs 1.62 = 80K. C: as B plus 1 unit on each simple break's final response = 92K | $63.36 | $19.93 | $22.97 |
| Lambda (ARM, 512 MB) | $0.0000133334 per GB-s; $0.20 per 1M requests | A: 6 s per question waiting on the KB → 197K GB-s. B: about 8.6 s per break waiting on the flow, plus nodes → 138K GB-s. C: about 30 s per break waiting on a 6-turn loop, plus action groups → 423K GB-s | $2.65 | $1.88 | $5.69 |
| Step Functions Standard (approval wait and chase timer) | $0.025 per 1K state transitions | 10 transitions per drafted message (27% of breaks), plus 15 per unmatched-confirmation chase (15%) = 131K | n/a | $3.27 | $3.27 |
| API Gateway (REST) | $3.50 per 1M requests | 5–6 UI calls per break | $0.46 | $0.55 | $0.55 |
| EventBridge + SQS | $1 per 1M events; $0.40 per 1M requests | 26,400 events, 3 SQS calls each | n/a | $0.06 | $0.06 |
| DynamoDB on demand, with PITR | $0.625 per 1M WRU; $0.125 per 1M RRU; PITR $0.20 per GB-month; storage within the 25 GB free tier | A: Q&A log. B, C: ~12 writes and 20 reads per break for the case pack and approval record | $0.30 | $0.76 | $0.76 |
| S3 Standard | $0.023 per GB-month, plus requests | 20 GB of SOPs, confirmations and batch files, plus 12 months of model-invocation logs (A 1.5, B 1.0, C 4.7 GB a month; C logs every turn) | $1.57 | $1.44 | $2.75 |
| CloudWatch | $0.50 per GB ingested; $0.03 per GB-month stored; $0.30 per metric; $0.10 per alarm; $3 per dashboard | App and trace logs of 2 / 3 / 8 GB a month (agent traces are verbose), kept 12 months; 10 / 25 / 25 token and latency metrics (section 10); 10 alarms; 1 dashboard | $8.72 | $14.08 | $18.38 |
| CloudTrail data events | $0.10 per 100K events | ~1M a month on the approval bucket and Lambda (compliance evidence for C4) | $1.00 | $1.00 | $1.00 |
| KMS | $1 per key-month; $0.03 per 10K requests | 3 customer-managed keys (data, logs, approvals); 500K requests | $4.50 | $4.50 | $4.50 |
| Secrets Manager | $0.40 per secret-month | A: wiki connector. B, C: trade capture, SSI database and mailbox | $0.40 | $1.25 | $1.25 |
| **VPC interface endpoints** (PrivateLink) | $0.01 per endpoint-hour per AZ | 2 AZs × 730 h. A: 5 endpoints (bedrock-runtime, bedrock-agent-runtime, logs, kms, secretsmanager). B, C: 6 (drop bedrock-runtime, because the flow and the agent are called through bedrock-agent-runtime; add states and sqs). S3 and DynamoDB use free gateway endpoints, so **no NAT gateway** is needed | **$73.00** | **$87.60** | **$87.60** |
| AWS WAF on the API | $5 per web ACL; $1 per rule; $0.60 per 1M requests | 1 ACL, 5 managed rules | $10.13 | $10.13 | $10.13 |
| UI: S3 + CloudFront, Cognito federated to the bank's IdP | CloudFront requests and transfer; Cognito Essentials gives 50 free federated MAU, then $0.015 each | 60 analysts, single-page app | $1.00 | $1.00 | $1.00 |
| **AWS services total** | | | **$517** | **$504** | **$510** |
| of which **fixed** (paid at zero volume) | | Vector store, endpoints, WAF, keys, secrets, metrics and alarms | $445 (86%) | $465 (92%) | $465 (91%) |
| of which variable | | Scales with breaks | $73 | $40 | $46 |
| **Per year** | | | **≈ $6,210** | **≈ $6,050** | **≈ $6,120** |
| Per break, desk-wide | | Services ÷ 26,400 | $0.020 · ₹1.63 | $0.019 · ₹1.59 | $0.019 · ₹1.60 |

**What the service bill tells us:**
- **The three options cost about the same in AWS services**, $504–517 a month, because about
  90% of it is a fixed floor that all three share: the vector store ($350) and private
  networking ($73–88). Services don't separate the options; tokens do.
- **For B, services cost more than tokens** ($504 against $346). This is the "probably larger
  than B's token bill" warning from O6, now with a number on it.
- **The vector store is the decision that matters.** The SOP corpus is tiny (40+ pages, about
  80 chunks), so a 2-OCU OpenSearch Serverless collection is mostly idle capacity. **S3 Vectors**
  as the KB's vector store would cost **under $1 a month** at this size ($0.06 per GB-month,
  $2.50 per 1M queries; about 63K queries a month for A and 14K for B or C). Use it if its query latency (sub-second,
  but slower than OpenSearch) is acceptable in the analyst view and it is available in the
  approved region (O1).
- **Guardrails is the only service line that differs by option.** A pays most ($63) because
  every analyst question and answer is screened. B and C screen once per break.
- **The deck's $500 a month placeholder** was a fair guess for the whole fixed floor with
  OpenSearch ($445–465). With S3 Vectors the floor falls to about **$95–115 a month**, most of
  it the private endpoints.

### 7.3 Sensitivity: AWS services only (monthly)

| Change | A ($517) | B ($504) | C ($510) |
|--------|----------|----------|----------|
| **S3 Vectors instead of OpenSearch Serverless** | **−$350 → $167** | **−$350 → $154** | **−$350 → $160** |
| OpenSearch without standby replicas (1 OCU; dev or test only, no AZ redundancy) | −$175 → $342 | −$175 → $329 | −$175 → $335 |
| Mumbai (ap-south-1) prices (P): OCU $0.2472 (+3%), endpoint-hour $0.013 (+30%); Flows and Guardrails unchanged | +$32 → $550 | +$37 → $541 | +$37 → $547 |
| No PrivateLink, if compliance accepts public AWS endpoints over TLS + IAM | −$73 → $444 | −$88 → $417 | −$88 → $423 |
| A separate non-prod environment (1 OCU without standby, endpoints in one AZ) | +$212 | +$219 | +$219 |
| Reranker on every KB query (Amazon Rerank, $1 per 1K queries, (A) to confirm) | +$63 | +$14 | +$14 |
| Guardrail evaluates **every** agent orchestration prompt, not just input and final answer | n/a | n/a | **+$583 → $1,093** |
| C on AgentCore Runtime + Gateway (+ short-term Memory) instead of Bedrock Agents, per the `infra/` target list (A) | n/a | n/a | +$7 to +$87 |
| Twice the volume (peak month): only the variable part doubles | +$73 → $590 | +$40 → $544 | +$46 → $556 |

---

## 8 · All-in: tokens + AWS services

| Per month | A · Knowledge Base | B · Flows | C · Agent |
|-----------|-------------------|-----------|-----------|
| Tokens (section 6) | $762 | $346 | $1,744 |
| AWS services (section 7) | $517 | $504 | $510 |
| **All-in total** | **$1,279** | **$850** | **$2,254** |
| Services as a share of all-in | 40% | 59% | 23% |
| **Per year** | **≈ $15,350 (₹1.27M)** | **≈ $10,200 (₹0.85M)** | **≈ $27,050 (₹2.25M)** |
| Per break, desk-wide (÷ 26,400) | $0.048 · ₹4.02 | $0.032 · ₹2.67 | $0.085 · ₹7.09 |
| **Per in-scope break** (tokens per in-scope break + services spread over the 11,880 SSI and price/qty breaks only, the conservative view) | $0.073 · ₹6.02 | **$0.067 · ₹5.56** | $0.155 · ₹12.82 |
| All-in with **S3 Vectors** | $929 | **$500** | $1,904 |
| All-in, Mumbai prices with OpenSearch (+10% tokens, section 9; services, section 7.3) | $1,388 | $922 | $2,465 |
| Golden-set evals (batch tokens; service cost under $1) | $17 | $8 | $40 |

**6-week pilot (72 in-scope breaks a day × 30 working days = 2,160 breaks):** the fixed floor
runs for the full six weeks (about 1.4 months), whatever the volume.

| Pilot, 6 weeks | A | B | C |
|----------------|---|---|---|
| Tokens (section 6) | $62 | $53 | $241 |
| AWS services, with OpenSearch | $620 | $645 | $646 |
| **All-in, with OpenSearch** | **$682 (₹57K)** | **$698 (₹58K)** | **$887 (₹74K)** |
| All-in, with S3 Vectors | $198 (₹16K) | $214 (₹18K) | $403 (₹33K) |

**Rule check, all-in:** the ranking doesn't change. B is still the cheapest and does the
most. The gap narrows, though: once the shared floor is added, A costs 1.5× B (not 2.2×) and
C costs 2.7× B (not 5×). For B, **the vector-store choice moves the bill more than any token
lever**: $350 against B's largest token mover, reasoning (±$150).

---

## 9 · Sensitivity: one input changed at a time (monthly, tokens only)

| Change | A ($762) | B ($346) | C ($1,744) |
|--------|----------|----------|------------|
| Retrieved SOP text doubles (1,500 → 3,000) | +$285 → $1,047 | +$64 → $410 | +$257 → $2,000 |
| Prompt caching off | n/a (none in base) | +$91 → $437 | **+$867 → $2,611** |
| Reasoning on every propose or plan step | n/a | +$150 → $496 | (base already 2 of 6 turns) |
| Reasoning off entirely | n/a | −$64 → $282 | −$342 → $1,402 |
| Agent loop runs 10 turns, not 6 (the loop cap is hit) | n/a | n/a | **+$1,338 → $3,081** |
| Agent finishes in 4 turns | n/a | n/a | −$515 → $1,229 |
| Classify on Sonnet, not Haiku | n/a | +$79 → $425 | n/a |
| Classify only keyword-`unknown` and email breaks (~50%) | n/a | −$20 → $326 | n/a |
| Coverage 60% → 85% (more drafts) | n/a | +$23 → $369 | n/a |
| 3 questions on every break (not 2.4) | +$191 → $953 | n/a | n/a |
| Answers on Haiku 4.5 (if the golden set allows it) | −$508 → $254 | n/a | n/a |
| In-region or geo endpoint premium (+10%) | +$76 → $839 | +$35 → $381 | +$174 → $1,918 |
| Twice the volume (peak month) | +$762 → $1,525 | +$346 → $692 | +$1,744 → $3,488 |

**Sensitivity line (for the readout):** for B the biggest movers are reasoning (±$150) and caching
(+$91), and every plausible case stays under $700 a month. For C, **loop length and caching** move
the answer most: an agent that hits a 10-turn cap with a cold cache costs about $4,400 a month,
more than 10× B. For A, **retrieved text size** moves it most.

---

## 10 · Spend guardrails these numbers imply (slide 33)

| Guardrail | Value from this model |
|-----------|-----------------------|
| Budget alarm (sandbox) | $100 a month during build for tokens (a sandbox with OpenSearch adds about $175 for 1 OCU); production alarm at 1.5× the chosen option's **all-in** base (B: about $1,275 with OpenSearch, $750 with S3 Vectors) |
| Tag every resource | `project`, `option`, `env` cost-allocation tags, so Cost Explorer splits the service floor by option and environment |
| Cap the loop (C) | `maxIterations` ≤ 8; alert if p90 turns > 6 |
| Cap the output | `maxTokens`: classify 128, propose 600, draft 500, A answer 500; thinking budget 1,024–2,048 |
| Log tokens per call | Record `inputTokens`, `outputTokens`, `cacheReadInputTokens` and `cacheWriteInputTokens` per node or turn, tagged with `break_id`, step and option |
| Weekly review | Cost per in-scope break against the ₹5 target, and cache hit rate against 98% |

## 11 · Least certain inputs (replace these first)

| # | Input | Why it matters | How we measure it |
|---|-------|----------------|-------------------|
| O1 | Region and endpoint pricing for Sonnet and Haiku 4.5 in the approved region | Data must stay in region; the price may carry a premium; `us.` profile in config | Pricing Calculator for the approved region; compliance to confirm |
| O2 | Retrieved tokens per KB call (1,500 assumed) | Biggest single mover for A, and a large one for C | `usage` on three real `RetrieveAndGenerate` calls over the real SOP wiki |
| O3 | Agent turns per break (6 assumed) | Biggest mover for C | Run 10 golden-set breaks through a sandbox Bedrock Agent; read the trace |
| O4 | Cache hit rate (98%) and whether KB, Flows and Agent prompts support cache points | ±$91 (B), ±$867 (C) | `cacheReadInputTokens` in sandbox traces over one shift |
| O5 | Reasoning share and budget | ±$150 (B) | Golden set with thinking on and off: does accuracy move? |
| O6 | Vector store: OpenSearch Serverless (2 OCU, $350) or S3 Vectors (< $1) | Now priced (section 7): it is **larger than B's whole token bill** and the biggest single mover all-in | Latency test of S3 Vectors in the sandbox KB; confirm it is available in the approved region |
| O7 | PrivateLink endpoints and the WAF: required by compliance, or not? | $73–88 + $10 a month of fixed floor | Compliance (Farah Iqbal) to confirm the network pattern |
| O8 | Whether Guardrails runs on every agent turn (C) | +$583 a month for C | Read the guardrail trace on a sandbox Bedrock Agent |

**Reproduce:** every token figure comes from tokens per step × share of breaks × 26,400 breaks a
month × the section 2.1 prices. For cached steps, the prefix is split 98% cache read and 2%
cache write; reasoning is billed as output. Every service figure comes from the quantity basis
× the unit price in section 7.2. Fixed lines run 730 hours a month. The pilot charges the fixed
floor for 42 days (about 1.4 months) and scales the variable lines to 2,160 breaks.

---

# Options trade-off matrix and recommendation (Day 5 · Increment 1.8)

> **SYNTHETIC.** The weights are **drafts we built from the interview notes**
> ([`../01-discovery/README.md`](../01-discovery/README.md)), not numbers the stakeholders gave
> us. Each stakeholder confirms their row before the Day 6 readout. InfoSec has not been
> interviewed yet (U5), so W4 is a **guess**. Following the Day 5 rule, **the weights were set
> and locked before any cell was scored**, and no score was changed after the totals were seen.

## 12 · Weights: four stakeholder views and the agreed set

Each set shares 100 points across the five Day 5 criteria.

| Weight set | Fit | Cost | Feasibility | Adoption | Security | Why, in the stakeholder's own words (S) |
|------------|-----|------|-------------|----------|----------|------------------------------------------|
| **W1 · Sponsor** (Rohan Mehta) | **40** | **25** | 10 | 10 | 15 | Judges the pilot on "fewer fails" and "cheaper per break"; "if handling time halves and fails go down, I don't care who presses the button". "No new risk" keeps security at 15. Feasibility is the team's problem, not his |
| **W2 · Ops lead** (Anita Desai) | 25 | 5 | 15 | **40** | 15 | "My analysts stay in control", "emails I'd sign myself", "less chasing". She is wary of a headcount play and of a tool that "writes like a robot". Cost is not her budget |
| **W3 · Compliance** (Farah Iqbal) | 20 | 5 | 15 | 15 | **45** | "Zero messages sent without approval", "every outbound message has two names on it", "I can rebuild why we sent it". C4 is a stop rule, and personal data falls under the DPDP Act |
| **W4 · InfoSec** (Vikram Rao) · **guess** | 10 | 5 | **25** | 10 | **50** | Not interviewed (U5). Built from the ops lead's "information security will never agree to this", plus data residency and the confidentiality of SSI data. Feasibility is high because InfoSec controls must be buildable and testable |
| **Agreed base** (team proposal, for sponsor sign-off) | **30** | **15** | **20** | **15** | **20** | See below |

**Why the agreed set looks like this:**
- **Fit 30:** the success criteria (C1–C7) are what the sponsor funds. It is the largest weight, as Day 5 recommends.
- **Security 20:** above the deck's 15, because C4 (zero unapproved writes) is a stop rule and compliance and InfoSec can each block go-live.
- **Feasibility 20:** Sprint 1–4 is a fixed programme, and Settlement Core has no API.
- **Adoption 15:** the ops lead's team has to want to use it, but the approval step already protects their control.
- **Cost 15:** below the deck's 20. All-in run cost is under 5% of analyst labour per break (section 8), so build cost carries most of this weight.

## 13 · Scoring anchors (1 to 5, from the Day 5 deck)

| Criterion | 1 | 5 | How we applied it |
|-----------|---|---|-------------------|
| Fit | Barely moves the metrics | Meets or beats every target | Read against C1–C7 and the to-be map. An option that cannot meet C4 cannot score above 2 |
| Cost | Highest cost of the three | Lowest cost of the three | **3-year cost = build + 3 × all-in annual run (section 8)**, scored on a straight line from cheapest (5) to dearest (1) |
| Feasibility | Needs skills or tools we lack | We can build it comfortably | Allowed services, the systems inventory, the repo scaffold, the programme time |
| Adoption | Users would resist it | Users would pull it in | Interview quotes from the ops lead and the sponsor |
| Security | Large open risks | Risks small and controlled | Data touched, write paths, approval point, misuse via untrusted email text |

**Cost input:**

| | A | B | C | Source |
|-|---|---|---|--------|
| Build (one-time) | ₹6M | ₹12M | ₹16M | B: ROI v1's ₹12M (A). A and C are **guesses**, scaled from the number of components; Platform and DevOps to re-estimate (Day 5 assignment) |
| All-in run per year (OpenSearch) | ₹1.27M | ₹0.85M | ₹2.25M | Section 8 |
| **3-year cost** | **₹9.8M** | **₹14.6M** | **₹22.8M** | Build + 3 × run |
| Straight-line score | 5.0 | 3.5 | 1.0 | 5 − 4 × (cost − cheapest) ÷ (dearest − cheapest) |

B's 3.5 is rounded **up to 4**, because B has the lowest run cost per in-scope break
(₹5.56 against ₹6.02 and ₹12.82). Section 16 tests B at 3.

## 14 · The scored matrix (each cell with its evidence)

| Option | Fit | Cost | Feasibility | Adoption | Security |
|--------|-----|------|-------------|----------|----------|
| **A · Knowledge base** | **2.** Cuts only step 3, the ~4 min SOP read, of 22 min. That leaves ~18 min, which fails C1 (≤ 11) and trips the pilot's own stop rule ("not better than 18 min"). It may help C3, since about half of escalations are SOP questions (A). It leaves C4's "reply-all OK" trail unchanged | **5.** Cheapest over 3 years (₹9.8M): the smallest build and run of $1,279 a month. Build cost is a **guess** | **5.** A managed KB over SOPs that are already in S3. No integrations, no writes. The only snag is content: two conflicting SSI SOP versions (U7) | **3.** Answers the juniors' SOP questions ("juniors stop escalating SOP questions"). But it does not take the chasing away, the condition the ops lead set for her support, and the sponsor sees no halving | **5.** Read-only, with no tools, no drafts and no write path, so C4 is met by design. The residual risks are a poisoned or outdated SOP (with a cited answer, a human decides) and confidential data pasted into questions (Guardrails PII filter, section 7) |
| **B · Workflow (Flows)** | **4.** Covers steps 1–4 (~20 min) for the 45% in-scope slice, and every draft passes through an approval record (C4, C6). Not 5: at 60% coverage ROI v1 gives 14.2 min, which misses C1's ≤ 11 until coverage rises; messy email chains fall back to the manual path | **4** (3.5, rounded up). Middle 3-year cost (₹14.6M), lowest run cost ($850 a month; ₹5.56 per in-scope break). Build is ROI v1's ₹12M (A) | **4.** Read-only mock REST for trades and SSIs already exists. The repo scaffold is already a fixed sequence of steps with an approval interrupt before `act` (`backend/src/sdc/agent/graph.py`). Flows, Lambda and Step Functions are standard services. Open: matching confirmations from the messy mailbox, and whether Flows is available in the approved region (O1) | **4.** Takes the lookups and chasing away; the analyst approves every draft ("my name is on those emails"); the same fixed path on every break is easy to trust. Not 5: C5 (≥ 70% approved without edit) is unproven, and "writes like a robot" would sink it | **4.** A fixed path, narrow read-only lookups and no autonomous writes. The approval record gives compliance the trail she asked for ("easier to sign off than what we have today"). Risk: untrusted email text reaches the model (prompt injection), but it can only shape a draft a human approves. An injection check exists in `guardrails/injection.py` |
| **C · Agent (Bedrock Agents)** | **4.** Same steps as B, and could cover messier cases. But no break type needs rung 4 (section "The table"), and the coverage gain over B is **unproven** (guess; O3 spike) | **1.** Dearest on both run cost ($2,254 a month, 2.7× B) and build (₹16M, guess). Loop length and caching can push tokens to about $4,400 a month (section 9) | **3.** The team has the LangGraph target but nothing running. Testing a loop needs trace-level evals; it has a 10-turn cap risk; whether AgentCore is available in the approved region is unknown | **3** (guess). The same approval gate, but different steps on each break make proposals harder to review and trust. "Full automation" framing feeds the ops lead's headcount fear | **2.** The model chooses tools, and untrusted email text inside the loop can steer which tool it calls. There are more paths to a C4 breach, and agent traces carry confidential SSI data. It is manageable with user confirmation and read-only tools, but the open risks are the largest of the three. InfoSec's needs are unknown (U5) |

**Scores as numbers:**

| Option | Fit | Cost | Feasibility | Adoption | Security |
|--------|-----|------|-------------|----------|----------|
| A | 2 | 5 | 5 | 3 | 5 |
| B | 4 | 4 | 4 | 4 | 4 |
| C | 4 | 1 | 3 | 3 | 2 |

## 15 · Weighted totals: does the leader survive each stakeholder's weights?

Weighted total = Σ (score × weight) ÷ 100.

| Weight set (fit, cost, feas, adopt, sec) | A | B | C | Leader | Gap to 2nd |
|------------------------------------------|---|---|---|--------|------------|
| **Agreed base** (30, 15, 20, 15, 20) | 3.80 | **4.00** | 2.80 | **B** | 0.20 |
| W1 · Sponsor (40, 25, 10, 10, 15) | 3.60 | **4.00** | 2.75 | **B** | 0.40 |
| W2 · Ops lead (25, 5, 15, 40, 15) | 3.45 | **4.00** | 3.00 | **B** | 0.55 |
| W3 · Compliance (20, 5, 15, 15, 45) | **4.10** | 4.00 | 2.65 | A, **effectively tied** | 0.10 |
| W4 · InfoSec, guess (10, 5, 25, 10, 50) | **4.50** | 4.00 | 2.50 | **A** | 0.50 |
| Deck fit-heavy (40, 10, 20, 15, 15) | 3.50 | **4.00** | 3.05 | B | 0.50 |
| Deck cost-heavy (10, 40, 20, 15, 15) | **4.40** | 4.00 | 2.15 | A | 0.40 |
| Deck security-heavy (15, 15, 20, 15, 35) | **4.25** | 4.00 | 2.50 | A | 0.25 |

**What this shows:**
- **B leads whenever fit carries at least 25 points.** That covers the agreed base, the sponsor (who funds it) and the ops lead (whose team uses it).
- **A leads once fit falls to 20 or below** and security or cost rises: compliance (a tie at 0.10), InfoSec (a guess) and the deck's cost- and security-heavy sets. Under the base set, moving 10 points from fit to security is enough to flip it (fit 20, security 30: A 4.10, B 4.00).
- **C comes last under every set.** It never gets within 0.75 of the leader.
- **A wins only by scoring well on the criteria that don't ask whether the problem gets solved.** At fit 2, A would trip the pilot's stop rule (C1 not better than 18 minutes) in week two. B's lead depends on the sponsor's priority, fit, staying the largest weight.

## 16 · Score sensitivity (agreed base weights): one cell changed at a time

| Change | A | B | C | Leader |
|--------|---|---|---|--------|
| Base | 3.80 | 4.00 | 2.80 | B |
| B cost 4 → 3 (the straight-line 3.5 rounded down) | 3.80 | 3.85 | 2.80 | B, **effectively tied** |
| B adoption 4 → 3 (drafts fail C5) | 3.80 | 3.85 | 2.80 | B, **effectively tied** |
| B security 4 → 3 (InfoSec finds an open injection path) | 3.80 | 3.80 | 2.80 | **Tie** |
| A fit 2 → 3 (the KB moves C3 escalations and more than the SOP step) | **4.10** | 4.00 | 2.80 | **A** |
| A fit 2 → 1 (no movement on C1 or C3) | 3.50 | 4.00 | 2.80 | B |
| C fit 4 → 5 (the spike shows the agent covers messy cases B can't) | 3.80 | 4.00 | 3.10 | B |
| C security 2 → 4 (narrow tools plus confirmation satisfy InfoSec) | 3.80 | 4.00 | 3.20 | B |

**The cells to evidence first:**
1. **A's fit.** It is the only single score that flips the base result. Measure it in the Sprint 2 demo: time the SOP step and escalations with the KB alone.
2. **B's adoption (C5).** Score 30 drafts against the rubric.
3. **B's security.** Take the data-flow diagram and the injection tests to Vikram Rao (U5).

C does not lead under any single change.

---

## 17 · Recommendation

```
PREFERRED  Option B · Deterministic workflow on Bedrock Flows, with the analyst approving
           every draft. Weighted total 4.00 against A 3.80 and C 2.80 (agreed base weights).
           Leads under the sponsor's and the ops lead's weights. Built KB first, so that
           Option A ships inside B as its first increment.

BECAUSE    1 · FIT: it is the only option that can reach C1. It covers steps 1–4 (~20 of 22 min)
               for the 45% SSI and price/quantity slice. A cuts only the ~4 min SOP step and
               would trip the stop rule (not better than 18 min) in week two.
           2 · SECURITY AND COMPLIANCE: a fixed path with read-only lookups and an approval
               record gives Farah the trail she asked for ("easier to sign off than what we
               have today"). C4 = 0 holds by design. C's tool-choosing loop widens the
               attack surface for little gain.
           3 · COST: the lowest run cost of the three: $850 a month all-in, ₹5.56 per in-scope
               break (₹2.04 tokens + ₹3.52 AWS services), against C's ₹12.82. Run cost is under
               5% of the ₹264 of labour per break, so payback rests on coverage, not run cost.
           +   FEASIBILITY: the repo scaffold already has this shape (fixed nodes, approval
               interrupt before act), and every service is standard.
           +   ADOPTION: it "takes the chasing away", the ops lead's condition for support,
               and analysts still own every outbound message.

RISKS      R1 Coverage below 60% on messy email chains, which leaves C1 out of reach
              → Sprint 2 spike on 10 more breaks, then the golden set (O3, C1).
           R2 Drafts that "write like a robot" (C5 < 70%) → rubric-score 30 drafts.
           R3 Prompt injection through counterparty email → injection tests plus Guardrails;
              review with InfoSec (U5).
           R4 The service floor costs more than tokens ($504 against $346) → decide the vector
              store (S3 Vectors < $1 against OpenSearch $350) and PrivateLink with compliance
              (O6, O7).
           R5 Flows or the Sonnet and Haiku models may not be in the approved region (O1)
              → Step Functions with direct InvokeModel is a drop-in for the same fixed path.

CHOOSE A   if a PRIORITY changes: compliance's or InfoSec's weights are adopted (fit ≤ 20,
           security ≥ 30), or cost-heavy (10, 40, 20, 15, 15). A then leads, 4.10–4.50.
           Ship the KB as a standalone copilot first and revisit B after InfoSec review.
CHOOSE A   if a FACT changes: the Sprint 2 KB-only demo moves C1 and C3 by more than the SOP
           step (A's fit rises to 3, so A 4.10 against B 4.00). Or B's build estimate rises
           well above ₹12M, which drops B's cost to 3 and leaves an effective tie.
CHOOSE C   if a CONSTRAINT changes: the B spike shows coverage stuck below 60% because messy
           breaks need multi-hop lookups (corporate actions, chains three forwards down), and
           InfoSec accepts a tool-using agent with confirmation (C's security rises to 4).
           Even with fit 5 and security 4, C reaches only 3.50 against B 4.00, so use it for the messy residue
           only, behind B's router.

MATRIX     Weights: section 12 · Anchors: 13 · Scores and evidence: 14 · Totals under 8
           weight sets: 15 · Score sensitivity: 16 · Cost inputs: sections 6–8.
```

### Recommendation by criterion (for the readout)

| Criterion | What we recommend | Evidence | Owner, next step |
|-----------|-------------------|----------|------------------|
| **Fit** | Build B for SSI and price/quantity first; leave rung-0 types (allocation, insufficient securities: 31%) to rules and alerts; keep corporate actions on the KB answer path | Placements table; to-be map; ROI v1 base 14.2 min | AI Builder: spike on 10 more breaks; Trust and Eval: re-baseline C1 in week 0 |
| **Cost** | Set C7 at **≤ ₹8 all-in per in-scope break** (B's ₹5.56, plus 40% headroom) and keep the token-only target at ≤ ₹5. Use **S3 Vectors** unless the latency test fails, which cuts B to $500 a month and the pilot to about ₹18K. Budget alarm at 1.5× all-in | Sections 7–8, 10 | Solution Architect: Pricing Calculator estimate for the approved region; sponsor: set the pilot cap |
| **Feasibility** | Keep the repo's fixed pipeline. Implement it on Flows, or on Step Functions if Flows isn't in region. Mock REST lookups first; mailbox matching second; the Settlement Core batch round trip stays out of the pilot | Systems inventory; `graph.py`; O1 | Platform and DevOps: effort and deployment notes; confirm in-region services in the console |
| **Adoption** | Pitch it as "takes the chasing away, you approve every email"; put "not a headcount project" in writing; let the ops lead's analysts co-write the rubric and the tone guide | Ops lead interview; C5 | Client Lead: value case; ops lead: rubric sign-off |
| **Security** | Approval record for every message (C4 = 0, reconciled daily); read-only IAM for lookups; Guardrails on inbound email and outbound drafts; data in region with PrivateLink if compliance requires it; a data-flow diagram for DPDP | Compliance interview; sections 7.2 and 11 | Trust and Eval: first risk register; meet Vikram Rao (U5) with the data-flow diagram |
