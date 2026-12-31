import '@fontsource/roboto/400.css'
import '@fontsource/roboto/500.css'
import '@fontsource/roboto/700.css'
import '@mdi/font/css/materialdesignicons.css'
import 'vuetify/styles'
import { createVuetify } from 'vuetify'

export const vuetify = createVuetify({
  // Vuetify's own themes. Add colors here, and use theme names such as `primary` in components.
  theme: { defaultTheme: 'light' },
  defaults: {
    VBtn: {
      variant: 'outlined',
      color: 'primary',
      rounded: 'xs',
      style: 'text-transform: none;',
    },
    // The row buttons are compact too, or they keep the rows tall.
    VDataTable: {
      density: 'compact',
      VBtn: { density: 'compact' },
    },
    VTextField: {
      variant: 'underlined',
      density: 'comfortable',
      color: 'primary',
    },
    // It does not take the VTextField defaults, so they are repeated here to keep the fields alike.
    VPasswordInput: {
      variant: 'underlined',
      density: 'comfortable',
      color: 'primary',
      prependInnerIcon: 'mdi-key-outline',
    },
    VSelect: {
      variant: 'underlined',
      density: 'comfortable',
    },
    VFileInput: { variant: 'underlined' },
    VCombobox: { variant: 'underlined' },
    VAutocomplete: { variant: 'underlined' },
    VDateInput: { variant: 'underlined' },
  },
})
