import { mount } from '@vue/test-utils'
import { describe, expect, it } from 'vitest'

import { vuetify } from '@/core/plugins/vuetify'
import BooleanIcon from '@/shared/components/BooleanIcon.vue'

describe('BooleanIcon', () => {
  it.each([
    { value: true, icon: 'mdi-check-circle-outline', color: 'text-success', label: 'Yes' },
    { value: false, icon: 'mdi-close', color: 'text-error', label: 'No' },
  ])('draws $icon for $value', ({ value, icon, color, label }) => {
    const wrapper = mount(BooleanIcon, { props: { value }, global: { plugins: [vuetify] } })

    expect(wrapper.classes()).toEqual(expect.arrayContaining([icon, color]))
    expect(wrapper.attributes()).toMatchObject({ role: 'img', 'aria-label': label, 'aria-hidden': 'false' })
  })
})
