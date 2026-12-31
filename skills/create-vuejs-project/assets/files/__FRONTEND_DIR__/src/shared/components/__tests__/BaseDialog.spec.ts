import { DOMWrapper, enableAutoUnmount, flushPromises, mount } from '@vue/test-utils'
import { afterEach, describe, expect, it } from 'vitest'

import { vuetify } from '@/core/plugins/vuetify'
import BaseDialog from '@/shared/components/BaseDialog.vue'

// Dialogs open in the page body, outside the component, so each test removes it at the end.
enableAutoUnmount(afterEach)

async function mountDialog(slots: Record<string, string>, props: Record<string, unknown> = { modelValue: true }) {
  const wrapper = mount(BaseDialog, { attachTo: document.body, slots, props, global: { plugins: [vuetify] } })
  await flushPromises()
  return wrapper
}

function page() {
  return new DOMWrapper(document.body)
}

// The classes of the card's sections, in order.
function sections() {
  return Array.from(page().get('.v-overlay--active .v-card').element.children)
    .map((child) =>
      ['v-card-title', 'v-divider', 'v-card-text', 'v-card-actions'].find((name) => child.matches(`.${name}`)),
    )
    .filter(Boolean)
}

describe('BaseDialog', () => {
  it('separates the title, the content and the actions with dividers', async () => {
    await mountDialog({ title: 'Title', content: 'Body', actions: '<button>Save</button>' })

    expect(sections()).toEqual(['v-card-title', 'v-divider', 'v-card-text', 'v-divider', 'v-card-actions'])
    expect(page().get('.v-card-title').classes()).toEqual(expect.arrayContaining(['text-primary', 'font-weight-bold']))
  })

  it('leaves out the sections that are not filled', async () => {
    await mountDialog({ content: 'Body' })

    expect(sections()).toEqual(['v-card-text'])
  })

  it('opens from the activator', async () => {
    const wrapper = await mountDialog(
      {
        activator: '<template #activator="{ props }"><button v-bind="props">Open</button></template>',
        content: 'Body',
      },
      {},
    )

    await wrapper.get('button').trigger('click')
    await flushPromises()

    expect(page().get('.v-overlay--active .v-card-text').text()).toBe('Body')
  })
})
