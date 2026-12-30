import type { TradeBreak } from '../api/types'

interface Props {
  breaks: TradeBreak[]
  selectedId?: string
  onSelect: (breakId: string) => void
}

export function BreakList({ breaks, selectedId, onSelect }: Props) {
  if (breaks.length === 0) {
    return <p>No open breaks.</p>
  }
  return (
    <table className="break-list">
      <thead>
        <tr>
          <th>Break</th>
          <th>Trade</th>
          <th>Counterparty</th>
          <th>Description</th>
          <th>Status</th>
        </tr>
      </thead>
      <tbody>
        {breaks.map((b) => (
          <tr
            key={b.break_id}
            aria-selected={b.break_id === selectedId}
            onClick={() => onSelect(b.break_id)}
          >
            <td>{b.break_id}</td>
            <td>{b.trade_id}</td>
            <td>{b.counterparty_id}</td>
            <td>{b.description}</td>
            <td>
              <span className={`status status-${b.status}`}>{b.status.replace('_', ' ')}</span>
            </td>
          </tr>
        ))}
      </tbody>
    </table>
  )
}
