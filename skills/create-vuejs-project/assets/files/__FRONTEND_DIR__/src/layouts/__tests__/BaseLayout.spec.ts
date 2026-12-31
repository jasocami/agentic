import { enableAutoUnmount, mount } from '@vue/test-utils'
import { createPinia, setActivePinia } from 'pinia'
import { afterEach, describe, expect, it } from 'vitest'
import { h } from 'vue'
import { VApp } from 'vuetify/components'

import { vuetify } from '@/core/plugins/vuetify'
import BaseLayout from '@/layouts/BaseLayout.vue'
import router from '@/router'

enableAutoUnmount(afterEach)

// The layout is mounted without opening a page, so route guards have no say in this test.
describe('BaseLayout', () => {
  it('shows the menu next to the page', () => {
    const pinia = createPinia()
    setActivePinia(pinia)

    const wrapper = mount(
      { render: () => h(VApp, () => h(BaseLayout)) },
      { global: { plugins: [pinia, router, vuetify] } },
    )

    const titles = wrapper.findAll('nav .v-list-item-title').map((title) => title.text())
    expect(titles).toContain('Dashboard')
  })
})
