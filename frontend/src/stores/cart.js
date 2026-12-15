import { computed, reactive, watch } from 'vue'

const STORAGE_KEY = 'ruangmode.cart'

function load() {
  try {
    const items = JSON.parse(localStorage.getItem(STORAGE_KEY))
    return Array.isArray(items) ? items : []
  } catch {
    return []
  }
}

/**
 * Keranjang disimpan di browser. Harga & stok di sini hanya untuk tampilan cepat;
 * nilai yang berlaku selalu dihitung ulang oleh backend (/cart/quote dan checkout).
 */
const state = reactive({ items: load() })

watch(() => state.items, (items) => localStorage.setItem(STORAGE_KEY, JSON.stringify(items)), { deep: true })

const keyOf = (productId, size, color) => [productId, size ?? '', color ?? ''].join('|')

export const cart = {
  state,
  count: computed(() => state.items.reduce((sum, item) => sum + item.quantity, 0)),

  add(product, { size = null, color = null, quantity = 1 }) {
    const key = keyOf(product.id, size, color)
    const existing = state.items.find((item) => item.key === key)
    if (existing) {
      existing.quantity += quantity
      return
    }
    state.items.push({
      key,
      product_id: product.id,
      slug: product.slug,
      name: product.name,
      image_url: product.image_url,
      price: product.effective_price,
      size,
      color,
      quantity,
    })
  },

  setQuantity(key, quantity) {
    const item = state.items.find((i) => i.key === key)
    if (item) item.quantity = Math.max(1, Math.floor(quantity) || 1)
  },

  remove(key) {
    state.items = state.items.filter((item) => item.key !== key)
  },

  clear() {
    state.items = []
  },

  /** Payload untuk endpoint quote/checkout. */
  payload() {
    return state.items.map(({ product_id, quantity, size, color }) => ({ product_id, quantity, size, color }))
  },
}
