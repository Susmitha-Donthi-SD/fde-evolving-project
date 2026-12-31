---
marp: true
theme: default
paginate: true
size: 16:9
header: 'Settlement Desk Copilot · Sprint 1 readout · SYNTHETIC role-play'
footer: 'Northbridge Securities (fictional) · Sprint 1 review, Day 6'
style: |
  section { font-size: 22px; }
  h1 { font-size: 38px; color: #1f3a5f; }
  h2 { font-size: 30px; color: #1f3a5f; }
  table { font-size: 18px; }
  .answer { background: #eef4fb; border-left: 6px solid #1f3a5f; padding: 10px 16px; }
  .small { font-size: 16px; color: #555; }
---

<!--
DECK OWNER: M1 · Client Lead, Sprint 1 · Susmitha Donthi (Increment 1.9, sprint review).
Audience: Rohan Mehta (sponsor, role-played), with Anita Desai (ops lead) and Farah Iqbal (compliance) observing.
Total: 10:00. Each slide's notes give its time, its presenter and the script.
Render: npx @marp-team/marp-cli docs/sprint-1-readout/readout-deck.md --pptx   (or --pdf / --html)
Sources: every number traces to docs/01-discovery, docs/02-value or docs/03-options.
-->

# Settlement Desk Copilot: Sprint 1 readout

<div class="answer">

**Our answer:** run a **6-week pilot** of a **fixed, step-by-step assistant** for **SSI and price/quantity breaks**, where **an analyst approves every message**.
It pays back in **about 12 months** at scale, adds **no new risk**, and costs about **₹58K to run** for the pilot.

</div>

**Today we ask you for:** a pilot budget cap, the cost-per-break target, and three answers we need from your team.

<p class="small">Team: Susmitha Donthi (Client Lead) · Pranav Achrekar (AI Builder) · Mohit Gupta (Platform and DevOps) · Mohan Nediyam (Trust and Eval) · Vijay Ingawale · Shivendra Mishra · Prabhat Chaurasiya · Amar Singh</p>

<!--
0:40 · Susmitha (Client Lead)
Lead with the answer. A sponsor who waits for it stops listening.
"Rohan, the short version first: we recommend a six-week pilot on SSI and price mismatches, almost half your volume. The analyst approves every message, so there's no new risk. At scale it pays back in about a year. We'll show you why, what it costs, and what would change our mind. And we have three things to ask you."
-->

---

## What we heard: your numbers, in your words

| | Today | Source |
|-|-------|--------|
| Breaks a day | **~1,200**, up to ~1,800 at peak | Ops dashboard; you |
| Hands-on time per break | **~22 min**; "most of it is chasing and looking things up, not deciding" | Ticket timestamps; Anita |
| Still open after T+2 | **~6%**: penalties, funding cost, "a client on the phone" | Ageing report; you |
| Escalated | **~35%**, about half over "which SOP applies?" | Ticket tags; Anita |
| Wrong-detail messages sent | **2 last quarter**, ~2 compliance days each | Incident log; Farah |
| The squeeze | A shorter settlement cycle means "half the time to fix the same errors"; **no new headcount** | You |

> "If handling time halves and fails go down, I don't care who presses the button." (Rohan)

<!--
1:00 · Susmitha
Play back their words; no new information. Note that 22 minutes is said, not measured. We re-baseline it in week 0.
Point at the quote: this is the reframe that made the approval step acceptable.
-->

---

## Who we listened to

| Who | Stance | What they need to say yes |
|-----|--------|---------------------------|
| **Rohan Mehta**, sponsor | Champion | A per-break cost, payback, C1–C4 |
| **Anita Desai**, ops lead | Cautious | "Not a headcount project"; emails she would sign; analysts in control |
| **Farah Iqbal**, compliance | Gatekeeper | Two names on every message; a trail she can rebuild |
| **Vikram Rao**, InfoSec | Gatekeeper, **not yet met** | Unknown. Meeting requested via Anita |
| Finance, core system, wiki, records and legal | Keep satisfied | One specific answer each (U2, U4, U6, U7) |

14 stakeholders mapped · 3 interviews led · 6 follow-ups planned

<!--
0:40 · Susmitha
Say plainly that InfoSec is the gap: "We haven't met Vikram yet. That's our first follow-up, and Anita has offered the introduction."
Detail: docs/01-discovery/stakeholder-map.md
-->

---

## The problem we will solve, and what we won't

**We will:** for each in-scope break, put **the records, the cited SOP, a proposed fix and a draft message** in one view. **The analyst approves, edits or rejects every message**, and every decision is recorded: who approved, what was sent, which sources were used.

| In scope | Out of scope |
|----------|--------------|
| SSI mismatch (28%) + price/quantity mismatch (17%), **~45% of volume** | **Sending anything without analyst approval** |
| Read-only lookups: trade capture, SSI database, confirmations, SOPs | **Any write to Settlement Core** |
| One day-shift team, ~8 analysts | Changing SSI reference data |
| | The other four break types |
| | **Headcount reduction.** Success is capacity and fewer fails |

<p class="small">Confirmed by you on Day 3 (2026-12-30), with 2 changes. Six small additions (P1–P6) for your confirmation today.</p>

<!--
1:00 · Susmitha
Stress the scope-out lines Anita and Farah care about. They are watching.
Ask for confirmation of P1–P6 at the end (slide 12), not now.
-->

---

## How we will know it worked

| # | Measure | Today | Target |
|---|---------|-------|--------|
| C1 | Minutes per in-scope break, **net of review time** | 22 | **≤ 11** |
| C2 | In-scope breaks open after T+2 | 6% | **≤ 3%** |
| C3 | In-scope escalations | 35%* | **≤ 25%** |
| **C4** | **Messages or writes without a recorded approval** | No measure | **0, always: one breach stops the pilot** |
| C5 | Drafts approved without material edit | n/a | ≥ 70% |
| C6 | Wrong-detail messages | 2 a quarter | No increase |
| C7 | Run cost per in-scope break *(new)* | n/a | **≤ ₹8 all-in** |
| C8 | Right break type and right SOP cited *(new)* | n/a | **≥ 90%** before the pilot |

**Stop rule:** C1 not better than 18 min after two weeks, or any C4 breach → stop and review.
<p class="small">* Re-baselined to the in-scope rate in week 0; our synthetic data suggests nearer 30%.</p>

<!--
0:50 · Mohan Nediyam (Trust and Eval)
"C4 is checked every day, on every message, not as a sample. Farah, that's your gate."
Point out that C7 and C8 are new and need confirming today.
-->

---

## What changes for the analyst

| Step | Today | In the pilot |
|------|-------|--------------|
| 1 · Read the ticket | Opens 4 systems | **One view**: the case pack is assembled for them |
| 2 · Check records | ~11 min: trade capture, the mailbox "mess", the SSI database | Pulled and compared automatically; mismatches highlighted |
| 3 · Read the SOP | ~4 min; two versions disagree | The **cited section** is shown with the proposal |
| 4 · Draft + checker | ~6 min; approval is a reply-all "OK" | A draft is ready: **✅ approve / ✏️ edit / ❌ reject**, recorded with sources |
| 5 · Resolve or escalate | ~35% escalate | The analyst decides; an escalation carries the case pack |
| Unsure, unknown or suspicious | n/a | **Goes to today's manual path, unchanged** |

**About 22 → 9 min on a covered break.** At 60% coverage the average is **14.2 min**: coverage is the lever.

<!--
0:50 · Susmitha
Two points: a person approves at every step that reaches a counterparty, and nothing is written to Settlement Core.
Be honest that 14.2 misses the 11-minute target at 60% coverage. Reaching it needs about 85% coverage. The pilot measures this.
-->

---

## Not every break needs AI

| Break type | Share | What actually solves it |
|------------|-------|-------------------------|
| Allocation · insufficient securities | **31%** | **No AI.** A rule in the allocation engine; a treasury decision |
| Unmatched confirmation | 15% | A timed chase with templates, **no model needed** |
| **SSI · price/quantity** | **45%** | **A fixed step-by-step flow**: the model only classifies and drafts; the analyst approves |
| Corporate actions | 9% | Find and cite the right clause; the seniors keep the judgement |
| Needs a free-roaming "agent" | **0%** | **None of the six** |

> A third of your breaks need no model at all, and none needs an agent. "Full automation" isn't the fastest way to fewer fails.

<!--
0:40 · Pranav Achrekar (AI Builder)
This answers "why not full automation?" with evidence rather than opinion.
16 pain points screened; 14 rejected as agent candidates (docs/01-discovery/pain-point-screen.md).
-->

---

## Three options, scored on five criteria

| Option | Fit | Cost | Feasibility | Adoption | Security | **Total** |
|--------|-----|------|-------------|----------|----------|-----------|
| A · Search the SOPs and get cited answers | 2 | 5 | 5 | 3 | 5 | 3.80 |
| **B · Fixed workflow, analyst approves** | **4** | **4** | **4** | **4** | **4** | **4.00** |
| C · Agent that chooses its own steps | 4 | 1 | 3 | 3 | 2 | 2.80 |
| *Weights (agreed base)* | *30* | *15* | *20* | *15* | *20* | |

**Does the answer survive other weights?**
- **B leads** with your weights (fit 40, cost 25), Anita's (adoption 40) and the base.
- **A edges ahead** if security dominates (Farah's weights: 4.10 against 4.00, a tie; InfoSec: a guess).
- **C is last** under every weighting.

**But A cuts only the ~4-minute SOP step**, so it would trip our own stop rule in week two.

<!--
1:20 · Solution Architect (to be allocated; Susmitha presents if the role is still open)
Say the uncomfortable part out loud: with security-heavy weights, A wins on paper. The Day 5 rule says to name it.
Then the counter-evidence: A can't move C1, and B contains A's search as its first building block.
Weights were locked before scoring. Detail: docs/03-options/README.md §12–16.
-->

---

## What it costs to run

| Per month, all-in (model usage + AWS services) | A | **B** | C |
|-----------------------------------------------|---|-------|---|
| Model usage (tokens) | $762 | **$346** | $1,744 |
| AWS services (search index, network, security, logging) | $517 | **$504** | $510 |
| **Total** | $1,279 | **$850** | $2,254 |
| **Per in-scope break** | ₹6.02 | **₹5.56** | ₹12.82 |

- **Pilot, 6 weeks:** about **₹58K** all-in (about **₹18K** with a cheaper search index).
- The run cost is **under 5%** of the ₹264 of analyst time in each break, so payback depends on **coverage**, not on the AWS bill.

<p class="small">AWS list prices for us-east-1, ₹83 = $1. The approved-region price is to confirm (Mumbai adds ~$37 a month).</p>

<!--
0:40 · Mohit Gupta (Platform and DevOps)
The biggest single lever is the search-index choice: $350 a month against under $1.
Budget alarm proposed at 1.5× the base. Detail: docs/03-options/README.md §6–8, 10.
-->

---

## The value

| Base case (slice: 540 in-scope breaks a day) | |
|----------------------------------------------|-|
| Time saved | 7.8 min per break → **~70 analyst-hours a day** released |
| Value of that time (at ₹12 a minute) | **₹12.64M a year** |
| Run cost, all-in | ₹0.78M a year |
| Build (assumed) | ₹12M, one-time |
| **Payback** | **~12 months** |

| If… | Payback |
|-----|---------|
| Coverage is only 40% | ~19 months |
| Coverage reaches 80% | **~9 months** |
| Finance's ₹440 means a ₹20 minute | **~7 months** |

**Time is not cash:** it absorbs the shorter settlement cycle and moves analysts onto the hard breaks. **Not headcount.** Fewer fails would add to this, but we haven't counted them.

<!--
1:00 · Susmitha
"Coverage moves the answer most. That's exactly what the pilot measures."
The case is conservative: the HR ₹12 minute, capacity only, no loss avoided counted. Detail: docs/02-value/README.md, ROI v1.1.
-->

---

## Risks, and when we would choose differently

| Risk | How we check it |
|------|-----------------|
| Coverage below 60% on messy email chains | Spike on 10 more breaks, then the golden set |
| Drafts that "write like a robot" | Anita's team co-writes the rubric; 30 drafts scored |
| Text injected through counterparty email | Injection tests + content filters; **InfoSec review** |
| Search-index and network costs above the model costs | Choose the index; agree the private-network rule with compliance |

**We would choose differently if:**
- **A priority changes:** security or cost outweighs fit → start with **A** (cited answers only).
- **A fact changes:** the search-only demo saves more than the SOP step → **A**.
- **A constraint changes:** messy breaks stall coverage **and** InfoSec accepts an agent → **C**, for the leftovers only.

<!--
0:40 · Mohan Nediyam (Trust and Eval)
Three conditions, one of each kind, as the Day 5 rule requires.
-->

---

## What we are asking for today

1. **Approve a 6-week pilot** for one day-shift team (~8 analysts, ~72 in-scope breaks a day).
2. **Set a budget cap** for the pilot and **confirm C7**: run cost ≤ ₹8 per in-scope break.
3. **Confirm the six additions** to the problem statement (P1–P6), including **C8 accuracy ≥ 90%**.
4. **Three answers from your team:**
   - **Farah:** can "the system" be the maker, with the analyst as checker? (U8)
   - **Anita:** last month's ticket-tag export (U1) and how handling time is stamped (U3)
   - **Finance:** what is inside the ₹440 per break (U2)
5. **An introduction to Vikram Rao (InfoSec)** before Sprint 2 builds anything.

<div class="answer">Next: Sprint 2 builds the cited-answer search and the approval flow on synthetic data, then demos 10 real-looking breaks to Anita, including the wrong cases Farah asked to see.</div>

<!--
0:40 · Susmitha
Stop talking after the ask. Let Rohan answer.
-->

---

<!-- _paginate: false -->

# Backup slides

<p class="small">For questions only, not presented.</p>

---

## Backup 1 · Payback sensitivity (ROI v1.1)

| Case | Avg min | Net a year | Payback |
|------|---------|------------|---------|
| **Base** (60% coverage, 9 min, ₹12/min, ₹12M build) | 14.2 | ₹11.86M | 12.1 mo |
| Coverage 40% | 16.8 | ₹7.65M | 18.8 mo |
| Coverage 80% | 11.6 | ₹16.07M | 9.0 mo |
| Coverage 85% (meets C1) | 11.0 | ₹17.12M | 8.4 mo |
| Covered break takes 12 min | 16.0 | ₹8.94M | 16.1 mo |
| ₹20 per minute | 14.2 | ₹20.28M | 7.1 mo |
| Build ₹16M | 14.2 | ₹11.86M | 16.2 mo |
| Run cost doubles | 14.2 | ₹11.08M | 13.0 mo |
| **Downside:** 40% coverage, 12 min | 18.0 | ₹5.70M | 25.3 mo |
| **Upside:** 80%, 6 min, ₹20/min | 9.2 | ₹33.78M | 4.3 mo |

<p class="small">Source: docs/02-value/README.md, ROI v1.1.</p>

---

## Backup 2 · Weights by stakeholder

| Weight set (fit, cost, feasibility, adoption, security) | A | B | C | Leader |
|---------------------------------------------------------|---|---|---|--------|
| Agreed base (30, 15, 20, 15, 20) | 3.80 | **4.00** | 2.80 | B |
| Sponsor (40, 25, 10, 10, 15) | 3.60 | **4.00** | 2.75 | B |
| Ops lead (25, 5, 15, 40, 15) | 3.45 | **4.00** | 3.00 | B |
| Compliance (20, 5, 15, 15, 45) | **4.10** | 4.00 | 2.65 | A, tie |
| InfoSec, guess (10, 5, 25, 10, 50) | **4.50** | 4.00 | 2.50 | A |
| Cost-heavy (10, 40, 20, 15, 15) | **4.40** | 4.00 | 2.15 | A |

<p class="small">The weights are drafts from the interviews, for each stakeholder to confirm. Source: docs/03-options/README.md §12–15.</p>

---

## Backup 3 · What we still don't know

| # | Unknown | Who | Status |
|---|---------|-----|--------|
| U1 | In-scope share: 55% or 48%? | Anita | Overdue |
| U2 | What is inside ₹440 | Finance | Overdue |
| U3 | How the 22 minutes is stamped | Anita | Overdue |
| U4 | Settlement Core cut-off | Core owner | Overdue |
| U5 | What InfoSec needs to see | Vikram Rao | Overdue: not yet met |
| U6 | Retention of AI drafts | Records and legal | Sprint 3 |
| U7 | Which SSI SOP is current | Wiki owner | Before Sprint 2 search |
| U8 | System as maker? | Farah | Overdue |

<p class="small">Round 2 interview plans: docs/01-discovery/interview-programme.md.</p>

---

## Backup 4 · Likely questions

| Question | Short answer |
|----------|--------------|
| "Why not all six break types?" | 31% need no AI, and the slice proves the change on 45% of volume with the same records and approval step |
| "Why not full automation?" | Four-eyes is policy. And you said handling time and fails matter more than who presses the button |
| "Is 22 → 11 realistic?" | Only at ~85% coverage. At 60% it's 14.2 min. The pilot measures coverage first |
| "What if the tool is wrong?" | Low confidence, unknown types and suspicious emails go to today's manual path. The analyst approves everything; one unapproved message stops the pilot |
| "Does data leave the region?" | It must not: that is a constraint in the problem statement. Today's prototype runs only on synthetic data and uses a US cross-region model profile; we switch to an in-region endpoint before any real data (open item O1, with InfoSec and compliance). Account numbers are masked in all logs |
| "Is this about cutting the team?" | No. It is written into scope out. Success is capacity and fewer fails |
