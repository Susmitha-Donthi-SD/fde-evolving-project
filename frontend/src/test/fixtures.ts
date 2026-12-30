import type { AgentRun, TradeBreak } from '../api/types'

export const sampleBreak: TradeBreak = {
  break_id: 'BRK-0001',
  trade_id: 'TRD-10001',
  counterparty_id: 'CP-ALPHA',
  description: 'SSI mismatch on custodian BIC',
  source: 'break_file',
  status: 'new',
  created_at: '2026-12-30T00:00:00Z',
}

export const awaitingRun: AgentRun = {
  trade_break: sampleBreak,
  status: 'awaiting_approval',
  steps: 5,
  triage: {
    break_type: 'ssi_mismatch',
    severity: 'medium',
    missing_fields: [],
    next_step: 'retrieve_sop',
    confidence: 0.75,
  },
  citations: [],
  proposal: {
    kind: 'email_counterparty',
    summary: 'Contact CP-ALPHA about ssi_mismatch',
    draft_message: 'Dear counterparty, ...',
    citations: [{ document: 'sop-ssi-mismatch.md', section: 'Resolution' }],
  },
  flags: [],
  log: [],
}
