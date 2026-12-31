# 01 · Problem statement (Increment 1.5): pointer and summary

| | |
|-|-|
| **Owner** | **M1 · Client Lead, Sprint 1 · Susmitha Donthi** |
| **Full, confirmed version** | [`../02-value/README.md` → "The one-page statement"](../02-value/README.md#the-one-page-statement) |
| **Success criteria (C1–C8)** | [`../02-value/README.md` → "Success criteria sheet"](../02-value/README.md#success-criteria-sheet-increment-14-feeds-measured) |
| **Confirmed by** | Rohan Mehta, Head of Settlement Operations (client role-player), Day 3, 2026-12-30, with 2 changes applied |
| **Pending** | v1.1 changes P1–P6, to be read to the sponsor at the Day 6 readout ([change record](../02-value/README.md#problem-statement-v11-proposed-changes-pending-re-confirmation-client-lead--day-5)) |

The statement lives in `02-value/` next to the process maps and the ROI model that depend on
it. This page exists so that discovery readers find it from `01-discovery/`. **Edit the
statement in `02-value/README.md` only**, never here, so there is one source of truth.

## Summary (one screen)

| Part | Summary |
|------|---------|
| **For** | About 60 settlement analysts handling about 1,200 breaks a day, about 1,800 at peak (S) |
| **Today** | ~22 min hands-on per break, mostly finding records and SOPs, not deciding; 35% escalated; four-eyes approval is a reply-all "OK" (S) |
| **Causing** | ~6% of breaks open after T+2, which become fails; 2 wrong-detail messages last quarter; half the time to fix errors as settlement cycles shorten; no new headcount (S) |
| **We will** | Give the analyst the records, the cited SOP, a proposed fix and a draft message in one place. The analyst approves, edits or rejects every message, and every decision is recorded |
| **Scope in** | SSI mismatch + price/quantity mismatch (~45% of volume); read-only lookups; drafts that need approval; one day-shift team of ~8 analysts |
| **Scope out** | Auto-send; any write to Settlement Core; changes to SSI reference data; the other four break types; headcount reduction; anything on the counterparty side |
| **Assumptions** | 22 min is true (U3); 45% in scope (U1); the SSI database is the golden record; one SSI SOP can be named current (U7); analysts will trust proposals; ₹440 is the right baseline (U2) |
| **Constraints** | Four-eyes on every outbound message; no autonomous writes to Settlement Core (batch only, no API); data stays in the approved region; SSI data is confidential; emails are untrusted and contain DPDP personal data; no new headcount |
| **Measured** | C1 22 → 11 min (net of review) · C2 6% → 3% open after T+2 · C3 35% → 25% escalations · **C4 unapproved writes = 0, always** · C5 ≥ 70% drafts approved without material edit · C6 no increase in wrong-detail messages · C7 ≤ ₹8 all-in per in-scope break (proposed) · C8 ≥ 90% accuracy on the golden set (proposed) |
