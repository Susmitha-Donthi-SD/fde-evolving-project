# 01 · Discovery: interview notes (Increment 1.3)

> **SYNTHETIC.** Every person, number and quote below is invented for the FDE Capability
> Program role-play. Northbridge Securities is fictional. No real client data.

> **Sprint 1 Client Lead (M1 · Susmitha Donthi):** led all three interviews below (Increment
> 1.3). Client Lead files in this folder:
> - [`stakeholder-map.md`](stakeholder-map.md): Increment 1.1, 14 stakeholders, grid, interview plan per person.
> - [`interview-programme.md`](interview-programme.md): how the interviews are run, the U1–U8 tracker, round 2 plans.
> - [`pain-point-screen.md`](pain-point-screen.md): Increment 1.2, 16 pain points tagged Rule, RPA, Workflow, RAG or Agent; 14 rejected as agent candidates.
> - [`problem-statement.md`](problem-statement.md): Increment 1.5, a pointer to the confirmed statement in `02-value/`, with a summary.

Three 15-minute role-played interviews, run on Day 2 using the interview arc:
**Open → Walk the case → Quantify → Constraints → Success and close.**

**How to read these notes**

- Every number is marked **(S)** said, **(M)** measured or **(A)** assumed, with its source.
- Notes are split into **FACTS / ASSUMED / UNKNOWN / QUOTES / PEOPLE**, as on the live-notes sheet.
- Exact quotes are kept, especially on success.
- `→ owner` after an unknown says who we ask next.

| # | Stakeholder | Persona (synthetic) | Lead interviewers | Note-taker | Time |
|---|-------------|---------------------|-------------------|------------|------|
| 1 | Head of Settlement Operations (sponsor) | Rohan Mehta | Team 1 (Client Lead + Solution Architect) | Trust and Eval | 15 min |
| 2 | Ops team lead | Anita Desai | Team 2 (Client Lead + AI Builder) | Platform and DevOps | 15 min |
| 3 | Compliance officer | Farah Iqbal | Team 3 (Client Lead + Trust and Eval) | Solution Architect | 15 min |

---

## Interview 1: Head of Settlement Operations (sponsor)

**Stance going in:** champion who wants "full automation". **Cares about:** fewer fails, lower cost per break, no new risk.

### Plan

What we most need to learn:
1. What "full automation" means to him on a normal day, and what must never happen.
2. Which outcome he will judge the pilot on, with a number.
3. Budget and timeline pressure (the shorter settlement cycle).

