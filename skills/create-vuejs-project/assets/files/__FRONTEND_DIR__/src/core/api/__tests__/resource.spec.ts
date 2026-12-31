import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

import { resource } from '@/core/api/resource'
import { env } from '@/core/config/env'

describe('resource', () => {
  const fetchMock = vi.fn<typeof fetch>()
  const things = resource<{ id: number }, { name: string }>('/things')
  const values = { name: 'Cash' }

  beforeEach(() => {
    vi.stubGlobal('fetch', fetchMock)
    fetchMock.mockImplementation(async () => new Response('{}', { status: 200 }))
  })

  afterEach(() => {
    vi.unstubAllGlobals()
    vi.resetAllMocks()
  })

  it.each([
    ['list', () => things.list(), 'GET', '/things', undefined],
    ['create', () => things.create(values), 'POST', '/things', JSON.stringify(values)],
    ['update', () => things.update(3, values), 'PATCH', '/things/3', JSON.stringify(values)],
    ['remove', () => things.remove(3), 'DELETE', '/things/3', undefined],
  ])('sends the %s request', async (_name, call, method, path, body) => {
    await call()

    expect(fetchMock).toHaveBeenCalledWith(`${env.apiBaseUrl}${path}`, expect.objectContaining({ method, body }))
  })
})
