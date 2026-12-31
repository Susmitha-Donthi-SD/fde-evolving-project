# 01 · Discovery interview programme, led by the Client Lead (Increment 1.3)

| | |
|-|-|
| **Owner** | **M1 · Client Lead, Sprint 1 · Susmitha Donthi** |
| **Increment** | 1.3 Discovery interviews (acceptance: notes from 3 role-played interviews; systems inventory). The Client Lead **leads** the interviews (brief §3) |
| **Companion files** | Round 1 notes and the systems inventory: [`README.md`](README.md) · Who and why: [`stakeholder-map.md`](stakeholder-map.md) |
| **Reviewed by** | _(a reviewer in a different role signs here)_ |

> **SYNTHETIC.** Role-play personas only. Round 2 is a **plan**: no answers are invented
> here. Each answer gets recorded in `README.md` after the role-played session, with the
> trainer playing the stakeholder.

---

## 1 · How the Client Lead runs every interview

| Stage | Client Lead's job | Done when |
|-------|-------------------|-----------|
| Before | Pick the 1–3 things we most need to learn; rank 5 open questions; hand each teammate one "card" question in their role's area; assign the note-taker | Plan written in the table below |
| 01 Open | Purpose, time and note-taking, said aloud; permission to quote inside the team | Stakeholder agrees |
| 02 Walk the case | Ask for **the last real case**, step by step. No hypotheticals | One real case written down |
| 03 Quantify | Get a number for every claim, marked (S), and its source ("from where?") | Every number has a marker and a source |
| 04 Constraints | What must never happen; who else must say yes | Constraints and new people listed |
| 05 Success and close | Success **in their words**; a three-sentence **playback**; the agreed next step | The stakeholder confirms the playback, or corrects it |
| After (same day) | Live-notes sheet (FACTS / ASSUMED / UNKNOWN / QUOTES / PEOPLE); unknowns get an owner and a date; update the stakeholder map | Notes committed |

**Rules held in round 1:**
- No solution named in a question.
- The sponsor's "full automation" was explored, not argued with.
- "I'd have to check" was recorded as UNKNOWN, not guessed.

---

## 2 · Round 1 (Day 2): three role-played interviews, all led by the Client Lead

| # | Stakeholder | Co-lead (card question) | Note-taker | Playback | Key outcome |
|---|-------------|-------------------------|------------|----------|-------------|
| 1 | Rohan Mehta, sponsor (champion) | Solution Architect: "Who else has to say yes?" | Trust and Eval | ✅ Confirmed, adding "and nothing goes wrong in front of a client" | **Reframe:** he accepts a human approval step if handling time halves and fails drop |
| 2 | Anita Desai, ops lead (sceptic) | AI Builder: "Which systems, and how do you get in?" | Platform and DevOps | ✅ Confirmed, adding "Put 'not a headcount project' in writing" | ~15 of 25 min is gathering, not deciding; the mailbox is "the real system of record"; two SSI SOPs disagree |
| 3 | Farah Iqbal, compliance (gatekeeper) | Trust and Eval: "Where may SSI data be stored?" | Solution Architect | ✅ Confirmed, adding "and show me what happens when the tool is wrong" | Four-eyes and named approvers are policy; a recorded draft-and-approve flow is "easier to sign off than what we have today" |

**Acceptance (1.3):** notes from 3 interviews ✅ and the systems inventory ✅ are in [`README.md`](README.md).
Round 1 named **seven new stakeholders**, now in [`stakeholder-map.md`](stakeholder-map.md),
and **seven unknowns, U1–U7**. Mapping later added U8.

---

## 3 · Unknowns tracker: what discovery still owes the project

Status on Day 5. **Overdue** means the date set in round 1 has passed.

| # | Unknown | Ask (stakeholder) | Due | Status | Why it matters (where it lands) |
|---|---------|-------------------|-----|--------|---------------------------------|
| U1 | In-scope share: the ops lead's 55% against the dashboard's 48% | S2 Anita: ticket-tag export | Day 3 | 🔴 **Overdue** | Sizes the slice (540 a day) and the whole ROI |
| U2 | What is inside finance's ₹440 per break | S5 finance BP | Day 3 | 🔴 **Overdue** | ₹12 against ₹20 a minute: payback 12 → 7 months |
| U3 | How the 22 minutes is timestamped | S2 Anita / ticketing tool owner | Day 3 | 🔴 **Overdue** | The C1 baseline |
| U4 | Settlement Core cut-off and response times | S9 core owner | Day 4 | 🔴 **Overdue** | Out of pilot scope, but needed for the scale-up story |
| U5 | What InfoSec needs to see | S4 Vikram Rao | Day 4 | 🔴 **Overdue** | Gatekeeper; drives the security score in the options matrix |
| U6 | Retention of AI drafts and prompts | S11 records and legal (via Farah) | Sprint 3 | 🟡 Open | Logging design (Sprint 3) |
| U7 | Which SSI SOP version is current | S10 ops wiki owner | Sprint 2, before retrieval | 🟡 Open | Citations are only as good as the SOP |
| U8 | Can "the system" be the maker, with the analyst as checker? | S3 Farah | Day 4 | 🔴 **Overdue** | Removes the second-analyst handoff, or keeps it (to-be map) |

**What the synthetic pack already tells us** (measured on `data/breaks.jsonl`, 300 tickets).
These are **(M-pack)** values: measured on synthetic data built from the said figures, so
they are a hint for the interviews, not a baseline.

