import { post, put } from '@/core/api/client'
import type { UserRead } from '@/features/accounts/types/accounts.types'
import type {
  LoginRequest,
  PasswordChangeRequest,
  RegisterRequest,
  TokenPair,
  TokenResponse,
} from '@/features/accounts/types/auth.types'

export const authApi = {
  login(payload: LoginRequest): Promise<TokenResponse> {
    return post<TokenResponse>('/auth/login', payload, { skipAuth: true })
  },

  register(payload: RegisterRequest): Promise<UserRead> {
    return post<UserRead>('/auth/register', payload, { skipAuth: true })
  },

  changePassword(payload: PasswordChangeRequest): Promise<TokenPair> {
    return put<TokenPair>('/auth/change-password', payload)
  },

  refresh(refreshToken: string): Promise<TokenPair> {
    return post<TokenPair>('/auth/refresh', { refresh_token: refreshToken }, { skipRefresh: true })
  },

  logout(refreshToken: string): Promise<void> {
    return post<void>('/auth/logout', { refresh_token: refreshToken }, { skipRefresh: true })
  },
}
