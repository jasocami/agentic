import { createPinia, setActivePinia } from 'pinia'
import { beforeEach, describe, expect, it } from 'vitest'

import router from '@/router'

describe('router', () => {
  beforeEach(() => {
    setActivePinia(createPinia())
  })

  it('knows the home page', () => {
    expect(router.resolve('/').name).toBe('dashboard')
  })
})
