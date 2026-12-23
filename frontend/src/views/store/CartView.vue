<script setup>
import { computed } from 'vue'
import { useCartQuote } from '@/composables/useCartQuote'
import { auth } from '@/stores/auth'
import { cart } from '@/stores/cart'
import { rupiah } from '@/utils/format'
import AlertMessage from '@/components/AlertMessage.vue'
import EmptyState from '@/components/EmptyState.vue'
import OrderSummary from '@/components/OrderSummary.vue'
import ProductImage from '@/components/ProductImage.vue'
import QuantityInput from '@/components/QuantityInput.vue'

const { quote, loading, error, refresh } = useCartQuote()

const rows = computed(() =>
  cart.state.items.map((item, index) => {
    const line = quote.value?.lines[index]
    return {
      item,
      error: line?.error ?? null,
      price: line?.price ?? item.price,
      stock: line?.product?.stock ?? 999,
    }
  }),
)

const checkoutTarget = computed(() => (auth.isLoggedIn.value ? { name: 'checkout' } : { name: 'login', query: { redirect: '/checkout' } }))
</script>

<template>
  <div class="mx-auto max-w-6xl px-4 py-10 sm:px-6">
    <h1 class="page-title">Keranjang</h1>

    <EmptyState v-if="!cart.state.items.length" class="mt-8" title="Keranjang masih kosong" description="Yuk, temukan koleksi yang Anda suka.">
      <RouterLink :to="{ name: 'catalog' }" class="btn-primary">Mulai belanja</RouterLink>
    </EmptyState>

    <div v-else class="mt-8 grid gap-8 lg:grid-cols-3">
      <ul class="divide-y divide-stone-200 lg:col-span-2" aria-label="Isi keranjang">
        <li v-for="row in rows" :key="row.item.key" class="flex gap-4 py-5 first:pt-0">
          <RouterLink :to="{ name: 'product', params: { slug: row.item.slug } }" class="size-24 shrink-0 overflow-hidden rounded-lg bg-stone-100">
            <ProductImage :src="row.item.image_url" :alt="row.item.name" />
          </RouterLink>
          <div class="flex min-w-0 flex-1 flex-col">
            <div class="flex justify-between gap-3">
              <div class="min-w-0">
                <RouterLink :to="{ name: 'product', params: { slug: row.item.slug } }" class="line-clamp-1 font-medium text-stone-900 hover:text-brand-600">{{ row.item.name }}</RouterLink>
                <p class="mt-0.5 text-sm text-stone-500">{{ [row.item.size, row.item.color].filter(Boolean).join(' · ') || 'Tanpa varian' }}</p>
              </div>
              <p class="shrink-0 font-semibold">{{ rupiah(row.price * row.item.quantity) }}</p>
            </div>
            <p v-if="row.error" class="mt-2 text-sm text-red-600" role="alert">{{ row.error }}</p>
            <div class="mt-auto flex items-center justify-between pt-3">
              <QuantityInput :model-value="row.item.quantity" :max="Math.max(row.stock, 1)" :label="`Jumlah ${row.item.name}`" @update:model-value="(q) => cart.setQuantity(row.item.key, q)" />
              <button type="button" class="text-sm text-stone-500 hover:text-red-600" @click="cart.remove(row.item.key)">Hapus</button>
            </div>
          </div>
        </li>
      </ul>

      <aside class="card h-fit p-6 lg:sticky lg:top-24">
        <h2 class="mb-4 font-semibold">Ringkasan</h2>
        <AlertMessage v-if="error" class="mb-4">
          {{ error.message }} <button type="button" class="underline" @click="refresh">Muat ulang</button>
        </AlertMessage>
        <OrderSummary
          v-if="quote"
          :subtotal="quote.subtotal"
          :shipping="quote.shipping_cost"
          :total="quote.total"
          :shipping-pending="quote.shipping?.source === 'pending'"
          :class="loading && 'opacity-60'"
        />
        <p v-else-if="loading" role="status" class="text-sm text-stone-500">Menghitung total…</p>
        <p v-if="quote?.shipping?.source === 'pending'" class="mt-3 text-xs text-stone-500">
          Ongkos kirim dihitung dari tujuan & ekspedisi pilihan Anda saat checkout.
        </p>

        <p v-if="quote && !quote.valid" class="mt-4 text-sm text-red-600">Perbaiki item yang bermasalah sebelum checkout.</p>
        <p v-if="auth.isAdmin.value" class="mt-4 text-sm text-stone-500">Akun admin tidak dapat checkout. Gunakan menu "Buat Pesanan" di panel admin.</p>

        <RouterLink
          v-else-if="quote?.valid && !loading"
          :to="checkoutTarget"
          class="btn-primary mt-6 w-full py-3"
        >
          {{ auth.isLoggedIn.value ? 'Lanjut ke checkout' : 'Masuk untuk checkout' }}
        </RouterLink>
        <button v-else type="button" class="btn-primary mt-6 w-full py-3" disabled>Lanjut ke checkout</button>
        <RouterLink :to="{ name: 'catalog' }" class="mt-3 block text-center text-sm text-stone-600 hover:text-brand-600">Lanjut belanja</RouterLink>
      </aside>
    </div>
  </div>
</template>
