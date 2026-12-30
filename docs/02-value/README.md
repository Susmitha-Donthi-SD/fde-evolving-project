# 02 · Value: problem statement, process maps, value narrative and ROI (Increments 1.5, 1.6)

> **SYNTHETIC.** Built from the role-played Day 2 interviews in
> [`../01-discovery/README.md`](../01-discovery/README.md). Northbridge Securities and every
> person, number and quote here are invented. No real client data.

Every number carries a source marker: **(S)** said, **(M)** measured, **(A)** assumed.
Nothing below is **(M)** yet. Every baseline is still a figure we were told and must check.

---

## The one-page statement

```
FOR          Settlement analysts at Northbridge Securities: about 60 analysts across two
             shifts (S, ops lead), handling about 1,200 breaks a day (S, ops dashboard),
             rising to about 1,800 on peak days (S, sponsor).

WHO NEED     to clear each break before it ages into a settlement fail, by finding the
             right records and SOP, agreeing the fix, and getting a correct, approved
             message to the counterparty.

TODAY        each break takes about 22 minutes of hands-on time (S, ticket timestamps,
             method unverified). Most of it goes on finding records and chasing, not on
             deciding (S, ops lead: 6 of ~25 min finding one confirmation PDF).
             About 35% are escalated (S, ticket tags), half of them over which SOP applies
             (A, ops lead's impression). Two SSI SOP versions disagree (S, ops lead).
             Four-eyes approval is a reply-all "OK" (S, compliance).

CAUSING      about 6% of breaks still open after T+2 (S, ageing report), which turn into
             fails: penalties, funding cost and client complaints. 2 wrong-detail messages
             sent to counterparties last quarter (S, incident log), each taking ~2 days of
             compliance time (S). Cost per break about ₹440 all-in (S, finance; contents
             unknown). The shorter settlement cycle leaves about half the time to fix the
             same errors (S, sponsor), with no new headcount this year (S, sponsor).

WE WILL      give the analyst, for each in-scope break, the relevant records and the cited
             SOP section in one place, a proposed resolution and a draft counterparty
             message. The analyst approves, edits or rejects every message before it is
             sent, and each decision is recorded with who approved it, what was sent and
             which sources were used.

SCOPE IN     Break types: SSI mismatch (28%) and price or quantity mismatch (17%), so about
               45% of volume (S, ops dashboard shares).
             Actions: read records, cite SOPs, propose a resolution, draft a message for
               analyst approval. Nothing is sent without that approval.
             Systems: read-only lookups in trade capture and the SSI database; confirmations
               from the shared mailbox; SOPs from the ops wiki.
             Users: one analyst team on the day shift, about 8 analysts (A, to agree with
               the ops lead).

SCOPE OUT    Sending any message without analyst approval ("full automation" / auto-send).
             Any write to Settlement Core, including batch-file instructions.
             Changing SSI reference data. The reference-data team keeps owning SSI fixes.
             The other four break types: allocations (a rule in the allocation engine),
               insufficient securities (a treasury decision), unmatched confirmations (a
               chase workflow), corporate actions (senior judgement; revisit after the pilot).
             Headcount reduction. Success is capacity and fewer fails, not fewer people.
             Any change on the counterparty side.

ASSUMING     22 min is the true hands-on time      → check U3: how tickets are timestamped
             The in-scope share is ~45%            → check U1: ticket-tag export (the ops
                                                     lead's 55% vs the shares' 48%)
             The SSI database is the golden record → check with reference data (bad
                                                     records found ~2 a week, S)
             One SSI SOP version can be named as current → check U7 with the ops wiki owner
             Analysts will trust the proposals     → test in the Sprint 2 demo (10 breaks,
                                                     ops lead watching)
             ₹440 is the right cost baseline       → check U2: what finance put inside it

WITHIN       Four-eyes on every outbound counterparty message (S, compliance policy).
             No autonomous writes to Settlement Core; every instruction has a named
               approver (S, compliance policy). Settlement Core has no API: batch file in,
               response file out (S, systems inventory).
             Data stays in the approved AWS region; SSI data is confidential; account
               numbers never appear in logs or analytics (S, data classification policy).
             Counterparty emails are untrusted input and contain personal data under the
               DPDP Act (S, compliance).
             No new headcount this year (S, sponsor).

MEASURED     (from the success criteria sheet below)
             C1  Mean hands-on minutes per in-scope break: 22 → 11, net of review time
             C2  In-scope breaks open after T+2: 6% → 3%
             C3  Escalation rate on in-scope breaks: 35% → 25%
             C4  Unapproved outbound messages or writes: 0, always (hard gate)

CONFIRMED    Rohan Mehta, Head of Settlement Operations (client role-player), Day 3,
             2026-12-30: confirmed with two changes (see the confirmation record below).
```

