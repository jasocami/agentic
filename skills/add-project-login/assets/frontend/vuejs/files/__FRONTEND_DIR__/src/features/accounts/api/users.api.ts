import { resource } from '@/core/api/resource'
import type { UserCreate, UserRead, UserUpdate } from '@/features/accounts/types/accounts.types'

// Staff only: the other users.
export const usersApi = {
  ...resource<UserRead, UserCreate>('/accounts'),
  update(id: number, values: UserUpdate): Promise<UserRead> {
    return resource<UserRead, UserUpdate>('/accounts').update(id, values)
  },
}
