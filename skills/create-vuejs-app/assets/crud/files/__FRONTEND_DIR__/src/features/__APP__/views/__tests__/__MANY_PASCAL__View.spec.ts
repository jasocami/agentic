import { enableAutoUnmount, flushPromises, mount } from '@vue/test-utils'
import { afterEach, describe, expect, it, vi } from 'vitest'

import { ApiError } from '@/core/api/errors'
import { vuetify } from '@/core/plugins/vuetify'
import { __MANY_CAMEL__Api } from '@/features/__APP__/api/__MANY_SLUG__.api'
import __MANY_PASCAL__View from '@/features/__APP__/views/__MANY_PASCAL__View.vue'

enableAutoUnmount(afterEach)

async function mountView() {
  const wrapper = mount(__MANY_PASCAL__View, { attachTo: document.body, global: { plugins: [vuetify] } })
  await flushPromises()
  return wrapper
}

describe('__MANY_PASCAL__View', () => {
  afterEach(() => {
    vi.restoreAllMocks()
  })

  it('lists the __MANY_LABEL__ from the API', async () => {
    vi.spyOn(__MANY_CAMEL__Api, 'list').mockResolvedValue([{ id: 1, name: 'First __ONE_LABEL__' }])

    const wrapper = await mountView()

    expect(wrapper.text()).toContain('First __ONE_LABEL__')
  })

  it('shows the message when loading fails', async () => {
    vi.spyOn(__MANY_CAMEL__Api, 'list').mockRejectedValue(new ApiError(500, { code: 'http_500', message: 'Server error.' }))

    const wrapper = await mountView()

    expect(wrapper.text()).toContain('Server error.')
  })
})