---

## Success criteria sheet (Increment 1.4, feeds MEASURED)

Each criterion has all six parts, and each baseline is marked by source. In the deck's
four-family terms, C1 and C3 are operations metrics, C2 and C7 outcomes, C5 quality, and
C4 and C6 guardrails.

| ID | Metric (what is counted, unit) | Baseline (and how found) | Target | Method (how, how often) | Owner | Date |
|----|--------------------------------|--------------------------|--------|-------------------------|-------|------|
| C1 | Mean hands-on minutes per in-scope break, **net of review time** | 22 min (S, desk-wide ticket timestamps, unverified). Re-baseline in-scope types in week 0 (**guess** until then) | ≤ 11 min | Timed weekly sample of 50 in-scope breaks plus ticket timestamps, using the same method before and during the pilot | Anita Desai, ops lead | End of pilot; reviewed weekly |
| C2 | % of in-scope breaks still open after T+2 | 6% (S, desk-wide ageing report). In-scope split unknown (**guess**) | ≤ 3% | Daily ageing report filtered to the two in-scope types | Rohan Mehta, sponsor | End of pilot + 4 weeks (fails lag); reviewed weekly |
| C3 | % of in-scope breaks escalated to a senior or compliance | 35% (S, ticket tags, desk-wide) | ≤ 25% (A, to agree with the ops lead) | Ticket tags, weekly | Anita Desai, ops lead | End of pilot; reviewed weekly |
| C4 | Outbound messages or writes with no recorded analyst approval | No system measure today: approval is a reply-all "OK" (S, compliance) | **0, always.** One breach stops the pilot | Daily reconciliation of every sent message against its approval record (100%, not a sample) | Farah Iqbal, compliance | Every day of the pilot |
| C5 | % of drafts approved without material edit, scored against a reviewer rubric | None, new measure (**guess**) | ≥ 70% (A) | Rubric scoring of approved and edited drafts, weekly sample of 30 | Builders, with the ops lead | From Sprint 2 demo; reviewed weekly |
| C6 | Wrong-detail messages sent to counterparties | 2 last quarter (S, incident log, desk-wide) | No increase, pro rata for the pilot team | Incident log, monthly | Farah Iqbal, compliance | End of pilot |
| C7 | Cost per in-scope break, ₹ | ₹440 (S, finance, contents unknown; labour alone ≈ ₹264, A) | **Open:** set once the cost model exists (1.7) and U2 is answered | Finance method, monthly | Rohan Mehta, sponsor | Target set Day 4 |

**Stop rule:** if C1 is not better than 18 minutes after two weekly iterations, or C4 is
breached even once, stop and review with the sponsor and compliance before going on.

**Why net, not gross (C1):** review time is never free. If 60% of breaks get a proposal that
takes 9 minutes to review and 40% stay manual at 22 minutes, the average is 14.2 minutes.
That saves 7.8 minutes, but misses the 11-minute target. Coverage is the lever to watch.

**Sanity check on the baseline:** 1,200 breaks × 22 min = 26,400 min ≈ 440 analyst-hours a
day, which works out to about 7.3 hours each across 60 analysts (A). So the 22-minute figure
is plausible but still unverified.

---

## Client confirmation record (Lab 2, synthetic role-play)

