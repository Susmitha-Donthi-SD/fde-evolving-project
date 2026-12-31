# Role log: Sprint 1, Client Lead, Susmitha Donthi (M1)

> Team member **M1 · Susmitha Donthi** · Sprint 1 role **1 · Client Lead** (business
> hat: owns the client relationship, value and the story). Team of 8; Sprint 2–4 roles are to
> be allocated (root README). Rule: nobody holds the same role twice.

## Client Lead deliverables, Sprint 1 (brief §3, "Who owns what")

| Brief item | Increment | Where it is | Status |
|------------|-----------|-------------|--------|
| **Stakeholder map** | 1.1 | [`docs/01-discovery/stakeholder-map.md`](../01-discovery/stakeholder-map.md) | ✅ v1: 14 stakeholders (champion S1, sceptic S2, gatekeepers S3 and S4); influence and interest grid; influence paths; interview plan per person |
| **Lead discovery interviews** | 1.3 | Notes: [`docs/01-discovery/README.md`](../01-discovery/README.md) · programme, U1–U8 tracker and round 2 plans: [`docs/01-discovery/interview-programme.md`](../01-discovery/interview-programme.md) | ✅ Round 1: 3 interviews led, all playbacks confirmed · ⏳ Round 2: 6 sessions planned |
| **Problem statement** | 1.5 | [`docs/02-value/README.md`](../02-value/README.md), "The one-page statement" and "Problem statement v1.1" | ✅ Confirmed by the sponsor role-player, 2026-12-30, with 2 changes · ⏳ v1.1 changes P1–P6 to read on Day 6 |
| **ROI model v1** | 1.6 | [`docs/02-value/README.md`](../02-value/README.md), "ROI model v1" and "ROI model v1.1" | ✅ v1 with explicit assumptions and a sensitivity line · ✅ v1.1 with run cost from the Day 4 cost model and an ROI cross-check by option |
| Also: value narrative, success criteria (shared) | 1.4, 1.6 | `docs/02-value/README.md` | ✅ C7 target proposed (≤ ₹8 all-in per in-scope break) · ✅ C8 accuracy criterion proposed |
| Also: pain-point screen (drafted from the interviews) | 1.2 | [`docs/01-discovery/pain-point-screen.md`](../01-discovery/pain-point-screen.md) | ✅ 16 pain points, one tag each; 14 rejected as agent candidates · for review by the AI Builder and Solution Architect |
| Also: problem statement pointer | 1.5 | [`docs/01-discovery/problem-statement.md`](../01-discovery/problem-statement.md) | ✅ Summary + links; the source of truth stays in 02-value |
| Also: **10-minute executive readout deck** | 1.9 | [`docs/sprint-1-readout/readout-deck.md`](../sprint-1-readout/readout-deck.md) | ✅ 12 slides + backup, timed to 10 min, with speaker notes |

**Owned:**
- Stakeholder map v1.
- Leading the round 1 discovery interviews: sponsor, ops lead, compliance.
- The U1–U8 unknowns tracker.
- The one-page problem statement and its client confirmation.
- The value narrative.
- ROI model v1 and v1.1.

**Decided (and why):**
1. **Pilot slice = SSI mismatch + price/quantity mismatch (45% of volume).** They follow the
   same records-compare-cite-draft path. The other four types are a rule, a treasury decision,
   a chase, or senior judgement.
2. **"Full automation" stays scope out, but the reframe is kept.** The sponsor said "I don't
   care who presses the button" if time halves and fails drop. Four-eyes is policy (compliance).
3. **"Not a headcount project" is written into SCOPE OUT.** The ops lead's adoption condition;
   capacity, not FTE, is the benefit.
4. **C1 is measured net of review time, with a week-0 re-baseline.** Review is never free, and
   the 22 minutes is desk-wide and unverified.
5. **The ROI base uses the lower ₹12 minute (HR), not finance's ₹440 ÷ 22 = ₹20.** It stays
   conservative until U2 is answered.
6. **v1.1 changes are proposals, not edits, to the confirmed statement.** The client confirmed
   the Day 3 text, so changes go back to the sponsor (P1–P6) before they are applied.
7. **WE WILL stays solution-free.** Option B is recommended in 03-options, not in the statement.

**Merged:**
Commits went straight to `main`, with no PRs.
- `18e2c8d` Synthetic data and Problem Statement
- `e36f549` Process Map Updates
- `7d95516` Value narrative & ROI model
- _(Day 5 Client Lead updates: stakeholder map, interview programme, problem statement v1.1, ROI v1.1, this log. PR link to add.)_

**Would change:**
- Raise **one PR per increment, reviewed by a different role**, as the repo conventions require, instead of committing straight to `main`.
- Build the stakeholder map on **Day 1**, as the brief schedules, not after the interviews. The interview plan would then have come from the map.
- Chase U1–U3 on Day 3 as planned. Five unknowns are now overdue, and the ROI still rests on said figures.
- Get the first InfoSec contact (Vikram Rao) in round 1. A gatekeeper we haven't met is the biggest adoption risk.

## Handover note for the next owner (Sprint 2 Client Lead, to be allocated; half page)

- **Open issues:**
  - **Overdue unknowns:** U1 (in-scope share), U2 (₹440 contents), U3 (timestamps), U4 (core cut-off), U5 (InfoSec) and U8 (system as maker). Round 2 plans are ready in `interview-programme.md` §4. **Vikram Rao (InfoSec) has never been interviewed**; start there.
  - Problem statement changes **P1–P6** are waiting for the sponsor's confirmation at the Day 6 readout.
  - The **₹12M build** in the ROI is still the deck placeholder; Platform and DevOps owes the estimate.
- **Decisions made and why:** see "Decided" above. The most important: humans approve every message (policy); headcount is out of scope; C1 is net of review time; the ROI uses the conservative ₹12 minute.
- **What to watch:**
  - **Coverage** is the ROI's biggest lever: 40% coverage means about 19 months' payback, 80% about 9. 52% of in-scope pack breaks carry an email, so messy chains are the risk.
  - The **in-scope escalation rate** (29.6% on the pack against 35% desk-wide) may re-base C3.
  - Sprint 2 Client Lead items: **acceptance behaviours with Ops** (start from Anita's "emails I'd sign myself" and the C5 rubric), the **golden Q&A v0 with the SME** (senior analysts, S7), and the **client check-in demo** (show the wrong cases, as Farah asked).
