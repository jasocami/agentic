import { get, patch } from '@/core/api/client'
import type { ProfileNames, UserRead } from '@/features/accounts/types/accounts.types'

// The signed-in user's own account.
export const accountsApi = {
  me(): Promise<UserRead> {
    return get<UserRead>('/accounts/me')
  },

  updateMe(values: ProfileNames): Promise<UserRead> {
    return patch<UserRead>('/accounts/me', values)
  },
}