**Read to:** Rohan Mehta (sponsor) in two minutes, followed by three minutes of questions.
Anita Desai and Farah Iqbal observed.

| # | Question or challenge from the client | Our answer (explained, not defended) | Change? |
|---|----------------------------------------|---------------------------------------|---------|
| 1 | "Why not all six break types? I asked for full automation." | Two types cover about 45% of volume, use the same records and the same draft-and-approve step, and prove the change before it scales. Allocations and insufficient securities are better served by a rule and a treasury decision. "Full automation" is out because four-eyes is policy, and he told us handling time and fails matter more than who presses the button. | No |
| 2 | "Twenty-two to eleven: is that every break or just these two?" | Only the in-scope breaks, measured net of review time, with a week-0 re-baseline because the 22 is desk-wide and unverified. | **Yes:** C1 now says "in-scope" and "net of review time" explicitly |
| 3 | (Ops lead) "Write the headcount point down." | Added to SCOPE OUT: headcount reduction is not a goal; success is capacity and fewer fails. | **Yes:** added to SCOPE OUT |
| 4 | (Compliance) "Is approval measured, or just promised?" | C4 is a daily 100% reconciliation, and one breach stops the pilot. | No |
| 5 | "What will the pilot cost?" | Not in the statement: the cost model is Day 4 (1.7), and C7's target is set from it. | No (C7 stays open) |

**Outcome: confirmed with changes** (2 changes, both applied above). The cost target stays
open until Day 4.

---

## Done-when checks (Lab 1)

| Check | Status |
|-------|--------|
| No solution named in WE WILL (no model, tool, agent or vendor) | ✅ It says what changes for the analyst, not how |
| Every number has a source marker (S / M / A) | ✅ Nothing is (M) yet; week 0 must turn C1–C3 baselines into measured values |
| Scope out is stated plainly | ✅ Six items, including auto-send, writes to the core and headcount |
| Assumptions and constraints are listed separately | ✅ Each assumption has a check and an owner (U1–U7 from discovery) |
| Measures include unapproved writes at zero | ✅ C4 hard gate |
| Three or four measures taken from the criteria sheet | ✅ C1–C4 |
| Confirmed by the client role-player, with date | ✅ 2026-12-30, confirmed with changes |

### Weak → strong, applied to our own lines

| Weak (draft 1) | Why it failed | What we wrote instead |
|----------------|---------------|-----------------------|
| "Build an agent to automate SSI breaks" | Names a solution; no approval | "A proposed resolution and a draft message … the analyst approves, edits or rejects every message" |
| "Make break handling faster" | No baseline | C1: 22 → 11 min, in-scope, net of review time |
| "Reduce settlement risk" | Which risk? | C2: in-scope breaks open after T+2, 6% → 3%; C6: no increase in wrong-detail messages |
| "Scope: the copilot" | No scope line | Two named break types, read-only lookups, drafts an analyst approves; writes to the core out |

---

## Process maps (Increment 1.6, Try it 1)

Following slide 32:
1. Draw the five as-is steps in three swimlanes.
2. Mark time, waits and handoffs.
3. Add a source to each mark.
4. Pick the option we lean towards.
5. Redraw with the change, showing each approval.

**Done when:** every as-is step has a source, and the to-be map shows where a person approves.

The as-is map is drawn from the ops lead's walk-through of a real SSI break (yesterday,
14:10), plus desk-wide figures. It is the **SSI mismatch** path. Price or quantity
mismatches follow the same five steps, with the confirmation compared against the booked
trade instead of the SSI record.

### As-is map: handling an in-scope break today

**Swimlanes:** Analyst (maker) · Checker (second analyst, four-eyes) · Counterparty.
Systems the analyst opens are named inside each step.

