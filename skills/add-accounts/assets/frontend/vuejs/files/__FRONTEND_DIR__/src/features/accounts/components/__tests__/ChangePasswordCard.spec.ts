import { flushPromises, mount } from '@vue/test-utils'
import { createPinia, setActivePinia } from 'pinia'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

import { ApiError } from '@/core/api/errors'
import { vuetify } from '@/core/plugins/vuetify'
import { authApi } from '@/features/accounts/api/auth.api'
import ChangePasswordCard from '@/features/accounts/components/ChangePasswordCard.vue'
import { useAuthStore } from '@/features/accounts/stores/auth.store'

beforeEach(() => {
  localStorage.setItem('__SLUG___access_token', 'access')
  setActivePinia(createPinia())
})

afterEach(() => {
  localStorage.clear()
  vi.restoreAllMocks()
})

async function save(current: string, next: string, repeat: string) {
  const view = mount(ChangePasswordCard, { global: { plugins: [vuetify] } })
  await view.get('button').trigger('click')
  for (const [index, input] of view.findAll('input').entries()) {
    await input.setValue([current, next, repeat][index])
  }
  await view.get('form').trigger('submit')
  await flushPromises()
  return view
}

describe('ChangePasswordCard', () => {
  it('saves the new tokens and keeps the user signed in', async () => {
    const change = vi
      .spyOn(authApi, 'changePassword')
      .mockResolvedValue({ access_token: 'new-access', refresh_token: 'new-refresh', token_type: 'bearer' })

    const view = await save('old-secret', 'new-secret', 'new-secret')

    expect(change).toHaveBeenCalledWith({ current_password: 'old-secret', new_password: 'new-secret' })
    expect(useAuthStore().refreshToken).toBe('new-refresh')
    expect(useAuthStore().accessToken).toBe('new-access')
    expect(view.text()).toContain('Password changed.')
    expect(view.find('form').exists()).toBe(false)
  })

  it('keeps the form and the session when the current password is wrong', async () => {
    vi.spyOn(authApi, 'changePassword').mockRejectedValue(
      new ApiError(400, { code: 'incorrect_password', message: 'Current password is incorrect.' }),
    )

    const view = await save('wrong', 'new-secret', 'new-secret')

    expect(view.get('form').text()).toContain('Current password is incorrect.')
    expect(useAuthStore().accessToken).toBe('access')
  })

  it('sends nothing when the new passwords do not match', async () => {
    const change = vi.spyOn(authApi, 'changePassword')

    const view = await save('old-secret', 'new-secret', 'other-secret')

    expect(change).not.toHaveBeenCalled()
    expect(view.text()).toContain('Passwords do not match.')
  })
})