Ranked questions (open, none names a solution):
1. What happens on the desk when a break appears?
2. What would a good normal Tuesday look like a year from now?
3. What is the worst that happens if a break is handled wrongly?
4. How will you know, in numbers, that the pilot worked?
5. Who else has to say yes before this goes live? *(Solution Architect's card)*

### Notes by arc stage

**01 · Open.** We gave him the purpose (understand the break process before proposing anything), the time (15 minutes) and told him we were taking notes. He agreed to being quoted inside the team.

**02 · Walk the case.** He doesn't handle breaks himself. He sees them on the 07:30 ageing report and in escalations. The last one he got involved in was a large ETF sell to a custodian client that failed because of a wrong SSI. The counterparty had changed custodian a week earlier and the update "sat in someone's inbox". He spent the next morning on the phone with the client.

> **FDE:** What would full automation look like on a normal Tuesday?
> **Head:** Analysts would not touch routine breaks.
> **FDE:** Which breaks do you count as routine?
> **Head:** The ones that follow the SOP, I think.
> **FDE:** About how many is that?
> **Head:** I'd have to check. Ask Anita.
> **FDE:** I'll note that as unknown. What's the worst that happens if one is handled wrongly?
> **Head:** A fail. Penalties, funding cost, and a client on the phone. And if it's a wrong SSI, the cash goes somewhere it shouldn't.

**03 · Quantify.**
- About 1,200 breaks a day (S, ops dashboard). "It spikes to around 1,800 (S) on index-rebalance and month-end days."
- About 22 minutes per break (S, "from ticket timestamps, I've not checked how they're taken").
- About 6% still open after T+2 (S, ageing report). Those are what turn into fails and penalties.
- Cost per break: "Finance gave me a number of around ₹440 per break all-in (S, finance)." He couldn't say what's in it.
- Fail penalties plus funding cost "ran into crores last year" (S, no figure given).

**04 · Constraints.**
- Settlement cycle is shortening, so there is "half the time to fix the same errors" (S).
- No new headcount this year. "I'm not asking for people, I'm asking for time back."
- Budget: he'll set the pilot cap "once I see a cost model with a per-break number" (S). No figure yet.
- He has to take any outbound-message change to compliance. "Farah will want her say."
- Asked "If an analyst approved each proposal in under a minute, would that still count?", he said: **"If handling time halves and fails go down, I don't care who presses the button."** This is the key reframe: he will accept a human approval step.

**05 · Success and close.** Success in his words: "fewer fails", "cheaper per break", "no new risk", "my analysts on the hard ones, not the boring ones".

**Playback (three sentences):**
> You want analysts to stop spending their day on routine breaks so they can focus on the hard ones, without adding any new risk. You'll judge the pilot on fewer breaks ageing past T+2 and a lower cost per break, and you'd accept an analyst approving each action if handling time roughly halves. Next, we'll confirm with Anita how many breaks are routine and bring you a cost model so you can set the pilot budget.

He confirmed it, adding: "and nothing goes wrong in front of a client."

### Live-notes sheet

```
FACTS     About 1,200 breaks a day; ~1,800 on peak days (S, ops dashboard)
          About 22 min per break (S, ticket timestamps, method unverified)
          About 6% open after T+2 (S, ageing report)
          No new headcount this year (S)
ASSUMED   ₹440 cost per break all-in (S from finance, contents unknown → treat as A)
          "Routine" = breaks that follow an SOP (A, check tickets)
          Halving handling time (22 → 11 min) is his implicit target (A, from "halves")
UNKNOWN   Share of breaks that are routine → ops lead
          What is inside the ₹440 → finance
          Penalty + funding cost per fail, last 12 months → finance
          Pilot budget cap → sponsor, after cost model
          Who approves outbound messages → compliance
QUOTES    "Analysts would not touch routine breaks."
          "If handling time halves and fails go down, I don't care who presses the button."
          "I'm not asking for people, I'm asking for time back."
          "Nothing goes wrong in front of a client."
PEOPLE    Rohan Mehta (sponsor); Anita Desai (ops lead); Farah Iqbal (compliance);
          NEW: finance business partner (owns the ₹440 figure)
```

---

## Interview 2: Ops team lead

**Stance going in:** cautious, worried about adoption. **Cares about:** analysts keep control; quality of counterparty messages.

### Plan

What we most need to learn:
1. Step by step, what an analyst does on the last break they handled, and where the time goes.
2. Which break types are routine and roughly what share.
3. What would make analysts trust or reject a proposal.

Ranked questions:
1. Walk me through the last break you or your team handled, step by step.
2. How long did that one take, and which step took longest?
3. Who fixes a bad SSI record, and how often does that happen?
4. What makes a counterparty email good or bad?
5. Which systems do analysts open for one break, and how do they get into each? *(AI Builder's card)*

### Notes by arc stage

**01 · Open.** Purpose and time given. She asked straight away: "Is this about cutting my team?" We said our goal is understanding the work, not sizing the team, and noted the concern.

**02 · Walk the case.** Yesterday's 14:10 break was an **SSI mismatch** on a bond sell to an overseas broker:
1. Ticket opens from the break file. Analyst reads the description (1 min).
2. Pulls the trade in trade capture: ISIN, quantity, settlement date (2 min).
3. Opens the SSI database and compares custodian, BIC and account with the confirmation PDF in the shared mailbox. Finding the right PDF took 6 minutes: "the mailbox is the real system of record and it's a mess".
4. Checks the Ops wiki for the SSI SOP. "There are two versions and they disagree on when to call versus email." (4 min)
5. Drafts an email to the counterparty and gets a colleague to check it (6 min, including waiting for the colleague).
6. Waits for the reply. The reply came at 16:40, after more chasing (not counted in handling time).

Total hands-on time was about 25 minutes (S, her estimate). "Most of it is chasing and looking things up, not deciding."

**03 · Quantify.**
- **About 55% of breaks are SSI mismatches or missing allocations (S, "check the ticket tags").** Both get fixed the same way: check a reference record, then email.
- Allocations: "Pure rules. The allocation engine has the data; it just waits for us to press go." (S)
- Corporate actions (about 9%, S) go to two senior analysts. "You have to read the notice properly. That's judgement."
- Insufficient securities (about 11%, S): "That's a funding or borrow decision with treasury. No tool decides that."
- Team: about 60 analysts across two shifts (S). Loaded cost about ₹12 per analyst minute (S, "the figure HR uses"). At 22 minutes that is ≈ ₹264 of labour per break (A, our arithmetic), which is less than the sponsor's ₹440.
- Bad SSI records: "A couple a week (S). Whoever finds it raises a ticket to reference data, which takes a day (S)."
- Escalations: about 35% (S, ticket tags). "Half of those are juniors not sure which SOP applies (A, her impression)."

**04 · Constraints.**
- "Information security will never agree to this." We asked who in security, what they would need to see, and for an introduction. She named Vikram Rao (InfoSec) and offered to set it up.
- Counterparty emails are free-form, often with forwarded chains from third parties pasted in. "Sometimes the instruction we need is three forwards down."
- Analysts would reject a tool that "writes like a robot" or sends anything without them seeing it.
- She shut down "auto-send" immediately: "My name is on those emails."
- Hidden concern, raised again at the close: whether this is a headcount play. She is supportive "if it's an assistant that takes the chasing away".

**05 · Success and close.** Success in her words: "less chasing", "juniors stop escalating SOP questions", "emails I'd sign myself", "my analysts stay in control".

**Playback:**
> Most of an analyst's 20-odd minutes goes on finding records and chasing, not on deciding, and about half of breaks are SSI or allocation ones fixed by checking a reference record and emailing. Analysts must see and own every outbound message, and the emails must read like your best analyst wrote them. Next, we'll check the ticket tags to confirm the 55% and meet Vikram in InfoSec with you.

She confirmed it and added: "Put 'not a headcount project' in writing somewhere."

### Live-notes sheet

```
FACTS     Last SSI break: ~25 min hands-on; 6 min finding the PDF (S, her walk-through)
          ~55% of breaks are SSI mismatch or missing allocation (S, verify in ticket tags)
          ~60 analysts across two shifts (S)
          Loaded analyst cost ≈ ₹12 per minute (S, HR figure)
          ~35% escalated (S, ticket tags)
          Bad SSI records found a couple of times a week; fix takes ~1 day (S)
ASSUMED   Labour cost per break ≈ 22 × ₹12 = ₹264 (A, derived; differs from sponsor's ₹440)
          Half of escalations are "which SOP applies" questions (A, her impression)
          Allocations are fully rule-based in the allocation engine (A, confirm with engine owner)
UNKNOWN   Which SOP version is current for SSI breaks → ops wiki owner
          How handling time is timestamped (open→close? includes waiting?) → ops lead / tooling
          What InfoSec needs to see → Vikram Rao (InfoSec)
          Corporate-action volume handled by the 2 seniors per day → ops lead
QUOTES    "Most of it is chasing and looking things up, not deciding."
          "The mailbox is the real system of record and it's a mess."
          "My name is on those emails."
          "Information security will never agree to this."
          "Put 'not a headcount project' in writing somewhere."
PEOPLE    Anita Desai (ops lead); NEW: Vikram Rao (InfoSec); reference-data team (SSI fixes);
          ops wiki owner (unnamed); allocation engine owner (unnamed); treasury (borrow decisions)
```

---

## Interview 3: Compliance officer

**Stance going in:** gatekeeper. **Cares about:** four-eyes on outbound messages; audit trail.

### Plan

What we most need to learn:
1. The exact controls on outbound counterparty messages and on writes to Settlement Core.
2. What an acceptable audit trail must contain.
3. Data rules: classification, location, what may appear in logs.

Ranked questions:
1. Walk me through how an outbound counterparty message is approved today.
2. What has gone wrong with an outbound message in the past year?
3. What would you need to see to be comfortable with a new step in that process?
4. What must never happen, whatever the tool?
5. Where may SSI data be stored and processed, and who may see it? *(Trust and Eval's card)*

### Notes by arc stage

**01 · Open.** Purpose and time given. She opened with: "Nothing I say today is a sign-off." Noted.

**02 · Walk the case.** For an outbound message today, the analyst drafts it, a second analyst checks it (the maker-checker / four-eyes check), then it is sent from the shared mailbox. The checker's approval is "a reply-all saying OK, which is a terrible audit trail". The last incident she investigated was a **wrong SSI sent to a counterparty**: the checker approved it without opening the SSI database. No money was lost, but it was reportable internally.

**03 · Quantify.**
- **Four-eyes is required on any outbound counterparty message (S, policy).** No exceptions for "routine".
- Wrong-SSI or wrong-detail messages sent: 2 last quarter (S, incident log). Each takes about 2 days of compliance time to investigate (S).
- Audit sample: she reviews about 30 outbound messages a month by hand (S).
- Retention: "Communications are kept for 8 years, I believe (S, to confirm with records management)."

**04 · Constraints.**
- **No autonomous writes to Settlement Core.** Every instruction in the batch file must be traceable to a named approver (S, policy).
- Settlement Core takes a batch file; "the core team owns that, ask them about the cut-off" → core system owner.
- **Data stays in the approved AWS region. SSI data is classified confidential (S, data classification policy).** Account numbers must not appear in logs, prompts sent outside the region, or analytics.
- Counterparty emails are untrusted input. "People paste all sorts in, including other clients' details."
- Personal data in emails (names, phone numbers) falls under the DPDP Act. She'll want a data-flow diagram.
- Asked "What would a draft-and-approve flow need for you to sign it off?", she listed: a named maker (or "the system") and a named checker, the exact text sent, the sources used, the timestamps, and evidence the checker saw the source records. **"If I get that trail, a draft-and-approve flow is easier to sign off than what we have today."**

**05 · Success and close.** Success in her words: "every outbound message has two names on it", "I can rebuild why we sent it", "zero messages sent without approval", "fewer wrong-SSI incidents, not more".

**Playback:**
> Any message to a counterparty needs four-eyes, and nothing may be written to Settlement Core without a named approver. Today's approval trail is weak, so a flow that drafts and then records who approved, what was sent and which sources were used could be easier to sign off than today's process. Next, we'll bring you a data-flow diagram showing where SSI data goes and get the cut-off details from the core system owner.

She confirmed it, adding: "and show me what happens when the tool is wrong."

### Live-notes sheet

```
FACTS     Four-eyes required on every outbound counterparty message (S, policy)
          No autonomous writes to Settlement Core; named approver per instruction (S, policy)
          Data must stay in the approved AWS region; SSI data is confidential (S, classification policy)
          2 wrong-SSI/wrong-detail messages sent last quarter (S, incident log)
          ~2 days of compliance time per incident (S)
          ~30 outbound messages manually sampled per month (S)
ASSUMED   8-year retention for communications (S but unsure → treat as A, confirm)
          Today's "reply-all OK" approval counts as four-eyes (A, ask if it would pass audit)
UNKNOWN   Settlement Core cut-off and response times → core system owner
          Retention period for drafts the tool produces but nobody sends → records management
          Whether model prompts/outputs count as "communications" for retention → compliance + legal
          What counts as "explainable enough" for an approved proposal → compliance
QUOTES    "Nothing I say today is a sign-off."
          "A reply-all saying OK, which is a terrible audit trail."
          "If I get that trail, a draft-and-approve flow is easier to sign off than what we have today."
          "Show me what happens when the tool is wrong."
PEOPLE    Farah Iqbal (compliance); NEW: records management; legal (retention of AI outputs);
          core system owner (batch cut-off); Vikram Rao (InfoSec, also named by ops lead)
```

---

## Cross-interview synthesis (input to Lab 4)

### Success words heard (keep for Increment 1.4)

| Stakeholder | Words | Candidate metric (to make measurable in 1.4) | Family |
|-------------|-------|----------------------------------------------|--------|
| Sponsor | "fewer fails" | % of breaks open after T+2: 6% → ? | Outcome |
| Sponsor | "cheaper per break" | Cost per break: ₹440 (S, contents unknown) → ? | Outcome |
| Sponsor / Ops lead | "time back", "less chasing" | Mean hands-on minutes per break: 22 → 11 (net of review time) | Operations |
| Ops lead | "juniors stop escalating SOP questions" | Escalation rate: 35% → ? | Operations |
| Ops lead | "emails I'd sign myself" | Reviewer rubric score on drafts; % approved without edit | Quality |
| Compliance | "zero messages sent without approval" | Unapproved outbound messages or writes = 0 (hard gate) | Guardrail |
| Compliance | "fewer wrong-SSI incidents, not more" | Wrong-detail messages sent per quarter: 2 → ≤ 2 | Guardrail |
| Compliance | "I can rebuild why we sent it" | % of sent messages with complete audit record = 100% | Guardrail |

### Where the stakeholders agree, and where they don't

- **Agree:** a human stays on every outbound message. The sponsor accepts it, the ops lead insists on it, and compliance requires it. "Full automation" isn't a requirement; what they need is less time spent per break.
- **Conflict on cost:** sponsor ₹440 per break (S, finance) vs ₹264 of labour per break (A, from ops lead's ₹12 per minute). Find out what is inside the ₹440 before building the ROI model (1.6).
- **Conflict on routine:** the sponsor thinks "most breaks follow the SOP"; the ops lead says two SSI SOP versions disagree. A poisoned or outdated SOP is a real risk (see the threat seeds in the project brief).
- **Conflict on the 55%:** the ops lead says about 55% of breaks are SSI or allocation (S), but the client's break-type shares give 28% + 20% = 48% (S, ops dashboard). Either the tags overlap or one figure is stale. Resolve this in U1 before sizing coverage.
- **Adoption risk:** the ops lead fears a headcount play. The value story should be about capacity and fails, not FTE.

### Break types tagged with evidence (seed for the Increment 1.2 "is it an agent?" screen)

> First pass from Day 2, kept for history. The screen that meets Increment 1.2 is
> [`pain-point-screen.md`](pain-point-screen.md): one tag per pain point, process pain points included.

| Break type | Share | Evidence from interviews | First tag | Agent candidate? |
|------------|-------|--------------------------|-----------|------------------|
| SSI mismatch | 28% | Ops lead: "check a reference record, then email"; compliance: four-eyes on the email | Workflow + LLM draft, human approval | Partly (draft only) |
| Missing or wrong allocation | 20% | Ops lead: "Pure rules. The engine just waits for us" | **Rule** | **No** |
| Price or quantity mismatch | 17% | Comparison is deterministic; analyst needs an explanation | Rule + LLM explanation | No |
| Unmatched confirmation | 15% | Repetitive chasing (ops lead) | RPA / workflow chase | **No** |
| Corporate-action impact | 9% | Ops lead: "You have to read the notice properly" | RAG-heavy, possibly agent | Yes, with approval |
| Insufficient securities | 11% | Ops lead: "a funding or borrow decision with treasury" | Deterministic alert, human decision | **No** |

At least two types (allocation, insufficient securities) are rejected as agent candidates, as Lab 4 requires.

### Systems inventory (from the interviews)

| System | What it holds | Owner | Access | Sensitivity |
|--------|---------------|-------|--------|-------------|
| Trade capture | Booked trades | Unknown → ask sponsor | Read-only (mock REST) | Internal |
| SSI database | Standing instructions | Reference-data team | Read-only (mock REST) | **Confidential** |
| Shared mailbox / confirmation platform | Confirmations, PDFs, emails | Ops lead (mailbox) | Files in S3 (mock) | Confidential, contains personal data |
| Ops wiki | 40+ SOPs, two conflicting SSI versions | Unknown → ops wiki owner | Documents in S3 | Internal |
| Settlement Core (legacy) | Final settlement instructions | Core system owner | **No API**: batch file in, response file out | Confidential |
| Allocation engine | Block allocations | Unknown → ask ops lead | Unknown | Internal |

### Open unknowns and owners

| # | Unknown | Ask | By |
|---|---------|-----|----|
| U1 | Share of "routine" breaks (verify the 55% vs 48%) | Ops lead: ticket-tag export | Day 3 |
| U2 | What is inside the ₹440 per break | Finance business partner | Day 3 |
| U3 | How the 22 minutes is timestamped | Ops lead / ticketing tool owner | Day 3 |
| U4 | Settlement Core cut-off and response times | Core system owner | Day 4 |
| U5 | What InfoSec needs to see | Vikram Rao (InfoSec) | Day 4 |
| U6 | Retention rules for AI drafts and prompts | Records management + legal | Sprint 3 |
| U7 | Which SSI SOP version is current | Ops wiki owner | Sprint 2 (before RAG) |

### New stakeholders for the stakeholder map (Increment 1.1 update)

> ✅ Folded into [`stakeholder-map.md`](stakeholder-map.md) v1 by the Client Lead (M1), Day 5.

- Finance business partner: owns the cost-per-break figure. Influence medium, interest medium.
- Vikram Rao, InfoSec: sceptic and gatekeeper. Influence high.
- Reference-data team: owns SSI fixes.
- Records management and legal: retention of AI outputs.
- Ops wiki owner and allocation engine owner: names unknown.