```mermaid
flowchart LR
  subgraph CP["Counterparty"]
    C1["Receives email"]
    C2["Replies<br/>⏳ ~2.5 h later, after chasing"]
  end
  subgraph CK["Checker (second analyst)"]
    K1["Checks draft<br/>approves by reply-all 'OK'"]
  end
  subgraph AN["Analyst (maker)"]
    A1["1 · Break flagged<br/>reads ticket · 1 min"]
    A2["2 · Check records<br/>trade capture 2 min<br/>find PDF in mailbox 6 min 🔥<br/>compare SSI 3 min"]
    A3["3 · Read the SOP<br/>ops wiki · 4 min<br/>2 versions disagree 🔥"]
    A4["4 · Draft email<br/>+ wait for checker · 6 min"]
    A5["5 · Resolve or escalate<br/>close ticket 3 min<br/>~35% escalate 🔥"]
  end
  A1 --> A2 --> A3 --> A4
  A4 -- "handoff" --> K1
  K1 -- "handoff" --> C1
  C1 --> C2
  C2 -- "handoff" --> A5
  A2 -. "bad SSI record ~2/week<br/>⏳ ~1 day" .-> RD["Reference-data team"]
  A5 -. "escalation" .-> SN["Senior analyst / compliance"]
```

🔥 = where time or errors pile up · ⏳ = wait · dashed line = handoff out of the team

#### Marks: time, waits and handoffs, with sources

| Step | What the analyst does (their words) | Time / wait / handoff | Source |
|------|--------------------------------------|-----------------------|--------|
| 1 · Break flagged | Ticket opens from the break file; analyst "reads the description" | ~1,200 breaks a day, ~1,800 peak (S) · **1 min** hands-on (S) · queue wait before pickup: unknown | Ops dashboard; sponsor; ops lead walk-through |
| 2 · Check records | Pulls ISIN, quantity and settlement date from trade capture; opens the SSI database; hunts for the confirmation PDF in the shared mailbox; compares custodian, BIC and account | Trade capture **2 min** (S) · finding the PDF **6 min** (S), "the mailbox is the real system of record and it's a mess" · comparing **~3 min** (A, the rest of her 25 min) · **handoff:** bad SSI record → reference-data team, ~2 a week, **~1 day wait** (S) | Ops lead walk-through; systems inventory |
| 3 · Read the SOP | Looks up the SSI SOP on the ops wiki | **4 min** (S) · 40+ SOP pages (S) · "two versions and they disagree on when to call versus email" (S) | Ops lead; project brief baseline |
| 4 · Email the counterparty | Drafts the email; a colleague checks it; sent from the shared mailbox | **6 min** including waiting for the checker (S) · **handoff:** analyst → checker → counterparty · checker approval is "a reply-all saying OK" (S) · the last wrong-SSI incident came from a checker who didn't open the SSI database (S) · **wait:** reply at 16:40 for a 14:10 break, **~2.5 h elapsed** (S), with further chasing time not counted | Ops lead walk-through; compliance |
| 5 · Resolve or escalate | Applies the fix, closes the ticket, or escalates | Closing **~3 min** (A) · **~35% escalated** (S), about half on "which SOP applies" (A) · **handoff:** senior or compliance · **~6% still open after T+2** (S) | Ticket tags; ops lead; ageing report |
| **Total** | | **~25 min hands-on** for this break (S, her estimate), against the **22 min** desk average (S, ticket timestamps, unverified) · steps 2–3 are **~15 of 25 min** spent finding and reading, not deciding | |

**What the map shows**
- The analyst's real order is records before SOP. The deck's generic map has the SOP first. We drew the order she actually works in.
- Most of the hands-on time is *gathering* (steps 2–3, ~15 min). Deciding and writing take ~6 min.
- There are three handoffs: checker, counterparty and reference data. The counterparty wait (~2.5 h) is the longest clock, but it isn't hands-on time.
- The four-eyes check exists, but it leaves no evidence of what the checker looked at.

### Option we lean towards: B, a deterministic workflow

