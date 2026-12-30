import { useCallback, useEffect, useState } from 'react'
import { api } from './api/client'
import type { AgentRun, Approval, TradeBreak } from './api/types'
import { ApprovalPanel } from './components/ApprovalPanel'
import { BreakList } from './components/BreakList'
import './App.css'

// TODO(sprint-3): replace with the signed-in analyst from the identity provider.
const REVIEWER = 'analyst-1'

export default function App() {
  const [breaks, setBreaks] = useState<TradeBreak[]>([])
  const [selectedId, setSelectedId] = useState<string>()
  const [run, setRun] = useState<AgentRun>()
  const [error, setError] = useState<string>()
  const [busy, setBusy] = useState(false)

  const refresh = useCallback(() => {
    api.listBreaks().then(setBreaks).catch((e: Error) => setError(e.message))
  }, [])

  useEffect(refresh, [refresh])

  const withBusy = async (fn: () => Promise<void>) => {
    setBusy(true)
    setError(undefined)
    try {
      await fn()
    } catch (e) {
      setError((e as Error).message)
    } finally {
      setBusy(false)
    }
  }

  const triage = () =>
    withBusy(async () => {
      if (!selectedId) return
      setRun(await api.triage(selectedId))
      refresh()
    })

  const decide = (approval: Approval) =>
    withBusy(async () => {
      if (!selectedId) return
      setRun(await api.submitApproval(selectedId, approval))
      refresh()
    })

  return (
    <main>
      <header>
        <h1>Settlement Desk Copilot</h1>
        <p className="subtitle">Northbridge Securities · settlement operations</p>
      </header>

      {error && (
        <p role="alert" className="error">
          {error}
        </p>
      )}

      <BreakList
        breaks={breaks}
        selectedId={selectedId}
        onSelect={(id) => {
          setSelectedId(id)
          setRun(undefined)
        }}
      />

      {selectedId && (
        <div className="toolbar">
          <button onClick={triage} disabled={busy}>
            {busy ? 'Working…' : `Triage ${selectedId}`}
          </button>
        </div>
      )}

      {run && (
        <ApprovalPanel
          key={`${run.trade_break.break_id}-${run.status}`}
          run={run}
          reviewer={REVIEWER}
          onDecision={decide}
        />
      )}
    </main>
  )
}
