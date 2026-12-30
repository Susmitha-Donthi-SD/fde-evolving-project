import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { beforeEach, describe, expect, it, vi } from 'vitest'
import { api } from './api/client'
import App from './App'
import { awaitingRun, sampleBreak } from './test/fixtures'

vi.mock('./api/client', () => ({
  api: { listBreaks: vi.fn(), triage: vi.fn(), submitApproval: vi.fn() },
}))

describe('App', () => {
  beforeEach(() => {
    vi.mocked(api.listBreaks).mockResolvedValue([sampleBreak])
    vi.mocked(api.triage).mockResolvedValue(awaitingRun)
  })

  it('loads breaks, triages the selected one and shows the approval panel', async () => {
    render(<App />)

    await userEvent.click(await screen.findByText('BRK-0001'))
    await userEvent.click(screen.getByRole('button', { name: /triage brk-0001/i }))

    expect(api.triage).toHaveBeenCalledWith('BRK-0001')
    expect(await screen.findByText(/contact cp-alpha/i)).toBeInTheDocument()
  })

  it('shows an error when the API is down', async () => {
    vi.mocked(api.listBreaks).mockRejectedValue(new Error('GET /api/breaks failed: 502'))
    render(<App />)
    expect(await screen.findByRole('alert')).toHaveTextContent('502')
  })
})
