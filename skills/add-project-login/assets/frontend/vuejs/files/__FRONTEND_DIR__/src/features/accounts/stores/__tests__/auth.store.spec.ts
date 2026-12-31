import { createPinia, setActivePinia } from 'pinia'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

import { ApiError } from '@/core/api/errors'
import { accountsApi } from '@/features/accounts/api/accounts.api'
import { authApi } from '@/features/accounts/api/auth.api'
import { useAuthStore } from '@/features/accounts/stores/auth.store'

const rejected = new ApiError(401, { code: 'unauthorized', message: 'Unauthorized.' })

const passingFailures = [
  ['a server error', new ApiError(500, { code: 'http_500', message: 'Server error.' })],
  ['a network error', new TypeError('Failed to fetch')],
] as const

describe('auth store', () => {
  beforeEach(() => {
    localStorage.setItem('__SLUG___access_token', 'access')
    localStorage.setItem('__SLUG___refresh_token', 'refresh')
    setActivePinia(createPinia())
  })

  afterEach(() => {
    localStorage.clear()
    vi.restoreAllMocks()
  })

  it('ends the session when the refresh is rejected', async () => {
    vi.spyOn(authApi, 'refresh').mockRejectedValue(rejected)
    const store = useAuthStore()

    await expect(store.refreshSession()).resolves.toBe(false)
    expect(store.isAuthenticated).toBe(false)
    expect(localStorage.getItem('__SLUG___refresh_token')).toBeNull()
  })

  it.each(passingFailures)('keeps the session when the refresh meets %s', async (_, error) => {
    vi.spyOn(authApi, 'refresh').mockRejectedValue(error)
    const store = useAuthStore()

    await expect(store.refreshSession()).rejects.toBe(error)
    expect(store.isAuthenticated).toBe(true)
    expect(localStorage.getItem('__SLUG___refresh_token')).toBe('refresh')
  })

  it('ends the session when loading the user is rejected', async () => {
    vi.spyOn(accountsApi, 'me').mockRejectedValue(rejected)
    const store = useAuthStore()

    await store.fetchCurrentUser()

    expect(store.isAuthenticated).toBe(false)
    expect(localStorage.getItem('__SLUG___access_token')).toBeNull()
  })

  it.each(passingFailures)('keeps the session when loading the user meets %s', async (_, error) => {
    vi.spyOn(accountsApi, 'me').mockRejectedValue(error)
    const store = useAuthStore()

    await expect(store.fetchCurrentUser()).resolves.toBeUndefined()

    expect(store.isAuthenticated).toBe(true)
    expect(store.user).toBeNull()
  })
})

// Shaped like a real token: the store reads the user id from the middle part.
function token(userId: string, id: string): string {
  return `header.${btoa(JSON.stringify({ sub: userId }))}.${id}`
}

function storeTokens(access: string, refresh: string): void {
  localStorage.setItem('__SLUG___access_token', access)
  localStorage.setItem('__SLUG___refresh_token', refresh)
}

const newPair = { access_token: token('1', 'a3'), refresh_token: token('1', 'r3'), token_type: 'bearer' }

// The store reads the tokens once, so writing to localStorage after it exists acts as a second tab.
describe('auth store with another tab open', () => {
  beforeEach(() => {
    storeTokens(token('1', 'a1'), token('1', 'r1'))
    setActivePinia(createPinia())
  })

  afterEach(() => {
    localStorage.clear()
    vi.restoreAllMocks()
    vi.unstubAllGlobals()
  })

  it('refreshes with the token the other tab saved', async () => {
    const refresh = vi.spyOn(authApi, 'refresh').mockResolvedValue(newPair)
    const store = useAuthStore()
    storeTokens(token('1', 'a2'), token('1', 'r2'))

    await expect(store.refreshSession()).resolves.toBe(true)

    expect(refresh).toHaveBeenCalledExactlyOnceWith(token('1', 'r2'))
    expect(store.refreshToken).toBe(newPair.refresh_token)
  })

  it('logs out the session the other tab renewed', async () => {
    const logout = vi.spyOn(authApi, 'logout').mockResolvedValue()
    const store = useAuthStore()
    storeTokens(token('1', 'a2'), token('1', 'r2'))

    await store.logout()

    expect(logout).toHaveBeenCalledExactlyOnceWith(token('1', 'r2'))
    expect(localStorage.getItem('__SLUG___refresh_token')).toBeNull()
  })

  it('ends here too when the other tab logged out', async () => {
    const refresh = vi.spyOn(authApi, 'refresh')
    const store = useAuthStore()
    localStorage.clear()

    await expect(store.refreshSession()).resolves.toBe(false)

    expect(refresh).not.toHaveBeenCalled()
    expect(store.isAuthenticated).toBe(false)
  })

  it('leaves the tokens of another user alone', async () => {
    const refresh = vi.spyOn(authApi, 'refresh')
    const logout = vi.spyOn(authApi, 'logout')
    const store = useAuthStore()
    storeTokens(token('2', 'a2'), token('2', 'r2'))

    await expect(store.refreshSession()).resolves.toBe(false)
    // The API client ends the session next, and a user can press log out.
    store.clearSession()
    await store.logout()

    expect(refresh).not.toHaveBeenCalled()
    expect(logout).not.toHaveBeenCalled()
    expect(store.isAuthenticated).toBe(false)
    expect(localStorage.getItem('__SLUG___refresh_token')).toBe(token('2', 'r2'))
  })

  it('takes the lock shared by all tabs', async () => {
    const request = vi.fn<(name: string, task: () => Promise<unknown>) => Promise<unknown>>((_, task) => task())
    vi.stubGlobal('navigator', { locks: { request } })
    vi.spyOn(authApi, 'refresh').mockResolvedValue(newPair)

    await useAuthStore().refreshSession()

    expect(request).toHaveBeenCalledExactlyOnceWith('__SLUG___refresh', expect.any(Function))
  })
})
