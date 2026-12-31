import { enableAutoUnmount, flushPromises, mount } from '@vue/test-utils'
import { afterEach, describe, expect, it, vi } from 'vitest'

import { ApiError } from '@/core/api/errors'
import { vuetify } from '@/core/plugins/vuetify'
import { itemsApi } from '@/features/items/api/items.api'
import ItemsView from '@/features/items/views/ItemsView.vue'

enableAutoUnmount(afterEach)

async function mountView() {
  const wrapper = mount(ItemsView, { attachTo: document.body, global: { plugins: [vuetify] } })
  await flushPromises()
  return wrapper
}

describe('ItemsView', () => {
  afterEach(() => {
    vi.restoreAllMocks()
  })

  it('lists the items from the API', async () => {
    vi.spyOn(itemsApi, 'list').mockResolvedValue([{ id: 1, name: 'First item' }])

    const wrapper = await mountView()

    expect(wrapper.text()).toContain('First item')
  })

  it('shows the message when loading fails', async () => {
    vi.spyOn(itemsApi, 'list').mockRejectedValue(new ApiError(500, { code: 'http_500', message: 'Server error.' }))

    const wrapper = await mountView()

    expect(wrapper.text()).toContain('Server error.')
  })
})
