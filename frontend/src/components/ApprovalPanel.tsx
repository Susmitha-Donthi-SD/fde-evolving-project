import { useState } from 'react'
import type { AgentRun, Approval, ApprovalDecision } from '../api/types'

interface Props {
  run: AgentRun
  reviewer: string
  onDecision: (approval: Approval) => void
}

/**
 * Human-in-the-loop control: nothing goes to a counterparty without an analyst decision
 * (compliance four-eyes requirement).
 */
export function ApprovalPanel({ run, reviewer, onDecision }: Props) {
  const [draft, setDraft] = useState(run.proposal?.draft_message ?? '')

  if (run.status === 'escalated') {
    return (
      <section className="panel escalated" role="alert">
        <h2>Escalated to a senior analyst</h2>
        <p>Flags: {run.flags.length ? run.flags.join(', ') : 'low confidence'}</p>
      </section>
    )
  }

  if (!run.proposal) {
    return <section className="panel">Status: {run.status}</section>
  }

  const decide = (decision: ApprovalDecision) => {
    const edited = decision === 'approve' && draft !== run.proposal?.draft_message
    onDecision({
      decision: edited ? 'edit' : decision,
      reviewer,
      ...(edited ? { edited_message: draft } : {}),
    })
  }

  const awaiting = run.status === 'awaiting_approval'

  return (
    <section className="panel">
      <h2>{run.proposal.summary}</h2>
      {run.triage && (
        <p>
          Type: <strong>{run.triage.break_type}</strong> · confidence{' '}
          {Math.round(run.triage.confidence * 100)}%
        </p>
      )}

      <label htmlFor="draft">Draft message</label>
      <textarea
        id="draft"
        rows={8}
        value={draft}
        disabled={!awaiting}
        onChange={(e) => setDraft(e.target.value)}
      />

      <h3>Sources</h3>
      <ul>
        {run.proposal.citations.map((c) => (
          <li key={`${c.document}#${c.section}`}>
            {c.document} — {c.section}
          </li>
        ))}
      </ul>

      {awaiting ? (
        <div className="actions">
          <button onClick={() => decide('approve')}>Approve</button>
          <button className="secondary" onClick={() => decide('reject')}>
            Reject
          </button>
        </div>
      ) : (
        <p>Status: {run.status}</p>
      )}
    </section>
  )
}
