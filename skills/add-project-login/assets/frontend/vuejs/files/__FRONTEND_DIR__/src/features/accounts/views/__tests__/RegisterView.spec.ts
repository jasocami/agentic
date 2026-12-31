import { enableAutoUnmount, flushPromises, mount } from '@vue/test-utils'
import { createPinia, setActivePinia } from 'pinia'
import { afterEach, describe, expect, it, vi } from 'vitest'

import App from '@/App.vue'
import { ApiError } from '@/core/api/errors'
import { vuetify } from '@/core/plugins/vuetify'
import { authApi } from '@/features/accounts/api/auth.api'
import type { UserRead } from '@/features/accounts/types/accounts.types'
import router from '@/router'

enableAutoUnmount(afterEach)

const created = { id: 1, email: 'alex@example.com' } as UserRead
const filled = [' Alex ', 'Moreno', 'alex@example.com', 'secret123', 'secret123']

afterEach(() => {
  vi.restoreAllMocks()
})

async function mountRegister() {
  const pinia = createPinia()
  setActivePinia(pinia)
  await router.push({ name: 'register' })
  const view = mount(App, { global: { plugins: [pinia, router, vuetify] } })
  await flushPromises()
  return view
}

async function submit(values: string[]) {
  const view = await mountRegister()
  for (const [index, input] of view.findAll('input').entries()) {
    await input.setValue(values[index])
  }
  await view.get('form').trigger('submit')
  await flushPromises()
  return view
}

describe('RegisterView', () => {
  it('registers and opens the login page without signing in', async () => {
    const register = vi.spyOn(authApi, 'register').mockResolvedValue(created)
    const login = vi.spyOn(authApi, 'login')

    const view = await submit(filled)

    expect(register).toHaveBeenCalledWith({
      first_name: 'Alex',
      last_name: 'Moreno',
      email: 'alex@example.com',
      password: 'secret123',
      repeat_password: 'secret123',
    })
    expect(login).not.toHaveBeenCalled()
    await vi.waitFor(() => expect(view.text()).toContain('Account created.'))
    expect(router.currentRoute.value.name).toBe('login')
  })

  it.each([
    [0, '  ', 'First name is required.'],
    [1, '', 'Last name is required.'],
    [3, 'short', 'Password needs at least 6 characters.'],
    [4, 'different', 'Passwords do not match.'],
  ])('sends nothing when field %i is "%s"', async (field, value, message) => {
    const register = vi.spyOn(authApi, 'register')

    const view = await submit(filled.with(field, value))

    expect(register).not.toHaveBeenCalled()
    expect(view.text()).toContain(message)
  })

  it('shows the message of the API and stays on the page', async () => {
    vi.spyOn(authApi, 'register').mockRejectedValue(
      new ApiError(409, { code: 'email_already_exists', message: 'An account with this email already exists.' }),
    )

    const view = await submit(filled)

    expect(view.text()).toContain('An account with this email already exists.')
    expect(router.currentRoute.value.name).toBe('register')
  })

  it('draws the password fields like the other fields', async () => {
    const view = await mountRegister()

    for (const field of view.findAll('.v-field')) {
      expect(field.classes()).toContain('v-field--variant-underlined')
    }
  })

  it('has an eye toggle on each password field', async () => {
    const view = await mountRegister()
    const inputs = view.findAll('input[autocomplete="new-password"]')
    const eyes = view.findAll('.v-field__append-inner .v-icon')

    expect(eyes).toHaveLength(2)
    await eyes[1]!.trigger('click')
    expect(inputs.map((input) => input.attributes('type'))).toEqual(['password', 'text'])
  })
})
