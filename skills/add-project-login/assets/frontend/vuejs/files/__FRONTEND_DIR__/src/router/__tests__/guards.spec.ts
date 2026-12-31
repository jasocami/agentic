import { createPinia, setActivePinia } from 'pinia'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

import { accountsApi } from '@/features/accounts/api/accounts.api'
import type { UserRead } from '@/features/accounts/types/accounts.types'
import router from '@/router'

const user = { id: 1, is_staff: false } as UserRead

describe('route guards', () => {
  beforeEach(() => {
    localStorage.clear()
  })

  afterEach(() => {
    vi.restoreAllMocks()
  })

  async function visit(path: string, signedInAs?: UserRead): Promise<unknown> {
    if (signedInAs) {
      localStorage.setItem('__SLUG___access_token', 'access')
      vi.spyOn(accountsApi, 'me').mockResolvedValue(signedInAs)
    }
    setActivePinia(createPinia())
    await router.push(path)
    return router.currentRoute.value.name
  }

  it('sends signed-out users to the login page', async () => {
    await expect(visit('/profile')).resolves.toBe('login')
  })

  it('sends signed-in users away from the registration page', async () => {
    await expect(visit('/register', user)).resolves.toBe('dashboard')
  })

  it('keeps staff pages for staff', async () => {
    await expect(visit('/admin/users', user)).resolves.toBe('dashboard')
    await expect(visit('/admin/users', { ...user, is_staff: true })).resolves.toBe('admin-users')
  })
})
