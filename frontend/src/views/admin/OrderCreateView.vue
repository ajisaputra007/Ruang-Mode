<script setup>
import { computed, onScopeDispose, ref, watch } from 'vue'
import { useRouter } from 'vue-router'
import { adminApi, catalogApi } from '@/api'
import { useAsync } from '@/composables/useAsync'
import { useForm } from '@/composables/useForm'
import { rupiah } from '@/utils/format'
import AlertMessage from '@/components/AlertMessage.vue'
import FormField from '@/components/FormField.vue'
import OrderSummary from '@/components/OrderSummary.vue'

const router = useRouter()

const customerSearch = ref('')
const customers = useAsync(() => adminApi.customers.list({ search: customerSearch.value, per_page: 50 }).then((r) => r.data))
let searchTimer
watch(customerSearch, () => {
  clearTimeout(searchTimer)
  searchTimer = setTimeout(() => customers.run(), 300)
})

onScopeDispose(() => clearTimeout(searchTimer))

const products = useAsync(() => adminApi.products.list({ status: 'active', per_page: 100 }).then((r) => r.data))
const productById = computed(() => new Map((products.data.value ?? []).map((p) => [p.id, p])))

const newLine = () => ({ product_id: '', quantity: 1, size: null, color: null })
const form = useForm({ user_id: '', payment_method: 'cod', shipping_address: '', notes: '', shipping_cost: 15000, discount: 0, items: [newLine()] })

function onProductChange(line) {
  const product = productById.value.get(line.product_id)
  line.size = product?.sizes.length === 1 ? product.sizes[0] : null
  line.color = product?.colors.length === 1 ? product.colors[0] : null
}

function onCustomerChange() {
  const customer = customers.data.value?.find((c) => c.id === form.fields.user_id)
  form.fields.shipping_address = customer?.address ?? ''
}

// Pratinjau harga & stok dari backend (endpoint yang sama dengan keranjang pelanggan).
const selectedItems = computed(() => form.fields.items.filter((line) => line.product_id))
const preview = useAsync(async () => {
  if (!selectedItems.value.length) return null
  return (await catalogApi.quote(selectedItems.value)).data
}, { immediate: false })
watch(selectedItems, () => preview.run(), { deep: true })
const quote = computed(() => preview.loading.value || preview.error.value ? null : preview.data.value)
const lineError = (line) => {
  const index = form.fields.items.filter((l) => l.product_id).indexOf(line)
  return index >= 0 ? quote.value?.lines[index]?.error : null
}
const total = computed(() => Math.max(0, (quote.value?.subtotal ?? 0) + Number(form.fields.shipping_cost || 0) - Number(form.fields.discount || 0)))

const itemErrors = computed(() => Object.entries(form.errors.value).filter(([k]) => k.startsWith('items')).map(([, m]) => m))

function save() {
  if (!quote.value?.valid) return
  form.submit(
    (fields) => adminApi.orders.create({ ...fields, items: fields.items.filter((l) => l.product_id) }),
    { successMessage: 'Pesanan dibuat dan stok dikurangi.', onSuccess: ({ data }) => router.push({ name: 'admin.orders.show', params: { id: data.id } }) },
  )
}
</script>

