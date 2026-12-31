import type { UserRead } from '@/features/accounts/types/accounts.types'

export interface LoginRequest {
  email: string
  password: string
}

export interface RegisterRequest {
  first_name: string
  last_name: string
  email: string
  password: string
  repeat_password: string
}

export interface PasswordChangeRequest {
  current_password: string
  new_password: string
}

export interface TokenPair {
  access_token: string
  refresh_token: string
  token_type: string
}

export interface TokenResponse extends TokenPair {
  user: UserRead
}
