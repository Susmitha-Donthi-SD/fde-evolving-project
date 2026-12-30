import type { AgentRun, Approval, TradeBreak } from './types'

const BASE = import.meta.env.VITE_API_BASE_URL ?? ''

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const resp = await fetch(`${BASE}${path}`, {
    headers: { 'Content-Type': 'application/json' },
    ...init,
  })
  if (!resp.ok) {
    throw new Error(`${init?.method ?? 'GET'} ${path} failed: ${resp.status}`)
  }
  return (await resp.json()) as T
}

export const api = {
  listBreaks: () => request<TradeBreak[]>('/api/breaks'),
  triage: (breakId: string) =>
    request<AgentRun>(`/api/breaks/${breakId}/triage`, { method: 'POST' }),
  submitApproval: (breakId: string, approval: Approval) =>
    request<AgentRun>(`/api/breaks/${breakId}/approval`, {
      method: 'POST',
      body: JSON.stringify(approval),
    }),
}
