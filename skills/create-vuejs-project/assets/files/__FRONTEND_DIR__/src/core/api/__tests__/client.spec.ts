import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

import { get, post } from '@/core/api/client'
import { ApiError } from '@/core/api/errors'
import { configureSession } from '@/core/api/session'

function jsonResponse(status: number, body?: unknown): Response {
  return new Response(body === undefined ? null : JSON.stringify(body), { status })
}

describe('api client', () => {
  const fetchMock = vi.fn<typeof fetch>()
  let token = 'old'
  const refresh = vi.fn<() => Promise<boolean>>()
  const onExpired = vi.fn<() => void>()

  beforeEach(() => {
    token = 'old'
    vi.stubGlobal('fetch', fetchMock)
    configureSession({ getAccessToken: () => token, refresh, onExpired })
  })

  afterEach(() => {
    vi.unstubAllGlobals()
    vi.resetAllMocks()
  })

  it('sends the bearer token and parses the JSON body', async () => {
    fetchMock.mockResolvedValueOnce(jsonResponse(200, { ok: true }))

    await expect(get<{ ok: boolean }>('/health')).resolves.toEqual({ ok: true })

    const headers = fetchMock.mock.calls[0]![1]!.headers as Headers
    expect(headers.get('Authorization')).toBe('Bearer old')
  })

  it('renews the token once on a 401 and retries the request', async () => {
    refresh.mockImplementation(async () => {
      token = 'new'
      return true
    })
    fetchMock
      .mockResolvedValueOnce(jsonResponse(401, { code: 'http_401', message: 'expired' }))
      .mockResolvedValueOnce(jsonResponse(200, { id: 1 }))

    await expect(post('/invoices', { a: 1 })).resolves.toEqual({ id: 1 })

    expect(refresh).toHaveBeenCalledTimes(1)
    const retryHeaders = fetchMock.mock.calls[1]![1]!.headers as Headers
    expect(retryHeaders.get('Authorization')).toBe('Bearer new')
  })

  it('shares one refresh between parallel 401s', async () => {
    refresh.mockResolvedValue(true)
    fetchMock.mockImplementation(async () =>
      fetchMock.mock.calls.length <= 2
        ? jsonResponse(401, { code: 'http_401', message: 'expired' })
        : jsonResponse(200, {}),
    )

    await Promise.all([get('/a'), get('/b')])

    expect(refresh).toHaveBeenCalledTimes(1)
  })

  it('ends the session and throws ApiError when the refresh fails', async () => {
    refresh.mockResolvedValue(false)
    fetchMock.mockResolvedValue(jsonResponse(401, { code: 'http_401', message: 'expired' }))

    await expect(get('/accounts/me')).rejects.toMatchObject({ status: 401, code: 'http_401' })
    expect(onExpired).toHaveBeenCalledTimes(1)
  })

  it('does not try to renew on skipRefresh and throws the backend message', async () => {
    fetchMock.mockResolvedValueOnce(jsonResponse(401, { code: 'http_401', message: 'bad token' }))

    const error = await post('/auth/refresh', {}, { skipRefresh: true }).catch((e: unknown) => e)

    expect(error).toBeInstanceOf(ApiError)
    expect((error as ApiError).message).toBe('bad token')
    expect(refresh).not.toHaveBeenCalled()
  })

  it('returns undefined for 204', async () => {
    fetchMock.mockResolvedValueOnce(jsonResponse(204))

    await expect(post<void>('/auth/logout', {})).resolves.toBeUndefined()
  })
})