<template>
  <form class="grid gap-6 lg:grid-cols-3" novalidate @submit.prevent="save">
    <div class="space-y-6 lg:col-span-2">
      <AlertMessage v-if="form.message.value">
        {{ form.message.value }}
        <ul v-if="itemErrors.length" class="mt-1 list-disc pl-5"><li v-for="m in itemErrors" :key="m">{{ m }}</li></ul>
      </AlertMessage>

      <section class="card space-y-4 p-6">
        <h2 class="font-semibold">Pelanggan</h2>
        <div class="grid gap-4 sm:grid-cols-2">
          <FormField id="customer-search" label="Cari pelanggan">
            <input id="customer-search" v-model="customerSearch" type="search" class="input" placeholder="Nama atau email…" />
          </FormField>
          <FormField id="user_id" label="Pilih pelanggan" required :error="form.errors.value.user_id">
            <select id="user_id" :aria-describedby="form.errors.value.user_id ? 'user_id-error' : undefined" v-model="form.fields.user_id" class="input" :aria-invalid="!!form.errors.value.user_id" @change="onCustomerChange">
              <option value="" disabled>{{ customers.loading.value ? 'Memuat…' : 'Pilih pelanggan' }}</option>
              <option v-for="c in customers.data.value ?? []" :key="c.id" :value="c.id">{{ c.name }} — {{ c.email }}</option>
            </select>
          </FormField>
        </div>
        <FormField id="shipping_address" label="Alamat pengiriman" :error="form.errors.value.shipping_address" hint="Kosongkan untuk memakai alamat di profil pelanggan.">
          <textarea id="shipping_address" :aria-describedby="form.errors.value.shipping_address ? 'shipping_address-error' : 'shipping_address-hint'" :aria-invalid="!!form.errors.value.shipping_address" v-model="form.fields.shipping_address" rows="2" class="input" />
        </FormField>
      </section>

      <section class="card space-y-4 p-6">
        <h2 class="font-semibold">Produk</h2>
        <div v-for="(line, index) in form.fields.items" :key="index" class="grid gap-3 rounded-lg border border-stone-200 p-4 sm:grid-cols-12">
          <div class="sm:col-span-5">
            <label :for="`product-${index}`" class="mb-1 block text-xs font-medium text-stone-600">Produk</label>
            <select :id="`product-${index}`" v-model="line.product_id" class="input" @change="onProductChange(line)">
              <option value="">Pilih produk</option>
              <option v-for="p in products.data.value ?? []" :key="p.id" :value="p.id" :disabled="p.stock === 0">{{ p.name }} — {{ rupiah(p.effective_price) }} (stok {{ p.stock }})</option>
            </select>
          </div>
          <div class="sm:col-span-2">
            <label :for="`qty-${index}`" class="mb-1 block text-xs font-medium text-stone-600">Jumlah</label>
            <input :id="`qty-${index}`" v-model.number="line.quantity" type="number" min="1" class="input" />
          </div>
          <div class="sm:col-span-2">
            <label :for="`size-${index}`" class="mb-1 block text-xs font-medium text-stone-600">Ukuran</label>
            <select :id="`size-${index}`" v-model="line.size" class="input" :disabled="!productById.get(line.product_id)?.sizes.length">
              <option :value="null">—</option>
              <option v-for="s in productById.get(line.product_id)?.sizes ?? []" :key="s" :value="s">{{ s }}</option>
            </select>
          </div>
          <div class="sm:col-span-2">
            <label :for="`color-${index}`" class="mb-1 block text-xs font-medium text-stone-600">Warna</label>
            <select :id="`color-${index}`" v-model="line.color" class="input" :disabled="!productById.get(line.product_id)?.colors.length">
              <option :value="null">—</option>
              <option v-for="c in productById.get(line.product_id)?.colors ?? []" :key="c" :value="c">{{ c }}</option>
            </select>
          </div>
          <div class="flex items-end sm:col-span-1">
            <button type="button" class="btn-danger btn-sm w-full" :disabled="form.fields.items.length === 1" aria-label="Hapus baris" @click="form.fields.items.splice(index, 1)">✕</button>
          </div>
          <p v-if="lineError(line)" class="text-sm text-red-600 sm:col-span-12">{{ lineError(line) }}</p>
        </div>
        <button type="button" class="btn-secondary btn-sm" @click="form.fields.items.push(newLine())">+ Tambah produk</button>
      </section>
    </div>

    <aside class="card h-fit space-y-4 p-6">
      <FormField id="payment_method" label="Metode pembayaran" required :error="form.errors.value.payment_method">
        <select id="payment_method" :aria-describedby="form.errors.value.payment_method ? 'payment_method-error' : undefined" :aria-invalid="!!form.errors.value.payment_method" v-model="form.fields.payment_method" class="input">
          <option value="transfer">Transfer Bank</option>
          <option value="e-wallet">E-Wallet</option>
          <option value="cod">COD</option>
        </select>
      </FormField>
      <div class="grid grid-cols-2 gap-3">
        <FormField id="shipping_cost" label="Ongkir" :error="form.errors.value.shipping_cost">
          <input id="shipping_cost" :aria-describedby="form.errors.value.shipping_cost ? 'shipping_cost-error' : undefined" :aria-invalid="!!form.errors.value.shipping_cost" v-model.number="form.fields.shipping_cost" type="number" min="0" step="1000" class="input" />
        </FormField>
        <FormField id="discount" label="Diskon" :error="form.errors.value.discount">
          <input id="discount" :aria-describedby="form.errors.value.discount ? 'discount-error' : undefined" :aria-invalid="!!form.errors.value.discount" v-model.number="form.fields.discount" type="number" min="0" step="1000" class="input" />
        </FormField>
      </div>
      <FormField id="notes" label="Catatan">
        <textarea id="notes" v-model="form.fields.notes" rows="2" class="input" />
      </FormField>
      <AlertMessage v-if="preview.error.value">
        {{ preview.error.value.message }} <button type="button" class="underline" @click="preview.run()">Hitung ulang</button>
      </AlertMessage>
      <p v-else-if="preview.loading.value" role="status" class="text-sm text-stone-600">Memeriksa harga dan stok…</p>
      <OrderSummary v-if="quote" :subtotal="quote?.subtotal ?? 0" :shipping="Number(form.fields.shipping_cost) || 0" :discount="Number(form.fields.discount) || 0" :total="total" />
      <p class="text-xs text-stone-500">Pesanan manual dibuat dengan status Menunggu / Belum Bayar.</p>
      <button type="submit" class="btn-primary w-full" :disabled="form.submitting.value || !quote?.valid">Buat pesanan</button>
    </aside>
  </form>
</template>