| Option | Fit for the pilot slice |
|--------|-------------------------|
| A. Knowledge-base copilot | Cuts step 3 only (~4 min). Records hunting, the biggest cost, stays manual. |
| **B. Deterministic workflow** ✅ | Both in-scope types follow the same fixed steps: look up records, compare, cite the SOP, draft. The language model is used only to classify and draft. It is predictable and auditable, which suits compliance's audit-trail ask. |
| C. Agent with approval gate | More flexible than this slice needs; adds cost, control and security burden for two well-defined break types. Revisit for corporate actions. |

This is a *lean*, not a decision. Day 5 (Increment 1.8) compares all three on fit, cost,
feasibility, adoption and security.

### To-be map: Option B, person kept at every approval

**Swimlanes:**
- System (new): assembles the case and drafts.
- Analyst: decides and approves.
- Counterparty: unchanged.

The **checker lane** stays unless compliance confirms the system can be the "maker" (see U8 below).

```mermaid
flowchart LR
  subgraph SY["System (new)"]
    S1["1 · Break flagged<br/>case pack assembled:<br/>trade + SSI + matched confirmation<br/>+ cited SOP section"]
    S2["2 · Classify + compare<br/>propose resolution<br/>draft message with sources"]
    S3["Exception route<br/>low confidence · unknown type ·<br/>suspicious email text"]
    S4["Send from shared mailbox<br/>log: who approved, what was sent,<br/>sources, timestamps"]
  end
  subgraph AN["Analyst"]
    A1["3 · Review case pack + draft<br/>✅ APPROVE / ✏️ EDIT / ❌ REJECT<br/>~9 min incl. closing (A)"]
    A2["Manual path<br/>today's steps 2–5"]
    A3["5 · Resolve or escalate<br/>escalation carries the case pack"]
  end
  subgraph CP["Counterparty"]
    C1["Receives email · replies<br/>⏳ unchanged"]
  end
  S1 --> S2
  S2 -- "confident" --> A1
  S2 -- "not confident" --> S3 --> A2
  A1 -- "approved / edited" --> S4 --> C1
  A1 -- "rejected" --> A2
  C1 --> A3
```

Nothing reaches the counterparty without the ✅ step, and nothing is written to Settlement
Core: that stays out of scope.

#### What changes, and what does not

| As-is step | To-be | Who | Changes? |
|------------|-------|-----|----------|
| 1 · Break flagged, read ticket | Case pack assembled automatically | System | Yes. Analyst opens one view, not four systems. |
| 2 · Check records (~11 min) | Records pulled and compared automatically; mismatching fields highlighted | System; analyst verifies in step 3 | Yes. The biggest saving. |
| 3 · Read the SOP (~4 min) | The cited SOP section is shown with the proposal | System; analyst reads the cited section only | Yes. Depends on one current SSI SOP version (U7). |
| 4 · Draft + checker (~6 min) | Draft is ready; the analyst **approves, edits or rejects**, and the record shows what they saw | **Analyst approves** | Yes. Four-eyes is kept and now leaves evidence. |
| Counterparty reply | Same mailbox, same wait | Counterparty | **No.** Chasing is out of scope for the pilot. |
| 5 · Resolve or escalate | Analyst decides; an escalation arrives with the case pack attached | **Analyst** | Partly. Escalations should drop, since "which SOP?" is answered with a citation. |
| Bad SSI record → reference data | Same handoff, flagged in the case pack | Reference-data team | **No.** SSI fixes stay with reference data. |
| Low confidence, unknown type, suspicious email | Routed to the manual path, unchanged from today | Analyst | **No**, by design: a safe fallback. |

**Where a person approves (done-when check):**
1. ✅ The analyst approves, edits or rejects every draft before sending (step 3).
2. ✅ The analyst decides every resolution and escalation (step 5).
3. ✅ Exceptions go to the existing manual path, with today's four-eyes check.
4. ✅ No step writes to Settlement Core.

### The gap: feeds the value narrative and ROI model v1

