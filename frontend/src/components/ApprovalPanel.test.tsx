import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { describe, expect, it, vi } from 'vitest'
import { awaitingRun } from '../test/fixtures'
import { ApprovalPanel } from './ApprovalPanel'

describe('ApprovalPanel', () => {
  it('shows the draft and its SOP citations', () => {
    render(<ApprovalPanel run={awaitingRun} reviewer="a1" onDecision={vi.fn()} />)
    expect(screen.getByLabelText(/draft message/i)).toHaveValue('Dear counterparty, ...')
    expect(screen.getByText(/sop-ssi-mismatch.md/)).toBeInTheDocument()
  })

  it('approves an unchanged draft', async () => {
    const onDecision = vi.fn()
    render(<ApprovalPanel run={awaitingRun} reviewer="a1" onDecision={onDecision} />)

    await userEvent.click(screen.getByRole('button', { name: /approve/i }))

    expect(onDecision).toHaveBeenCalledWith({ decision: 'approve', reviewer: 'a1' })
  })

  it('sends an edit decision when the analyst changes the draft', async () => {
    const onDecision = vi.fn()
    render(<ApprovalPanel run={awaitingRun} reviewer="a1" onDecision={onDecision} />)

    const box = screen.getByLabelText(/draft message/i)
    await userEvent.clear(box)
    await userEvent.type(box, 'New text')
    await userEvent.click(screen.getByRole('button', { name: /approve/i }))

    expect(onDecision).toHaveBeenCalledWith({
      decision: 'edit',
      reviewer: 'a1',
      edited_message: 'New text',
    })
  })

  it('shows no action buttons for an escalated run', () => {
    render(
      <ApprovalPanel
        run={{ ...awaitingRun, status: 'escalated', proposal: null, flags: ['possible_prompt_injection'] }}
        reviewer="a1"
        onDecision={vi.fn()}
      />,
    )
    expect(screen.getByRole('alert')).toHaveTextContent(/possible_prompt_injection/)
    expect(screen.queryByRole('button', { name: /approve/i })).not.toBeInTheDocument()
  })
})