| Question | Pack value | Take to |
|----------|------------|---------|
| In-scope share (SSI + price/qty) | 45% (135 of 300), by construction | S2, U1: does the real export agree? |
| In-scope mean handling minutes | 22.5 (SSI 24.5, price/qty 19.3) against 22.0 desk-wide | S2, U3 |
| In-scope escalation rate | **29.6%** against 35% desk-wide | S2: **C3's 35% → 25% target may need re-basing to the in-scope rate** |
| …of which "SOP unclear" | 18 of 40 (45%) | S7 senior analysts |
| In-scope breaks with a counterparty email | **52%** against 40% desk-wide | AI Builder: messy email chains are the coverage risk (ROI v1.1) |
| Wrong-detail incidents | Both of the 2 seeded incidents are SSI breaks | S3 Farah: C6 |

---

## 4 · Round 2 plans (Day 5–6, before the sprint readout)

Order of priority: **gatekeepers first** (S4, S3), then the numbers the ROI rests on (S5, S2),
then the scale-up dependencies (S9, S10).

### R2-1 · Vikram Rao, InfoSec (gatekeeper, expected sceptic) · U5 · first contact

- **Lead:** Client Lead. **Card question:** Trust and Eval. **Notes:** Platform and DevOps.
- **Intro:** through Anita, who offered.
- **What we most need to learn:**
  1. What evidence InfoSec needs before a pilot touches SSI data and counterparty email.
  2. Their non-negotiables.
  3. Who in InfoSec signs off, and when.
- **Ranked questions:**
  1. Walk me through the last new tool you reviewed that handled confidential data. What did you ask for?
  2. What must never happen with SSI data or counterparty email, whatever the tool?
  3. Where may confidential data be processed and logged, and by whom?
  4. How do you treat text that arrives from outside the bank, such as counterparty emails? *(Trust and Eval's card)*
  5. What would you need to see, and by when, to be comfortable with a pilot for 8 analysts?
- **Bring:** the scope-out list, the read-only access list, the "no writes to Settlement Core" rule.
- **Don't bring:** an architecture pitch.
- **Done when:** U5 has an answer and a named sign-off owner, and the options-matrix security scores are re-checked.

### R2-2 · Farah Iqbal, compliance (gatekeeper) · U8, U6 intro

- **Lead:** Client Lead. **Card question:** Trust and Eval. **Notes:** Solution Architect.
- **What we most need to learn:**
  1. Whether the system may act as maker (U8).
  2. Whether the approval-record fields are complete.
  3. An introduction to records management (U6).
- **Ranked questions:**
  1. Walk us through what you would check in this approval record. *(Bring a mock-up: approver, exact text, sources, timestamps, what the approver saw.)*
  2. If the system prepares the draft, who is the maker for audit purposes?
  3. "Show me what happens when the tool is wrong": which wrong cases should the demo include?
  4. Who in records management should we speak to about drafts nobody sends?
- **Done when:** U8 is answered yes or no, with a date, and the C4 reconciliation method is agreed.

### R2-3 · Finance business partner · U2

- **Lead:** Client Lead. **Notes:** Solution Architect.
- **Intro:** through Rohan.
- **Ranked questions:**
  1. How was the ₹440 per break built: which costs are inside it?
  2. What did fails cost last year in penalties and funding? Is there a per-fail figure?
  3. Is there any overtime or contractor spend on the desk that capacity could replace?
  4. How would finance want a pilot's benefit reported?
- **Done when:** the ₹ per minute rate (₹12 or ₹20) and the loss avoided per aged break move from (S/A) to a finance figure. Then re-run the ROI v1.1 sensitivity.

### R2-4 · Anita Desai, ops lead · U1, U3, pilot team, rubric

- **Lead:** Client Lead. **Card question:** AI Builder. **Notes:** Platform and DevOps.
- **Ranked questions:**
  1. Can we see last month's ticket-tag export? *(U1: 55% or 48%)*
  2. When a ticket's handling time is stamped, what starts and stops the clock? *(U3)*
  3. Which 8 analysts would you choose for the pilot, and why?
  4. What would make you reject a draft? *(This seeds the C5 rubric; she co-writes it.)*
  5. The synthetic pack shows in-scope escalations nearer 30% than 35%. Does that match what you see?
- **Done when:** U1 and U3 are answered, the pilot team is named, and the rubric draft is agreed.

### R2-5 · Settlement Core owner · U4

- **Lead:** Client Lead. **Card question:** Solution Architect.
- **Ranked questions:**
  1. Walk me through yesterday's batch: when is the cut-off and when does the response come back?
  2. What happens to an instruction that misses the cut-off?
  3. Who approves a new source of instructions?
- **Done when:** U4 is answered. Writes stay **out of the pilot**, and we say so in the opening.

### R2-6 · Ops wiki owner · U7

- **Lead:** Client Lead. **Card question:** AI Builder.
- **Ranked questions:**
  1. There are two SSI SOPs that disagree on when to call versus email. Which governs today?
  2. How are SOP changes approved, versioned and announced?
  3. Who should be told when the copilot cites a SOP that looks out of date?
- **Done when:** one SSI SOP is named as current. This must happen before the Sprint 2 knowledge base ingests the wiki.

---

## 5 · After round 2: what the Client Lead updates

| If we learn… | Update |
|--------------|--------|
| U1, U3 | Problem statement SCOPE IN share; C1 baseline; ROI v1.1 inputs ([`../02-value/README.md`](../02-value/README.md)) |
| U2 | ROI ₹ per minute and loss avoided; sensitivity line |
| U5, U8 | Stakeholder map stance; options-matrix security scores ([`../03-options/README.md`](../03-options/README.md) §14) |
| U7 | Hand to the AI Builder for Sprint 2 retrieval |
| Anyone new named | Stakeholder map v2 |
