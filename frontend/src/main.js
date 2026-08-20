import 'bootstrap/dist/css/bootstrap.min.css' // 부트스트랩 css
import 'bootstrap/dist/js/bootstrap.bundle.min.js'
import './assets/main.css' // 커스텀 css 우선 적용

import { createApp } from 'vue'
import { createPinia } from 'pinia'

import App from './App.vue'
import router from './router'

const app = createApp(App)

app.use(createPinia())
app.use(router)

app.mount('#app')
