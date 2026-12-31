import { flushPromises, mount } from '@vue/test-utils'
import { createPinia, setActivePinia } from 'pinia'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

import { ApiError } from '@/core/api/errors'
import { vuetify } from '@/core/plugins/vuetify'
import { accountsApi } from '@/features/accounts/api/accounts.api'
import { useAuthStore } from '@/features/accounts/stores/auth.store'
import type { UserRead } from '@/features/accounts/types/accounts.types'
import ProfileView from '@/features/accounts/views/ProfileView.vue'

const user: UserRead = {
  id: 1,
  first_name: 'Alex',
  last_name: 'Moreno',
  email: 'alex@example.com',
  is_active: true,
  is_staff: true,
  role: null,
  created_at: '2026-01-12T09:00:00',
  last_login: '2026-12-29T16:30:45',
}

const failure = new ApiError(500, { code: 'http_500', message: 'Server error.' })

beforeEach(() => {
  localStorage.setItem('__SLUG___access_token', 'access')
  setActivePinia(createPinia())
  vi.spyOn(accountsApi, 'me').mockResolvedValue(user)
})

afterEach(() => {
  localStorage.clear()
  vi.restoreAllMocks()
})

async function mountView() {
  const view = mount(ProfileView, { global: { plugins: [vuetify] } })
  await flushPromises()
  return view
}

type Wrapper = Awaited<ReturnType<typeof mountView>>

async function clickButton(view: Wrapper, text: string) {
  await view
    .findAll('button')
    .find((button) => button.text() === text)!
    .trigger('click')
  await flushPromises()
}

async function saveNames(view: Wrapper, firstName: string, lastName: string) {
  await clickButton(view, 'Edit name')
  const [first, last] = view.findAll('input')
  await first!.setValue(firstName)
  await last!.setValue(lastName)
  await view.get('form').trigger('submit')
  await flushPromises()
}

describe('ProfileView', () => {
  it('shows the user, each value once', async () => {
    const view = await mountView()

    const titles = view.findAll('.v-card-title').map((title) => title.text())

    expect(titles).toEqual(['Account details', 'Password'])
    expect(view.text()).toContain('2026-12-29 16:30 UTC')
    for (const text of ['Alex Moreno', 'alex@example.com', 'Staff', '2026-01-12']) {
      expect(view.text().split(text)).toHaveLength(2)
    }
  })

  it('shows the error of a failed load and loads again on retry', async () => {
    vi.spyOn(accountsApi, 'me').mockRejectedValueOnce(failure)
    const view = await mountView()
    expect(view.text()).toContain('Something went wrong.')

    await clickButton(view, 'Retry')

    expect(view.text()).toContain('Alex Moreno')
  })

  it('saves trimmed names and updates the signed-in user', async () => {
    const update = vi.spyOn(accountsApi, 'updateMe').mockResolvedValue({ ...user, first_name: 'Sam', last_name: null })
    const view = await mountView()

    await saveNames(view, ' Sam ', '  ')

    expect(update).toHaveBeenCalledWith({ first_name: 'Sam', last_name: null })
    expect(useAuthStore().user?.first_name).toBe('Sam')
    expect(view.text()).toContain('Not set')
    expect(view.find('form').exists()).toBe(false)
  })

  it('keeps the form open with the message of a failed save', async () => {
    vi.spyOn(accountsApi, 'updateMe').mockRejectedValue(failure)
    const view = await mountView()

    await saveNames(view, 'Sam', 'Lee')

    expect(view.get('form').text()).toContain('Server error.')
  })

  it('sends nothing when the edit is cancelled', async () => {
    const update = vi.spyOn(accountsApi, 'updateMe')
    const view = await mountView()

    await clickButton(view, 'Edit name')
    await view.get('input').setValue('Sam')
    await clickButton(view, 'Cancel')

    expect(update).not.toHaveBeenCalled()
    expect(view.text()).toContain('Alex Moreno')
  })
})
