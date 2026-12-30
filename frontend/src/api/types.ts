// Mirrors backend models in backend/src/sdc/domain.py and agent/state.py.
// TODO: generate from the FastAPI OpenAPI schema (e.g. openapi-typescript) once it settles.

export type BreakStatus =
  | 'new'
  | 'triaged'
  | 'pending_approval'
  | 'approved'
  | 'rejected'
  | 'escalated'
  | 'resolved'

export type AgentStatus = 'running' | 'awaiting_approval' | 'escalated' | 'done' | 'failed'

export type ApprovalDecision = 'approve' | 'edit' | 'reject'

export interface TradeBreak {
  break_id: string
  trade_id: string
  counterparty_id: string
  description: string
  source: string
  raw_email?: string | null
  status: BreakStatus
  created_at: string
}

export interface TriageResult {
  break_type: string
  severity: 'low' | 'medium' | 'high' | 'critical'
  missing_fields: string[]
  next_step: string
  confidence: number
}

export interface Citation {
  document: string
  section: string
  snippet?: string | null
}

export interface ProposedAction {
  kind: string
  summary: string
  draft_message?: string | null
  citations: Citation[]
}

export interface AgentRun {
  trade_break: TradeBreak
  status: AgentStatus
  steps: number
  triage: TriageResult | null
  citations: Citation[]
  proposal: ProposedAction | null
  flags: string[]
  log: string[]
}

export interface Approval {
  decision: ApprovalDecision
  reviewer: string
  edited_message?: string
  comment?: string
}
