<script setup>
import { computed, reactive, ref, watch } from 'vue'
import { useRouter } from 'vue-router'
import { catalogApi } from '@/api'
import { useAsync } from '@/composables/useAsync'
import { cart } from '@/stores/cart'
import { toast } from '@/stores/toast'
import { rupiah } from '@/utils/format'
import LoadingState from '@/components/LoadingState.vue'
import ProductCard from '@/components/ProductCard.vue'
import ProductImage from '@/components/ProductImage.vue'
import QuantityInput from '@/components/QuantityInput.vue'

const props = defineProps({ slug: { type: String, required: true } })
const router = useRouter()
const photoDialog = ref(null)

const page = useAsync((slug) => catalogApi.product(slug), { immediate: false })
const selection = reactive({ size: null, color: null, quantity: 1 })

watch(
  () => props.slug,
  async (slug) => {
    Object.assign(selection, { size: null, color: null, quantity: 1 })
    await page.run(slug)
  },
  { immediate: true },
)

const product = computed(() => page.data.value?.data)

watch(product, (item) => {
  if (!item) return
  document.title = `${item.name} — Ruang Mode`
  if (item.sizes.length === 1) selection.size = item.sizes[0]
  if (item.colors.length === 1) selection.color = item.colors[0]
})

/** Stok tersisa setelah dikurangi jumlah produk yang sudah ada di keranjang. */
const remaining = computed(() => {
  if (!product.value) return 0
  const inCart = cart.state.items.filter((i) => i.product_id === product.value.id).reduce((s, i) => s + i.quantity, 0)
  return Math.max(product.value.stock - inCart, 0)
})

const missing = computed(() => {
  const p = product.value
  if (!p) return []
  return [p.sizes.length && !selection.size && 'ukuran', p.colors.length && !selection.color && 'warna'].filter(Boolean)
})

function addToCart(goToCart = false) {
  if (missing.value.length) return
  cart.add(product.value, { ...selection })
  toast.success(`${product.value.name} ditambahkan ke keranjang.`)
  selection.quantity = 1
  if (goToCart) router.push({ name: 'cart' })
}

const optionClass = (active) =>
  [
    'min-w-12 rounded-lg border px-4 py-2 text-sm font-medium transition',
    active ? 'border-brand-600 bg-brand-50 text-brand-700' : 'border-stone-300 bg-white text-stone-700 hover:border-stone-400',
  ]
</script>

<template>
  <div class="mx-auto max-w-7xl px-4 py-8 sm:px-6">
    <LoadingState :loading="page.loading.value" :error="page.error.value" @retry="page.run(slug)">
      <template v-if="product">
        <nav class="mb-6 text-sm text-stone-500" aria-label="Breadcrumb">
          <RouterLink :to="{ name: 'catalog' }" class="hover:text-brand-600">Katalog</RouterLink>
          <span class="mx-2">/</span>
          <RouterLink :to="{ name: 'catalog', query: { category: product.category.slug } }" class="hover:text-brand-600">{{ product.category.name }}</RouterLink>
        </nav>

        <div class="grid gap-10 md:grid-cols-2">
          <div class="relative aspect-[4/5] overflow-hidden rounded-2xl bg-stone-100">
            <ProductImage :src="product.image_url" :alt="product.name" />
            <button v-if="product.image_url" type="button" class="photo-open" aria-haspopup="dialog" @click="photoDialog.showModal()">
              <span aria-hidden="true">⤢</span> Perbesar foto
            </button>
            <dialog ref="photoDialog" class="photo-dialog" :aria-label="product.name" @click.self="photoDialog.close()">
              <img :src="product.image_url" loading="lazy" :alt="product.name">
              <form method="dialog"><button class="btn-secondary" autofocus>Tutup foto ×</button></form>
            </dialog>
          </div>

          <div>
            <h1 class="font-display text-3xl font-semibold text-stone-900">{{ product.name }}</h1>
            <p class="mt-3 flex items-baseline gap-3">
              <span class="text-2xl font-semibold text-stone-900">{{ rupiah(product.effective_price) }}</span>
              <span v-if="product.is_on_sale" class="text-stone-400 line-through">{{ rupiah(product.price) }}</span>
            </p>
            <p class="mt-2 text-sm" :class="product.stock === 0 ? 'text-red-600' : product.stock <= 5 ? 'text-amber-700' : 'text-emerald-700'">
              {{ product.stock === 0 ? 'Stok habis' : product.stock <= 5 ? `Sisa ${product.stock} buah` : 'Stok tersedia' }}
            </p>

            <form v-if="product.stock > 0" class="mt-8 space-y-6" @submit.prevent="addToCart(false)">
              <fieldset v-if="product.sizes.length">
                <legend class="mb-2 text-sm font-medium text-stone-700">Ukuran</legend>
                <div class="flex flex-wrap gap-2">
                  <button v-for="size in product.sizes" :key="size" type="button" :class="optionClass(selection.size === size)" :aria-pressed="selection.size === size" @click="selection.size = size">{{ size }}</button>
                </div>
              </fieldset>

              <fieldset v-if="product.colors.length">
                <legend class="mb-2 text-sm font-medium text-stone-700">Warna</legend>
                <div class="flex flex-wrap gap-2">
                  <button v-for="color in product.colors" :key="color" type="button" :class="optionClass(selection.color === color)" :aria-pressed="selection.color === color" @click="selection.color = color">{{ color }}</button>
                </div>
              </fieldset>

              <div>
                <p class="mb-2 text-sm font-medium text-stone-700">Jumlah</p>
                <QuantityInput v-model="selection.quantity" :max="remaining" />
                <p v-if="remaining < product.stock" class="mt-1 text-xs text-stone-500">{{ product.stock - remaining }} sudah ada di keranjang.</p>
              </div>

              <p v-if="missing.length" class="text-sm text-stone-500">Pilih {{ missing.join(' dan ') }} terlebih dahulu.</p>
              <p v-else-if="remaining === 0" class="text-sm text-amber-700">Seluruh stok produk ini sudah ada di keranjang Anda.</p>

              <div class="flex flex-col gap-3 sm:flex-row">
                <button type="submit" class="btn-secondary flex-1 py-3" :disabled="missing.length > 0 || remaining === 0">Tambah ke keranjang</button>
                <button type="button" class="btn-primary flex-1 py-3" :disabled="missing.length > 0 || remaining === 0" @click="addToCart(true)">Beli sekarang</button>
              </div>
            </form>
            <p v-else class="mt-8 rounded-lg bg-stone-100 px-4 py-3 text-sm text-stone-600">Produk ini sedang habis. Silakan cek kembali nanti.</p>

            <div class="mt-10 space-y-6 border-t border-stone-200 pt-6 text-sm">
              <p v-if="product.description" class="leading-relaxed whitespace-pre-line text-stone-600">{{ product.description }}</p>
              <dl class="grid grid-cols-2 gap-3">
                <div><dt class="text-stone-500">SKU</dt><dd class="font-medium">{{ product.sku }}</dd></div>
                <div v-if="product.material"><dt class="text-stone-500">Bahan</dt><dd class="font-medium">{{ product.material }}</dd></div>
              </dl>
            </div>
          </div>
        </div>

        <section v-if="page.data.value.related.length" class="mt-16">
          <h2 class="page-title mb-6">Produk terkait</h2>
          <div class="grid grid-cols-2 gap-x-4 gap-y-8 md:grid-cols-4">
            <ProductCard v-for="item in page.data.value.related" :key="item.id" :product="item" />
          </div>
        </section>
      </template>
    </LoadingState>
  </div>
</template>
