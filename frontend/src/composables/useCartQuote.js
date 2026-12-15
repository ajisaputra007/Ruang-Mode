import { onScopeDispose, ref, watch } from 'vue'
import { catalogApi } from '@/api'
import { cart } from '@/stores/cart'

/**
 * Meminta backend menghitung ulang keranjang (harga terkini, stok, ongkir)
 * setiap kali isi keranjang berubah. Baris hasil berurutan sama dengan cart.state.items.
 */
export function useCartQuote() {
  const quote = ref(null)
  const loading = ref(false)
  const error = ref(null)
  let timer = null
  let latest = 0

  async function refresh() {
    const call = ++latest
    clearTimeout(timer)
    quote.value = null
    error.value = null
    if (!cart.state.items.length) {
      loading.value = false
      return
    }
    loading.value = true
    try {
      const { data } = await catalogApi.quote(cart.payload())
      if (call === latest) {
        quote.value = data
        error.value = null
      }
    } catch (e) {
      if (call === latest) error.value = e
    } finally {
      if (call === latest) loading.value = false
    }
  }

  watch(
    () => cart.payload(),
    () => {
      latest++
      quote.value = null
      error.value = null
      loading.value = cart.state.items.length > 0
      clearTimeout(timer)
      if (loading.value) timer = setTimeout(refresh, 250)
    },
    { deep: true },
  )
  onScopeDispose(() => {
    latest++
    clearTimeout(timer)
  })
  refresh()

  return { quote, loading, error, refresh }
}
