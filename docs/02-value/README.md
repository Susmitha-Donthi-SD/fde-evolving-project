# 02 · Value: problem statement (Increment 1.5)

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

## Pilot slice (one line for the root README, Lab 4)

> SSI mismatch and price or quantity mismatch breaks, for one day-shift analyst team:
> read-only lookups and cited SOPs, a proposed resolution and a draft message that an
> analyst approves before anything is sent; no writes to Settlement Core. Statement
> confirmed 2026-12-30.

## Next in this folder (Increment 1.6)

- As-is map: five steps in three swimlanes (analyst, checker, counterparty), with time, waits and handoffs marked, each with a source.
- To-be map for the option we lean towards, showing where the analyst approves.
- Value narrative (today → cost → change → proof → ask) and ROI model v1 with a sensitivity line on coverage.
