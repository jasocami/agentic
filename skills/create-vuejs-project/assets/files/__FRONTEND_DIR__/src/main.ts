import { createApp } from 'vue'
import { createPinia } from 'pinia'

import App from './App.vue'
import router from './router'
import { vuetify } from '@/core/plugins/vuetify'
// [imports]
import '@/assets/scss/main.scss'

const app = createApp(App)

app.use(createPinia())
// [setup]

app.use(router)
app.use(vuetify)

app.mount('#app')