| | As-is (this break) | To-be (covered break) | Source |
|-|--------------------|-----------------------|--------|
| Hands-on minutes | ~25 (S) · desk average 22 (S) | ~9, including review and close (A, from the Day 2 worked example; measure in the Sprint 2 demo) | Ops lead; Day 2 deck |
| Systems opened by the analyst | 4: trade capture, SSI database, mailbox, wiki (S) | 1 view (A) | Walk-through |
| Handoffs inside the team | Analyst → checker (S) | None if U8 is confirmed; otherwise unchanged | Compliance |
| Evidence of what the approver saw | None, reply-all "OK" (S) | Every approval logged with sources (target, C4) | Compliance |
| Coverage | n/a | Share of in-scope breaks that get a proposal: **unknown**. 60% is the Day 2 example (A) | Sensitivity input for ROI |

**Net, not gross:** the desk-wide in-scope average depends on coverage. At 60% coverage it
is 0.6 × 9 + 0.4 × 22 = **14.2 min**, which misses the 11-minute target (C1). Coverage is the
lever, and it goes first in ROI model v1's sensitivity line.

**What must be built (from the gap):**
1. Case-pack assembly with read-only lookups: trade capture and the SSI database.
2. Confirmation matching from the shared mailbox.
3. SOP retrieval that cites the document and section.
4. Classification, comparison and draft generation, with confidence-based routing.
5. An approve / edit / reject step that records approver, text, sources and timestamps.
6. Send via the existing shared mailbox. Outbound only, after approval.

**New unknown from mapping**

| # | Unknown | Ask | By |
|---|---------|-----|----|
| U8 | Does compliance accept "the system" as maker and the analyst as checker, which removes the second-analyst handoff, or must a second person still check? | Farah Iqbal, compliance | Day 4 |

---

## Pilot slice (one line for the root README, Lab 4)

> SSI mismatch and price or quantity mismatch breaks, for one day-shift analyst team:
> read-only lookups and cited SOPs, a proposed resolution and a draft message that an
> analyst approves before anything is sent; no writes to Settlement Core. Statement
> confirmed 2026-12-30.

## Value narrative (Increment 1.6)

Lead with the client's own numbers, in plain words, on one page, in one minute. No model
or tool names.

```
TODAY     About 1,200 breaks a day, at about 22 minutes each (S). About 45% are SSI or
          price/quantity mismatches (S). On those, analysts spend roughly 15 of every 25
          minutes finding records and the right SOP, not deciding (S, ops lead).

COST      That is about 440 analyst-hours a day (A, 1,200 × 22 min). About 6% of breaks
          are still open after T+2 and turn into fails: penalties, funding cost and a
          client on the phone (S). Two wrong-detail messages reached counterparties last
          quarter (S). The shorter settlement cycle halves the time to fix the same errors,
          with no new headcount this year (S).

CHANGE    For SSI and price/quantity breaks, the analyst opens one view: the records, the
          cited SOP section, a proposed fix and a draft message. The analyst approves,
          edits or rejects every message before it is sent, and every approval is
          recorded. Nothing is written to Settlement Core. Analysts stay in control.

PROOF     C1  Minutes per in-scope break: 22 → 11, net of review time
          C2  In-scope breaks open after T+2: 6% → 3%
          C3  Escalations: 35% → 25%
          C4  Unapproved messages or writes: zero, checked every day

ASK       A 6-week pilot (A) for one day-shift team: about 8 analysts and about 72
          in-scope breaks a day (A). Budget cap set from the Day 4 cost model; ROI v1
          assumes ₹12M to build (A). Plus three answers: compliance on "system as maker"
          (U8), the ticket-tag export (U1) and what is inside finance's ₹440 (U2).
```

**The one-minute version (to say aloud to the sponsor):**

> Your desk handles about twelve hundred breaks a day at twenty-two minutes each, and six
> in every hundred are still open after T+2, which is where the penalties and the client
> calls come from. On the SSI and price mismatches, almost half your volume, analysts spend
> most of their time finding records and the right SOP, not deciding. We'll put the records,
> the cited SOP and a draft message in front of the analyst, who approves every message
> before it goes out, so there is no new risk and a better audit trail than today. We'll
> prove it on one team for six weeks against four numbers: minutes per break, breaks past
> T+2, escalations, and zero unapproved messages. We're asking for the pilot, and for
> compliance's answer on who counts as the maker.

