import { enableAutoUnmount, flushPromises, mount } from '@vue/test-utils'
import { createPinia, setActivePinia } from 'pinia'
import { afterEach, describe, expect, it } from 'vitest'
import { h } from 'vue'
import { VApp } from 'vuetify/components'

import { vuetify } from '@/core/plugins/vuetify'
import { useAuthStore } from '@/features/accounts/stores/auth.store'
import type { UserRead } from '@/features/accounts/types/accounts.types'
import NavigationDrawer from '@/layouts/components/NavigationDrawer.vue'
import router from '@/router'

enableAutoUnmount(afterEach)

// The titles of the menu with every group opened.
async function menuTitles(isStaff: boolean): Promise<string[]> {
  const pinia = createPinia()
  setActivePinia(pinia)
  useAuthStore().user = { id: 1, is_staff: isStaff } as UserRead

  const wrapper = mount(
    { render: () => h(VApp, () => h(NavigationDrawer, { modelValue: true })) },
    { global: { plugins: [pinia, router, vuetify] } },
  )
  for (const group of wrapper.findAll('.v-list-group__header')) await group.trigger('click')
  await flushPromises()
  return wrapper.findAll('.v-list-item-title').map((title) => title.text())
}

describe('NavigationDrawer', () => {
  it('shows staff the Users page under Admin', async () => {
    const titles = await menuTitles(true)

    expect(titles).toContain('Admin')
    expect(titles).toContain('Users')
  })

  it('hides the Users page from other users', async () => {
    const titles = await menuTitles(false)

    expect(titles).toContain('Dashboard')
    expect(titles).not.toContain('Users')
  })
})
