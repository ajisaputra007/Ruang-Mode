<script setup>
import { computed } from 'vue'
import { useRouter } from 'vue-router'
import { accountApi } from '@/api'
import { useCartQuote } from '@/composables/useCartQuote'
import { useForm } from '@/composables/useForm'
import { auth } from '@/stores/auth'
import { cart } from '@/stores/cart'
import { rupiah } from '@/utils/format'
import AlertMessage from '@/components/AlertMessage.vue'
import FormField from '@/components/FormField.vue'
import OrderSummary from '@/components/OrderSummary.vue'

const router = useRouter()
const { quote, loading, error, refresh } = useCartQuote()

const methods = [
  { value: 'transfer', label: 'Transfer Bank', note: 'Virtual Account — terkonfirmasi otomatis (simulasi).' },
  { value: 'e-wallet', label: 'E-Wallet', note: 'GoPay / OVO / DANA — terkonfirmasi otomatis (simulasi).' },
  { value: 'cod', label: 'Bayar di Tempat (COD)', note: 'Bayar tunai saat pesanan diterima.' },
]

const form = useForm({
  shipping_address: auth.state.user?.address ?? '',
  payment_method: 'transfer',
  notes: '',
})

// Error per item dari backend (mis. "items.0": "Stok tersisa 2.")
const itemErrors = computed(() =>
  Object.entries(form.errors.value)
    .filter(([key]) => key.startsWith('items.'))
    .map(([key, message]) => `${cart.state.items[Number(key.split('.')[1])]?.name ?? 'Item'}: ${message}`),
)

function placeOrder() {
  if (loading.value || !quote.value?.valid) return
  form.submit((fields) => accountApi.checkout({ ...fields, items: cart.payload() }), {
    onSuccess: ({ data }) => {
      cart.clear()
      router.replace({ name: 'account.order', params: { id: data.id }, query: { baru: 1 } })
    },
  })
}
</script>

<template>
  <div class="mx-auto max-w-6xl px-4 py-10 sm:px-6">
    <h1 class="page-title">Checkout</h1>

    <div v-if="!cart.state.items.length" class="mt-8">
      <AlertMessage tone="info">Keranjang Anda kosong. <RouterLink :to="{ name: 'catalog' }" class="font-semibold underline">Belanja dulu</RouterLink>.</AlertMessage>
    </div>

    <form v-else class="mt-8 grid gap-8 lg:grid-cols-3" novalidate @submit.prevent="placeOrder">
      <div class="space-y-6 lg:col-span-2">
        <AlertMessage v-if="form.message.value && !itemErrors.length">{{ form.message.value }}</AlertMessage>
        <AlertMessage v-if="itemErrors.length">
          <p class="font-semibold">Beberapa item perlu diperbaiki:</p>
          <ul class="mt-1 list-disc pl-5"><li v-for="msg in itemErrors" :key="msg">{{ msg }}</li></ul>
          <RouterLink :to="{ name: 'cart' }" class="mt-2 inline-block font-semibold underline">Kembali ke keranjang</RouterLink>
        </AlertMessage>

        <section class="card p-6">
          <h2 class="mb-4 font-semibold">Alamat pengiriman</h2>
          <FormField id="shipping_address" label="Alamat lengkap" required :error="form.errors.value.shipping_address" hint="Jalan, nomor rumah, kota, provinsi, kode pos.">
            <textarea id="shipping_address" :aria-describedby="form.errors.value.shipping_address ? 'shipping_address-error' : 'shipping_address-hint'" v-model="form.fields.shipping_address" rows="3" class="input" :aria-invalid="!!form.errors.value.shipping_address" required />
          </FormField>
          <FormField id="notes" class="mt-4" label="Catatan untuk penjual" :error="form.errors.value.notes">
            <textarea id="notes" :aria-describedby="form.errors.value.notes ? 'notes-error' : undefined" :aria-invalid="!!form.errors.value.notes" v-model="form.fields.notes" rows="2" class="input" maxlength="500" placeholder="Opsional" />
          </FormField>
        </section>

        <fieldset class="card p-6">
          <legend class="sr-only">Metode pembayaran</legend>
          <h2 class="mb-4 font-semibold" aria-hidden="true">Metode pembayaran</h2>
          <div class="space-y-3">
            <label
              v-for="method in methods"
              :key="method.value"
              class="flex cursor-pointer items-start gap-3 rounded-lg border p-4 transition"
              :class="form.fields.payment_method === method.value ? 'border-brand-600 bg-brand-50' : 'border-stone-200 hover:border-stone-300'"
            >
              <input v-model="form.fields.payment_method" type="radio" name="payment_method" :value="method.value" class="mt-1 accent-brand-600" />
              <span>
                <span class="block text-sm font-semibold">{{ method.label }}</span>
                <span class="block text-sm text-stone-500">{{ method.note }}</span>
              </span>
            </label>
          </div>
          <p v-if="form.errors.value.payment_method" class="mt-2 text-xs text-red-600">{{ form.errors.value.payment_method }}</p>
        </fieldset>
      </div>

      <aside class="card h-fit p-6 lg:sticky lg:top-24">
        <h2 class="mb-4 font-semibold">Pesanan Anda</h2>
        <ul class="mb-4 space-y-3 text-sm">
          <li v-for="(item, index) in cart.state.items" :key="item.key" class="flex justify-between gap-3">
            <span class="min-w-0">
              <span class="line-clamp-1">{{ item.name }} × {{ item.quantity }}</span>
              <span class="text-xs text-stone-500">{{ [item.size, item.color].filter(Boolean).join(' · ') }}</span>
              <span v-if="quote?.lines[index]?.error" class="block text-xs text-red-600">{{ quote.lines[index].error }}</span>
            </span>
            <span class="shrink-0">{{ rupiah((quote?.lines[index]?.price ?? item.price) * item.quantity) }}</span>
          </li>
        </ul>
        <OrderSummary v-if="quote" :subtotal="quote.subtotal" :shipping="quote.shipping_cost" :total="quote.total" />
        <p v-if="loading" role="status" class="text-sm text-stone-600">Memeriksa harga dan stok…</p>
        <AlertMessage v-if="error">
          {{ error.message }} <button type="button" class="underline" @click="refresh">Hitung ulang</button>
        </AlertMessage>
        <RouterLink v-if="quote && !quote.valid" :to="{ name: 'cart' }" class="text-sm font-semibold text-brand-600 underline">Perbaiki isi keranjang</RouterLink>
        <button type="submit" class="btn-primary mt-6 w-full py-3" :disabled="form.submitting.value || loading || !quote?.valid">
          {{ form.submitting.value ? 'Memproses…' : 'Buat pesanan' }}
        </button>
      </aside>
    </form>
  </div>
</template>