**Outputs vs outcomes (sponsors fund outcomes):**

| Output we build | Outcome the sponsor funds | Measure |
|-----------------|---------------------------|---------|
| Case pack and proposals | Faster resolution | C1 minutes per break |
| Cited SOP sections | Fewer escalations | C3 escalation rate |
| Approved drafts sent sooner | Fewer fails | C2 open after T+2 |
| Recorded approval step | No unsafe messages or writes | C4 = 0 |

---

## ROI model v1 (Increment 1.6)

This model is built at **slice scale**: the two in-scope break types, desk-wide, after the
pilot proves them. The pilot itself is the proof, not the payback (see "What the pilot
itself returns" below).

### Inputs (every input has a source)

| Input | Value | Source | Confidence |
|-------|-------|--------|------------|
| In-scope breaks per day | 540 = 1,200 × 45% | S: ops dashboard volume and break-type shares (U1 checks the share) | Said |
| Working days per year | 250 | A: Day 3 deck convention | Assumed |
| Baseline hands-on minutes | 22 | S: ticket timestamps, method unverified (U3) | Said |
| Minutes for a covered break (review, approve, close) | 9 | A: Day 2 worked example; measure in the Sprint 2 demo | Assumed |
| Coverage (share of in-scope breaks given a proposal) | 60% | A: Day 2 worked example | **Assumed: shakiest input** |
| Loaded cost per analyst minute | ₹12 | S: ops lead, "the figure HR uses" | Said |
| Run cost per in-scope break | ₹5 | A: Day 3 deck example; replaced by the token and cost model (1.7) | Assumed |
| One-time build | ₹12M | A: Day 3 deck example; replaced by the Day 4 estimate | Assumed |

### Base case

```
SAVED        coverage × (baseline − covered) = 0.6 × (22 − 9) = 7.8 min per in-scope break
             → in-scope average 14.2 min (target C1 is 11: not met at 60% coverage)
BENEFIT      7.8 min × 540 × 250 × ₹12           = ₹12.64M a year   (capacity released)
RUN COST     ₹5 × 540 × 250                        = ₹0.68M a year
BUILD        one-time                               = ₹12.0M (assumed)
NET          12.64 − 0.68                           = ₹11.96M a year
PAYBACK      12.0 / 11.96                           = 1.0 year, about 12 months
ROI YEAR 1   (11.96 − 12.0) / 12.0                  = −0.3%, roughly breakeven
```

**Read this honestly.** At the client's own ₹12 per minute and 60% coverage, the slice pays
back in about a year. That is less attractive than the deck's all-breaks example, because
the slice is 45% of volume and the minute is cheaper. Whether to scale depends on the
coverage and review time the pilot actually measures, and the model says so.

### Sensitivity: vary the shakiest inputs and see what moves

| Case (one input changed from base) | Avg min per in-scope break | Net per year | Payback | ROI year 1 |
|------------------------------------|----------------------------|--------------|---------|------------|
| **Base** (60% coverage, 9 min, ₹12/min, ₹12M build) | 14.2 | ₹11.96M | 12.0 mo | −0.3% |
| Coverage 40% | 16.8 | ₹7.75M | 18.6 mo | −35% |
| Coverage 80% | 11.6 | ₹16.17M | 8.9 mo | +35% |
| Coverage 85% (**the coverage that meets C1's 11 min**) | 11.0 | ₹17.14M | 8.4 mo | +43% |
| Covered break takes 12 min, not 9 | 16.0 | ₹9.04M | 15.9 mo | −25% |
| Covered break takes 6 min, not 9 | 12.4 | ₹14.88M | 9.7 mo | +24% |
| ₹20 per minute (finance's ₹440 ÷ 22 min) | 14.2 | ₹20.39M | 7.1 mo | +70% |
| Build ₹8M | 14.2 | ₹11.96M | 8.0 mo | +50% |
| Build ₹16M | 14.2 | ₹11.96M | 16.1 mo | −25% |
| Run cost ₹10 per break | 14.2 | ₹11.29M | 12.8 mo | −6% |
| **Downside:** 40% coverage and 12 min | 18.0 | ₹5.80M | 24.8 mo | −52% |
| **Upside:** 80% coverage, 6 min and ₹20/min | 9.2 | ₹33.88M | 4.2 mo | +182% |

**Sensitivity line (for the readout):** coverage moves the answer most. At 40% coverage
payback stretches to about 19 months; at 80% it falls to about 9. Meeting C1's 11-minute
target needs about 85% coverage at 9 minutes per covered break, or a faster review.

**Which minute is right?** ₹440 ÷ 22 min is exactly ₹20 per minute. Finance's "all-in"
figure may simply be a fully loaded ₹20 minute, against HR's ₹12. If U2 confirms it, the
base case moves from 12 months' payback to about 7. Until then the model uses the lower,
said figure.

### Three kinds of benefit

| Kind | In this model | Notes |
|------|---------------|-------|
| **Capacity released** | ₹12.64M a year (base) = **~70 analyst-hours a day**, roughly 9–10 analysts' worth of time (A) | **Time is not cash.** It is worth money only if used: to absorb the shorter settlement cycle and move analysts onto the hard breaks. Not headcount reduction (SCOPE OUT). |
| **Cash saved** | **₹0 counted** | Would come from overtime or contractor hours that stop. None were reported in the interviews, so ask finance. |
| **Loss avoided** | **Not counted** in the base case | If C2 halves in-scope aged breaks (6% → 3%), that is ~16 fewer aged breaks a day (A). Each ₹1,000 of penalty plus funding cost per aged break adds ~₹4.05M a year. The sponsor said fails "ran into crores last year" (S) but gave no per-fail figure, so ask finance. Fewer wrong-detail incidents (2 a quarter, ~2 compliance days each, S) is a further small, uncounted benefit. |

So the base case is **conservative**: it counts only capacity, at the lower minute rate.

### What the pilot itself returns

| | 6-week pilot (~30 working days, one team, ~72 in-scope breaks a day, A) |
|-|---------------------------------------------------------------------------|
| Capacity released | 7.8 min × 72 × 30 × ₹12 ≈ **₹0.20M** |
| Run cost | ₹5 × 72 × 30 ≈ **₹0.01M** |
| What it buys | **Measured** values for coverage, minutes per covered break and C1–C4, which turn the three shakiest inputs from (A) into (M) |

The pilot does not pay for itself, and it isn't meant to. It replaces assumptions with
measurements before anyone commits to the scale-up.

### Confidence

| Number | Status | What would make it measured |
|--------|--------|-----------------------------|
| 1,200 breaks a day; 45% in scope | Said | Ticket-tag export (U1) |
| 22 min baseline | Said, method unverified | Week-0 timed sample of 50 (C1) and the timestamp method (U3) |
| ₹12 per minute | Said (HR) | Finance breakdown of ₹440 (U2) |
| 60% coverage; 9 min per covered break | Assumed | Sprint 2 demo on 10 breaks, then pilot weeks 1–2 |
| ₹5 run cost; ₹12M build | Assumed (deck examples) | Token and cost model (1.7) and the AWS Pricing Calculator, Day 4 |
| Loss avoided per aged break | Unknown | Finance: penalties and funding cost per fail, last 12 months |

**Bottom line:** no ROI input is measured yet. Four are said, five are assumed (two of them
deck placeholders) and one is unknown. The case for the *pilot* is strong: it is cheap,
safe and measured. The case for *scaling* gets decided by the pilot's own coverage and
review-time numbers.

---

## Next in this folder

- Replace the ₹5 run cost and ₹12M build with the Day 4 token and cost model (1.7); recompute payback.
- Re-run the sensitivity table once U1 (volume share), U2 (₹ per minute) and U8 (maker/checker) are answered.
- Carry the narrative and the sensitivity line into the Day 5 options matrix (1.8) and the sprint review readout (1.9).
