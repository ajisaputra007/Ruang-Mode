import { computed, reactive } from 'vue'
import { authApi } from '@/api'
import { cart } from './cart'

const TOKEN_KEY = 'ruangmode.token'

const state = reactive({
  user: null,
  token: localStorage.getItem(TOKEN_KEY),
})

let ready = null

function setSession({ data, token }) {
  state.user = data
  state.token = token
  localStorage.setItem(TOKEN_KEY, token)
}

function clearSession() {
  state.user = null
  state.token = null
  localStorage.removeItem(TOKEN_KEY)
}

export const auth = {
  state,
  isLoggedIn: computed(() => !!state.user),
  isAdmin: computed(() => state.user?.role === 'admin'),

  /** Memulihkan sesi dari token tersimpan; dipanggil sekali sebelum navigasi pertama. */
  init() {
    ready ??= state.token
      ? authApi.me().then(({ data }) => (state.user = data)).catch(clearSession)
      : Promise.resolve()
    return ready
  },

  async login(credentials) {
    setSession(await authApi.login(credentials))
  },

  async register(data) {
    setSession(await authApi.register(data))
  },

  async logout() {
    await authApi.logout().catch(() => {})
    clearSession()
    // Keranjang tidak terbawa ke pengguna berikutnya di perangkat yang sama.
    cart.clear()
  },

  setUser(user) {
    state.user = user
  },

  clearSession,
}
