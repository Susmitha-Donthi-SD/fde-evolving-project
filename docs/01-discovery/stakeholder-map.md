# 01 · Stakeholder map v1 (Increment 1.1)

| | |
|-|-|
| **Owner** | **M1 · Client Lead, Sprint 1 · Susmitha Donthi** |
| **Increment** | 1.1 Stakeholder map v1 (acceptance: ≥ 7 stakeholders including a champion, a sceptic and a gatekeeper; influence and interest grid; interview plan per person) |
| **Built from** | The three Day 2 interviews in [`README.md`](README.md), the systems inventory, the "new stakeholders" list in the cross-interview synthesis, and the project brief |
| **Reviewed by** | _(a reviewer in a different role signs here, per the repo conventions)_ |

> **SYNTHETIC.** Every person is an invented role-play persona at fictional Northbridge
> Securities. Where no name was given in an interview, the person is listed by role only.
> Stance, influence and interest are **our reading** of the interview evidence, marked
> **(S)** if the person said it, **(A)** if we inferred it.

---

## 1 · Who is who (14 stakeholders)

| # | Stakeholder | Role in the decision | Stance today | Influence | Interest | What they care about (evidence) | What they need to see to say yes |
|---|-------------|----------------------|--------------|-----------|----------|----------------------------------|-----------------------------------|
| S1 | **Rohan Mehta**, Head of Settlement Operations | **Sponsor · CHAMPION** · funds the pilot, sets the budget cap | Champion. Wanted "full automation" and accepted the human approval step: "If handling time halves and fails go down, I don't care who presses the button" (S) | High | High | Fewer fails, a lower cost per break, no new risk, "nothing goes wrong in front of a client" (S) | A per-break cost (S: "once I see a cost model with a per-break number"), payback, and the C1–C4 numbers |
| S2 | **Anita Desai**, Ops team lead | **User owner · SCEPTIC (cautious)** · her team runs the pilot | Cautious; "Is this about cutting my team?" (S). Supportive "if it's an assistant that takes the chasing away" (S) | High (adoption) | High | Analysts stay in control; "emails I'd sign myself"; less chasing; juniors stop escalating SOP questions (S) | "Not a headcount project" in writing (S, now in SCOPE OUT); drafts that don't "write like a robot"; nothing sent unseen |
| S3 | **Farah Iqbal**, Compliance officer | **GATEKEEPER** · signs off outbound-message and data controls | Gatekeeper and open-minded: "Nothing I say today is a sign-off" but "if I get that trail, a draft-and-approve flow is easier to sign off than what we have today" (S) | High | High | Four-eyes on every message, named approvers, an audit trail, data in region, DPDP (S) | The audit-record fields, a data-flow diagram, "what happens when the tool is wrong" (S), and the U8 maker/checker answer |
| S4 | **Vikram Rao**, Information Security | **GATEKEEPER · expected SCEPTIC** · can block go-live | Unknown first-hand. The ops lead says "Information security will never agree to this" (S, second-hand) | High | Medium (not engaged yet, A) | Data residency, confidential SSI data, prompt injection from emails, access control (A, from the compliance interview and brief threat seeds) | Unknown: **U5**. Round-2 interview is our first priority |
| S5 | Finance business partner (name unknown) | Owns the ₹440 "cost per break" figure | Neutral (A) | Medium | Medium | Whether the ₹440 is a ₹20 fully loaded minute or something else (A) | A clear ROI with its assumptions; the penalty and funding cost per fail (U2) |
| S6 | Settlement analysts (~60; pilot team ~8 on the day shift) | **End users** | Unknown, probably wary (A, from the ops lead's headcount concern) | Medium (high collectively) | High | Their names on emails; not being replaced; fewer systems to open (S, via the ops lead) | A demo on real-looking breaks; rejecting a draft is easy and never penalised |
| S7 | Senior analysts (4) | Corporate actions and escalations | Neutral (A) | Medium | Medium | Fewer "which SOP?" escalations; CA judgement stays theirs (S, ops lead) | Escalations arrive with the case pack attached |
| S8 | Reference-data team lead (name unknown) | Owns the SSI database and SSI fixes | Neutral (A) | Medium (owns confidential data) | Low | No changes to their data; read-only access (A) | Read-only service account; bad-SSI flags routed to them as today |
| S9 | Settlement Core owner (name unknown) | Owns the legacy core (batch file only) | Neutral (A) | Medium | Low | No writes to the core in the pilot (scope out); cut-off times (U4) | Confirmation that the pilot doesn't touch Settlement Core |
| S10 | Ops wiki owner (name unknown) | Owns the 40+ SOPs, including the two conflicting SSI versions | Unknown | Medium (SOP quality drives citations) | Low | Unknown | Which SSI SOP is current (**U7**, needed before retrieval in Sprint 2) |
| S11 | Records management and legal | Retention of AI drafts, prompts and outputs | Unknown | Medium–high (can block) | Low | Retention rules: 8 years for communications (S, unconfirmed) | An answer to **U6** before Sprint 3 |
| S12 | Treasury | Borrow and funding decisions | Neutral | Low | Low | "No tool decides that" (S, ops lead) | Nothing: insufficient securities is out of scope |
| S13 | Allocation engine owner (name unknown) | Owns the allocation rules (rung 0) | Neutral | Low | Low | Unknown | A trigger fix, separate from the copilot (03-options) |
| S14 | Counterparties (external) | Receive the messages | n/a | Low | Low | Correct, timely messages | Nothing changes on their side (scope out) |

**The required roles (acceptance check):**
- **Champion:** S1, Rohan Mehta.
- **Sceptic:** S2, Anita Desai, cautious about headcount and control. S4 is an expected sceptic, second-hand.
- **Gatekeepers:** S3, Farah Iqbal (compliance sign-off) and S4, Vikram Rao (InfoSec). S11 can also block on retention.

---

## 2 · Influence and interest grid

```mermaid
quadrantChart
    title Northbridge stakeholders · influence vs interest (v1, Day 5)
    x-axis Low interest --> High interest
    y-axis Low influence --> High influence
    quadrant-1 Manage closely
    quadrant-2 Keep satisfied
    quadrant-3 Monitor
    quadrant-4 Keep informed
    S1 Rohan sponsor: [0.90, 0.95]
    S3 Farah compliance: [0.80, 0.90]
    S2 Anita ops lead: [0.95, 0.76]
    S4 Vikram InfoSec: [0.35, 0.88]
    S11 Records and legal: [0.20, 0.70]
    S5 Finance BP: [0.45, 0.60]
    S9 Core owner: [0.15, 0.55]
    S8 Reference data: [0.30, 0.45]
    S10 Wiki owner: [0.25, 0.40]
    S6 Pilot analysts: [0.85, 0.40]
    S7 Senior analysts: [0.58, 0.35]
    S12 Treasury: [0.10, 0.20]
    S13 Allocation owner: [0.20, 0.15]
    S14 Counterparties: [0.05, 0.10]
```

| Quadrant | Who | How we engage | Cadence |
|----------|-----|---------------|---------|
| **Manage closely** (high influence, high interest) | S1 Rohan, S3 Farah, S2 Anita | Co-own the success criteria; walk each one through the problem statement, ROI and options before the readout; no surprises | Weekly 15-min check-in, plus each sprint review |
| **Keep satisfied** (high influence, lower interest) | S4 Vikram, S11 records and legal, S5 finance, S9 core owner | Short, specific asks tied to one unknown each (U2, U4, U5, U6). Bring an artefact (a data-flow diagram, the ROI inputs), not a pitch | Once per sprint, or at the point their answer is needed |
| **Keep informed** (lower influence, high interest) | S6 pilot analysts, S7 senior analysts | Demo early (Sprint 2), co-write the draft rubric (C5), say "not a headcount project" out loud | Sprint 2 demo, then weekly in the pilot |
| **Monitor** | S8 reference data, S10 wiki owner, S12 treasury, S13 allocation owner, S14 counterparties | Minimal; S8 and S10 move up when Sprint 2 needs read-only access and the current SOP (U7) | As needed |

**Movement we want by the end of Sprint 2:**
- **Vikram (S4)** from "keep satisfied" to "manage closely", as an engaged gatekeeper rather than a late blocker.
- **Anita (S2)** from cautious sceptic to champion for her team.
- **The ops wiki owner (S10)** engaged before retrieval is built, because U7 blocks citations.

---

## 3 · Who influences whom (paths to a yes)

```mermaid
flowchart LR
  S1["S1 Rohan<br/>sponsor · champion"] -- "takes outbound-message changes to" --> S3["S3 Farah<br/>compliance · gatekeeper"]
  S2["S2 Anita<br/>ops lead · sceptic"] -- "offered the intro to" --> S4["S4 Vikram<br/>InfoSec · gatekeeper"]
  S3 -- "retention questions to" --> S11["S11 Records + legal"]
  S1 -- "₹440 figure from" --> S5["S5 Finance BP"]
  S2 -- "runs the team of" --> S6["S6 Pilot analysts"]
  S2 -- "escalates to" --> S7["S7 Senior analysts"]
  S2 -- "raises SSI fixes with" --> S8["S8 Reference data"]
  S3 -- "batch cut-off via" --> S9["S9 Core owner"]
  S2 -. "SOP versions (U7)" .-> S10["S10 Wiki owner"]
```

**What this tells the Client Lead:**
1. **Compliance is on the sponsor's critical path.** Rohan won't go ahead without Farah ("Farah will want her say", S), so her evidence list is our acceptance list.
2. **InfoSec comes through the ops lead.** Anita offered to set up the meeting with Vikram, so taking up that offer also builds trust with her.
3. **Finance can raise or lower the whole ROI.** If the ₹440 is a ₹20 minute, payback falls from about 12 to about 7 months (02-value).

---

## 4 · Interview plan per person

Interviews follow the program's arc: **Open → Walk the case → Quantify → Constraints → Success and close.**
Questions are open and name no solution. Round 1 notes are in [`README.md`](README.md). Round 2
plans and their status are in [`interview-programme.md`](interview-programme.md).

| # | Stakeholder | Round | Status | Goal of the conversation | Lead + note-taker | Top questions (ranked) |
|---|-------------|-------|--------|---------------------------|-------------------|------------------------|
| S1 | Rohan Mehta | R1 Day 2 · R2 Day 5–6 | R1 ✅ done, playback confirmed · R2 planned | R1: what "full automation" means; the success numbers. R2: set the pilot budget cap and the C7 target from the cost model | Client Lead + Solution Architect · Trust and Eval | R2: 1. "With ₹5.56 per in-scope break all-in, what cap would you set for six weeks?" 2. "Which outcome would you cut first if the pilot had to be smaller?" 3. "Who else must see the readout?" |
| S2 | Anita Desai | R1 Day 2 · R2 Day 5 | R1 ✅ done · R2 planned | R1: the walk-through of a real SSI break. R2: U1 (ticket tags), U3 (timestamps), choosing the pilot team, the draft rubric | Client Lead + AI Builder · Platform and DevOps | R2: 1. "Can we see the ticket-tag export for last month?" 2. "How is a ticket's handling time stamped?" 3. "What would make an analyst reject a draft?" |
| S3 | Farah Iqbal | R1 Day 2 · R2 Day 5–6 | R1 ✅ done · R2 planned | R1: controls and audit trail. R2: U8 (system as maker), audit-record fields, intro to records management | Client Lead + Trust and Eval · Solution Architect | R2: 1. "Can the system be the maker and the analyst the checker?" 2. "Walk us through what you'd check in this approval record." 3. "What should happen when the tool is wrong?" |
| S4 | Vikram Rao | R2 Day 5–6 (first contact) | ⏳ **Planned, overdue** (U5 was due Day 4) | Learn what InfoSec needs to see before a pilot touches SSI data and counterparty email | Client Lead + Trust and Eval · Platform and DevOps | 1. "Walk me through the last new tool you approved for confidential data." 2. "What must never happen with SSI data?" 3. "What evidence would you want before a pilot?" |
| S5 | Finance business partner | R2 Day 5 | ⏳ Planned, overdue (U2 was due Day 3) | What is inside the ₹440; the penalty and funding cost per fail | Client Lead · Solution Architect | 1. "How was the ₹440 per break built?" 2. "What did fails cost last year, per fail?" 3. "Is there overtime or contractor spend on the desk?" |
| S6 | Pilot analysts (2–3 volunteers) | Sprint 2 demo | Planned | How they really work a break; what makes a draft usable | Client Lead + AI Builder | 1. "Show me the last break you closed." 2. "What would you change in this draft before sending?" 3. "What would stop you using this?" |
| S7 | Senior analysts | Sprint 2 | Planned | Which escalations are "which SOP?"; corporate-action judgement | Client Lead · Trust and Eval | 1. "Of last week's escalations, which could the junior have solved with the right SOP?" 2. "What do you need in an escalation?" |
| S8 | Reference-data team lead | Sprint 2 | Planned | Read-only access; how bad SSI records are flagged | Platform and DevOps (Client Lead introduces) | 1. "How do you find out about a bad SSI today?" 2. "What would read-only access need from us?" |
| S9 | Settlement Core owner | R2 Day 5–6 | ⏳ Planned, overdue (U4 was due Day 4) | Cut-off and response times; confirm no pilot writes | Client Lead + Solution Architect | 1. "Walk me through the daily batch: when does it cut off?" 2. "What happens to a late instruction?" |
| S10 | Ops wiki owner | Before Sprint 2 retrieval | ⏳ Planned (U7) | Which SSI SOP is current, and who approves changes | Client Lead + AI Builder | 1. "There are two SSI SOPs that disagree. Which governs today?" 2. "How are SOP changes approved and announced?" |
| S11 | Records management and legal | Sprint 3 (intro now) | Planned (U6) | Retention of AI drafts and prompts | Trust and Eval (Client Lead introduces via Farah) | 1. "Do drafts nobody sends count as communications?" 2. "How long must prompts and outputs be kept?" |
| S12–S14 | Treasury, allocation owner, counterparties | n/a | Not interviewed | Out of scope for the pilot (03-options placements) | n/a | n/a |

---

## 5 · Concerns we heard, and where the value story answers them

| Stakeholder | Concern (S) | Where it is answered |
|-------------|-------------|----------------------|
| S1 Rohan | "Nothing goes wrong in front of a client" | C4 = 0 and C6 no increase ([`../02-value/README.md`](../02-value/README.md)); every message approved |
| S1 Rohan | "Cheaper per break" | ROI v1.1 and C7 (02-value); all-in ₹5.56 per in-scope break (03-options §8) |
| S2 Anita | "Is this about cutting my team?" | SCOPE OUT: headcount reduction is not a goal (problem statement) |
| S2 Anita | "My name is on those emails" | Analyst approves, edits or rejects every draft (to-be map) |
| S3 Farah | "A reply-all saying OK, which is a terrible audit trail" | Approval record: approver, text, sources, timestamps (to-be map; C4 daily reconciliation) |
| S3 Farah | "Show me what happens when the tool is wrong" | Exception route to the manual path; stop rule (02-value); Sprint 2 demo to include wrong cases |
| S4 Vikram | Unknown (U5) | Round 2 interview, then the data-flow diagram |

---

## Change log

| Version | Date | By | Change |
|---------|------|----|--------|
| v1 | 2026-12-31 (Day 5) | M1 · Client Lead (Susmitha Donthi) | First map: 14 stakeholders, grid, influence paths, interview plan per person. Built from the Day 2 notes; the "new stakeholders" list in the discovery README is now folded in |
