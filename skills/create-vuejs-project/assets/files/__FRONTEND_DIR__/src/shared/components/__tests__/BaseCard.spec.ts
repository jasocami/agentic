import { mount } from '@vue/test-utils'
import { describe, expect, it } from 'vitest'

import { vuetify } from '@/core/plugins/vuetify'
import BaseCard from '@/shared/components/BaseCard.vue'

function mountCard(slots: Record<string, string>, attrs: Record<string, string> = {}) {
  return mount(BaseCard, { slots, attrs, global: { plugins: [vuetify] } })
}

describe('BaseCard', () => {
  it('shows the content without an actions area', () => {
    const wrapper = mountCard({ content: 'Body' })

    expect(wrapper.get('.v-card-text').text()).toBe('Body')
    expect(wrapper.find('.v-card-actions').exists()).toBe(false)
  })

  it('aligns the actions to the right', () => {
    const wrapper = mountCard({ content: 'Body', actions: '<button>Save</button>' })
    const actions = wrapper.get('.v-card-actions')

    expect(actions.classes()).toContain('justify-end')
    expect(actions.text()).toBe('Save')
  })

  it('draws the title slot in the primary color and bold', () => {
    const title = mountCard({ title: 'Title' }).get('.v-card-title')

    expect(title.text()).toBe('Title')
    expect(title.classes()).toEqual(expect.arrayContaining(['text-primary', 'font-weight-bold']))
  })

  it('passes attributes to v-card, over its own', () => {
    const wrapper = mountCard({ content: 'Body' }, { elevation: '8', title: 'Title', class: 'mb-4' })

    expect(wrapper.classes()).toEqual(expect.arrayContaining(['v-card', 'elevation-8', 'mb-4']))
    expect(wrapper.classes()).not.toContain('elevation-2')
    expect(wrapper.get('.v-card-title').text()).toBe('Title')
  })
})
