# Sprint 1 readout (Increment 1.9)

| | |
|-|-|
| **Owner** | **M1 · Client Lead, Sprint 1 · Susmitha Donthi** |
| **Deck** | [`readout-deck.md`](readout-deck.md): 12 slides timed to 10:00, plus 4 backup slides. Each slide's speaker notes give its time, its presenter and the script |
| **Audience** | Rohan Mehta (sponsor role-player); Anita Desai and Farah Iqbal observing |

## Presenters and timing

| Slides | Presenter | Time |
|--------|-----------|------|
| 1–4 · Answer, what we heard, who we listened to, the problem | Susmitha Donthi (Client Lead) | 3:20 |
| 5 · How we'll measure | Mohan Nediyam (Trust and Eval) | 0:50 |
| 6 · What changes for the analyst | Susmitha Donthi | 0:50 |
| 7 · Not every break needs AI | Pranav Achrekar (AI Builder) | 0:40 |
| 8 · Options compared | Solution Architect (to be allocated; Client Lead covers if still open) | 1:20 |
| 9 · Cost | Mohit Gupta (Platform and DevOps) | 0:40 |
| 10 · Value | Susmitha Donthi | 1:00 |
| 11 · Risks and when we'd choose differently | Mohan Nediyam | 0:40 |
| 12 · The ask | Susmitha Donthi | 0:40 |
| **Total** | | **10:00** |

## Files

| File | What | How it was made |
|------|------|-----------------|
| `readout-deck.md` | **Source of truth.** Edit this one | Marp Markdown |
| `readout-deck.html` | Full-fidelity slides in a browser: open it and use the arrow keys (`F` for full screen, `P` for presenter view with notes) | `npx @marp-team/marp-cli … --html` |
| `readout-deck.pptx` | **Editable PowerPoint**: native text boxes and tables, speaker notes in the presenter notes; 17 slides (12 + backup) | Built from the Markdown with `python-pptx`, because SageMaker Studio has no browser for Marp's own PPTX export. Styling is simpler than the HTML; check the layout in PowerPoint before presenting |

If you edit the Markdown, regenerate both files, or edit the PPTX directly and accept that it
drifts from the source.

## Render to slides

The deck is [Marp](https://marp.app/) Markdown. Preview it in VS Code with the "Marp for VS Code"
extension, or render it from the repo root on a machine with Chrome, Edge or Firefox installed:

```bash
npx @marp-team/marp-cli docs/sprint-1-readout/readout-deck.md --pptx   # PowerPoint
npx @marp-team/marp-cli docs/sprint-1-readout/readout-deck.md --pdf    # PDF (needs Chrome or Chromium)
```

## Where the numbers come from

| Slide | Source |
|-------|--------|
| 2–4 | [`../01-discovery/README.md`](../01-discovery/README.md), [`../01-discovery/stakeholder-map.md`](../01-discovery/stakeholder-map.md), [`../02-value/README.md`](../02-value/README.md) (problem statement) |
| 5 | `02-value` success criteria sheet (C1–C8) |
| 6 | `02-value` as-is and to-be maps |
| 7 | [`../01-discovery/pain-point-screen.md`](../01-discovery/pain-point-screen.md), [`../03-options/README.md`](../03-options/README.md) placements |
| 8, Backup 2 | `03-options` §12–17 (weights, scores, recommendation) |
| 9 | `03-options` §6–8 (tokens, AWS services, all-in) |
| 10, Backup 1 | `02-value` ROI v1.1 |
| Backup 3 | [`../01-discovery/interview-programme.md`](../01-discovery/interview-programme.md) |
