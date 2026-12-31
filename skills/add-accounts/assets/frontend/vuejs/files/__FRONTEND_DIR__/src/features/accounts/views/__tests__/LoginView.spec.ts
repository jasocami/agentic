import { enableAutoUnmount, mount } from '@vue/test-utils'
import { createPinia, setActivePinia } from 'pinia'
import { afterEach, describe, expect, it } from 'vitest'

import App from '@/App.vue'
import { vuetify } from '@/core/plugins/vuetify'
import router from '@/router'

enableAutoUnmount(afterEach)

async function mountLogin(path = '/login') {
  const pinia = createPinia()
  setActivePinia(pinia)
  await router.push(path)
  return mount(App, { global: { plugins: [pinia, router, vuetify] } })
}

describe('LoginView', () => {
  it('links the sign in button to the form from the card actions', async () => {
    const wrapper = await mountLogin()
    const button = wrapper.get('.v-card-actions button[type="submit"]')

    expect(button.attributes('form')).toBe(wrapper.get('form').attributes('id'))
    expect(button.classes()).toEqual(expect.arrayContaining(['v-btn--block', 'v-btn--variant-outlined']))
  })

  it('shows and hides the password with the eye toggle', async () => {
    const wrapper = await mountLogin()
    const input = wrapper.get('input[autocomplete="current-password"]')
    const eye = () => wrapper.get('.v-field__append-inner .v-icon')

    expect(input.attributes('type')).toBe('password')
    await eye().trigger('click')
    expect(input.attributes('type')).toBe('text')
    await eye().trigger('click')
    expect(input.attributes('type')).toBe('password')
  })

  it('confirms a new account after registering', async () => {
    const wrapper = await mountLogin('/login?registered=true')

    expect(wrapper.text()).toContain('Account created.')
  })

  it('shows no account message on a plain visit', async () => {
    const wrapper = await mountLogin()

    expect(wrapper.text()).not.toContain('Account created.')
  })
})
