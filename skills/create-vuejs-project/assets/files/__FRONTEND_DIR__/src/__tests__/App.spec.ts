import { describe, it, expect } from 'vitest'

import { mount } from '@vue/test-utils'
import { vuetify } from '@/core/plugins/vuetify'
import App from '../App.vue'

describe('App', () => {
  it('mounts inside the Vuetify app shell', () => {
    const wrapper = mount(App, {
      global: { plugins: [vuetify], stubs: { RouterView: { template: '<p>routed</p>' } } },
    })
    expect(wrapper.text()).toContain('routed')
  })
})
