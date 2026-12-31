import { enableAutoUnmount, flushPromises, mount } from '@vue/test-utils'
import { createPinia, setActivePinia } from 'pinia'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

import { ApiError } from '@/core/api/errors'
import { vuetify } from '@/core/plugins/vuetify'
import { usersApi } from '@/features/accounts/api/users.api'
import { useAuthStore } from '@/features/accounts/stores/auth.store'
import type { UserRead } from '@/features/accounts/types/accounts.types'
import UsersView from '@/features/accounts/views/UsersView.vue'

enableAutoUnmount(afterEach)

const me: UserRead = {
  id: 1,
  first_name: 'Alex',
  last_name: 'Moreno',
  email: 'alex@example.com',
  is_active: true,
  is_staff: true,
  role: null,
  created_at: '2026-01-12T09:00:00',
  last_login: null,
}
const other: UserRead = { ...me, id: 2, email: 'sam@example.com', is_staff: false }

beforeEach(() => {
  setActivePinia(createPinia())
  useAuthStore().user = me
})

afterEach(() => {
  vi.restoreAllMocks()
  document.body.innerHTML = ''
})

async function mountView() {
  const wrapper = mount(UsersView, { attachTo: document.body, global: { plugins: [vuetify] } })
  await flushPromises()
  return wrapper
}

describe('UsersView', () => {
  it('lists the users from the API', async () => {
    vi.spyOn(usersApi, 'list').mockResolvedValue([me, other])

    const wrapper = await mountView()

    expect(wrapper.text()).toContain('sam@example.com')
  })

  it('does not let staff delete their own account', async () => {
    vi.spyOn(usersApi, 'list').mockResolvedValue([me, other])

    const wrapper = await mountView()

    expect(wrapper.get('[aria-label="Delete user alex@example.com"]').attributes('disabled')).toBeDefined()
    expect(wrapper.get('[aria-label="Delete user sam@example.com"]').attributes('disabled')).toBeUndefined()
  })

  it('removes a user after the delete is confirmed', async () => {
    vi.spyOn(usersApi, 'list').mockResolvedValue([me, other])
    const remove = vi.spyOn(usersApi, 'remove').mockResolvedValue()
    const wrapper = await mountView()

    await wrapper.get('[aria-label="Delete user sam@example.com"]').trigger('click')
    const confirm = [...document.querySelectorAll('button')].find((button) => button.textContent === 'Delete')
    confirm!.click()
    await flushPromises()

    expect(remove).toHaveBeenCalledExactlyOnceWith(2)
    expect(wrapper.find('[aria-label="Delete user sam@example.com"]').exists()).toBe(false)
  })

  it('shows the message when loading fails', async () => {
    vi.spyOn(usersApi, 'list').mockRejectedValue(new ApiError(500, { code: 'http_500', message: 'Server error.' }))

    const wrapper = await mountView()

    expect(wrapper.text()).toContain('Server error.')
  })
})
