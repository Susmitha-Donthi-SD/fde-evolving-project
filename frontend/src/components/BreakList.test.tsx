import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { describe, expect, it, vi } from 'vitest'
import { sampleBreak } from '../test/fixtures'
import { BreakList } from './BreakList'

describe('BreakList', () => {
  it('shows an empty state', () => {
    render(<BreakList breaks={[]} onSelect={vi.fn()} />)
    expect(screen.getByText(/no open breaks/i)).toBeInTheDocument()
  })

  it('renders breaks and reports the clicked one', async () => {
    const onSelect = vi.fn()
    render(<BreakList breaks={[sampleBreak]} onSelect={onSelect} />)

    await userEvent.click(screen.getByText('BRK-0001'))

    expect(onSelect).toHaveBeenCalledWith('BRK-0001')
  })
})
