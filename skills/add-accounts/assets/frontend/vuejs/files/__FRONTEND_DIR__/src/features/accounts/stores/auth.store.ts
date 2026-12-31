import { computed, ref } from 'vue'
import { defineStore } from 'pinia'
import { ApiError } from '@/core/api/errors'
import { accountsApi } from '@/features/accounts/api/accounts.api'
import { authApi } from '@/features/accounts/api/auth.api'
import type { LoginRequest, PasswordChangeRequest } from '@/features/accounts/types/auth.types'
import type { UserRead } from '@/features/accounts/types/accounts.types'

const ACCESS_TOKEN_KEY = '__SLUG___access_token'
const REFRESH_TOKEN_KEY = '__SLUG___refresh_token'
const TOKEN_LOCK = '__SLUG___refresh'

// Only a 401 means the server rejected the tokens. Other failures can pass, so the session is kept.
function isRejected(error: unknown): boolean {
  return error instanceof ApiError && error.status === 401
}

// The tabs share one session, so the calls that use its refresh token run one at a time across them.
// Web Locks needs HTTPS or localhost. Without it, only the calls of one tab are serialized.
function withTokenLock<T>(task: () => Promise<T>): Promise<T> {
  return navigator.locks ? navigator.locks.request(TOKEN_LOCK, task) : task()
}

// The `sub` claim of a JWT. The server checks the signature, so here it is only read.
function userIdOf(token: string | null): string | null {
  const payload = token?.split('.')[1]
  if (!payload) {
    return null
  }
  const { sub } = JSON.parse(atob(payload.replace(/-/g, '+').replace(/_/g, '/'))) as { sub: string }
  return sub
}

export const useAuthStore = defineStore('auth', () => {
  const accessToken = ref<string | null>(localStorage.getItem(ACCESS_TOKEN_KEY))
  const refreshToken = ref<string | null>(localStorage.getItem(REFRESH_TOKEN_KEY))
  const user = ref<UserRead | null>(null)

  const isAuthenticated = computed(() => Boolean(accessToken.value))
  const isStaff = computed(() => Boolean(user.value?.is_staff))

  function setTokens(access: string, refresh: string): void {
    accessToken.value = access
    refreshToken.value = refresh
    localStorage.setItem(ACCESS_TOKEN_KEY, access)
    localStorage.setItem(REFRESH_TOKEN_KEY, refresh)
  }

  function clearSession(): void {
    // Other stored tokens belong to a newer session of another tab, which this tab must not end.
    if (localStorage.getItem(REFRESH_TOKEN_KEY) === refreshToken.value) {
      localStorage.removeItem(ACCESS_TOKEN_KEY)
      localStorage.removeItem(REFRESH_TOKEN_KEY)
    }
    accessToken.value = null
    refreshToken.value = null
    user.value = null
  }

  // Another tab may have renewed or ended the session since this tab read the tokens. Takes over newer
  // tokens of the same user. Otherwise the session of this tab is over, and the result is false.
  function syncTokens(): boolean {
    const access = localStorage.getItem(ACCESS_TOKEN_KEY)
    const refresh = localStorage.getItem(REFRESH_TOKEN_KEY)
    if (!access || !refresh || userIdOf(refresh) !== userIdOf(refreshToken.value)) {
      clearSession()
      return false
    }
    setTokens(access, refresh)
    return true
  }

  async function login(payload: LoginRequest): Promise<void> {
    const response = await authApi.login(payload)
    setTokens(response.access_token, response.refresh_token)
    user.value = response.user
  }

  // The server ends every session on a password change and returns the tokens of a new one.
  async function changePassword(payload: PasswordChangeRequest): Promise<void> {
    const response = await authApi.changePassword(payload)
    setTokens(response.access_token, response.refresh_token)
  }

  function refreshSession(): Promise<boolean> {
    return withTokenLock(async () => {
      if (!refreshToken.value || !syncTokens()) {
        return false
      }
      try {
        const response = await authApi.refresh(refreshToken.value)
        setTokens(response.access_token, response.refresh_token)
        return true
      } catch (error) {
        if (!isRejected(error)) {
          throw error
        }
        clearSession()
        return false
      }
    })
  }

  function logout(): Promise<void> {
    return withTokenLock(async () => {
      try {
        if (refreshToken.value && syncTokens()) {
          await authApi.logout(refreshToken.value)
        }
      } finally {
        clearSession()
      }
    })
  }

  async function fetchCurrentUser(): Promise<void> {
    if (!accessToken.value) {
      return
    }
    try {
      user.value = await accountsApi.me()
    } catch (error) {
      if (isRejected(error)) {
        clearSession()
      }
    }
  }

  return {
    accessToken,
    refreshToken,
    user,
    isAuthenticated,
    isStaff,
    login,
    changePassword,
    refreshSession,
    logout,
    fetchCurrentUser,
    clearSession,
  }
})
