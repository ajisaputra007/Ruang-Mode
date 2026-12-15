import { createApp } from 'vue'
import App from './App.vue'
import { router } from './router'
import { configureHttp } from './api/http'
import { auth } from './stores/auth'
import './style.css'

configureHttp({
  getToken: () => auth.state.token,
  // Token kedaluwarsa/dicabut: bersihkan sesi lalu arahkan ke login.
  onUnauthorized: () => {
    auth.clearSession()
    const current = router.currentRoute.value
    if (current.meta.auth) router.push({ name: 'login', query: { redirect: current.fullPath } })
  },
})

createApp(App).use(router).mount('#app')
