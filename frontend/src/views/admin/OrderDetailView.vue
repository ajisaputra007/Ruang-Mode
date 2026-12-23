<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { adminApi } from '@/api'
import { useAsync } from '@/composables/useAsync'
import { toast } from '@/stores/toast'
import { confirmAndRun } from '@/utils/actions'
import { formatDateTime, formatEtd, formatGram } from '@/utils/format'
import LoadingState from '@/components/LoadingState.vue'
import OrderItemsTable from '@/components/OrderItemsTable.vue'
import OrderSummary from '@/components/OrderSummary.vue'
import OrderTimeline from '@/components/OrderTimeline.vue'
import StatusBadge from '@/components/StatusBadge.vue'

const props = defineProps({ id: { type: Number, required: true } })
const router = useRouter()
const order = useAsync(() => adminApi.orders.get(props.id).then((r) => r.data))
const busy = ref(false)

/** Tombol aksi hanya menampilkan transisi yang diizinkan backend (allowed_statuses). */
async function change(kind, option) {
  const verb = kind === 'status' ? 'Ubah status menjadi' : 'Ubah pembayaran menjadi'
  const warning = option.value === 'cancelled' ? ' Stok produk akan dikembalikan.' : ''
  if (!window.confirm(`${verb} "${option.label}"?${warning}`)) return

  busy.value = true
  try {
    const call = kind === 'status' ? adminApi.orders.updateStatus : adminApi.orders.updatePayment
    order.data.value = (await call(props.id, option.value)).data
    toast.success('Pesanan diperbarui.')
  } catch (e) {
    toast.error(e.message)
  } finally {
    busy.value = false
  }
}

async function remove() {
  const done = await confirmAndRun('Hapus pesanan ini secara permanen?', () => adminApi.orders.remove(props.id), 'Pesanan dihapus.')
  if (done) router.push({ name: 'admin.orders' })
}
</script>

<template>
  <RouterLink :to="{ name: 'admin.orders' }" class="text-sm text-stone-500 hover:text-brand-600">← Semua pesanan</RouterLink>

  <LoadingState :loading="order.loading.value" :error="order.error.value" @retry="order.run()">
    <div v-if="order.data.value" class="mt-4 space-y-6">
      <div class="flex flex-wrap items-start justify-between gap-4">
        <div>
          <h1 class="page-title">{{ order.data.value.order_number }}</h1>
          <p class="mt-1 text-sm text-stone-500">{{ formatDateTime(order.data.value.created_at) }}</p>
        </div>
        <div class="flex gap-2">
          <StatusBadge :value="order.data.value.status" :label="order.data.value.status_label" />
          <StatusBadge :value="order.data.value.payment_status" :label="order.data.value.payment_status_label" />
        </div>
      </div>

      <div class="card p-6"><OrderTimeline :status="order.data.value.status" /></div>

      <div class="grid gap-6 lg:grid-cols-3">
        <div class="min-w-0 space-y-6 lg:col-span-2">
          <section class="card p-2"><OrderItemsTable :items="order.data.value.items" /></section>
          <section class="card grid gap-5 p-6 text-sm sm:grid-cols-2">
            <div>
              <p class="text-stone-500">Pelanggan</p>
              <p class="font-medium">{{ order.data.value.customer.name }}</p>
              <p>{{ order.data.value.customer.email }}</p>
              <p>{{ order.data.value.customer.phone }}</p>
            </div>
            <div>
              <p class="text-stone-500">Alamat pengiriman</p>
              <p class="whitespace-pre-line">{{ order.data.value.shipping_address || '-' }}</p>
              <div v-if="order.data.value.shipping_courier" class="mt-2">
                <p class="font-medium">{{ order.data.value.shipping_courier.toUpperCase() }} · {{ order.data.value.shipping_service }}</p>
                <p v-if="order.data.value.shipping_etd" class="text-xs text-stone-500">Estimasi {{ formatEtd(order.data.value.shipping_etd) }}</p>
                <p v-if="order.data.value.shipping_destination_label" class="text-xs text-stone-500">Tujuan: {{ order.data.value.shipping_destination_label }}</p>
                <p v-if="order.data.value.shipping_weight" class="text-xs text-stone-500">Berat paket {{ formatGram(order.data.value.shipping_weight) }}</p>
              </div>
            </div>
            <div>
              <p class="text-stone-500">Pembayaran</p>
              <p class="font-medium">{{ order.data.value.payment_method_label }}</p>
              <p v-if="order.data.value.payment_reference" class="font-mono text-xs">{{ order.data.value.payment_reference }}</p>
              <p v-if="order.data.value.midtrans_payment_type_label" class="text-xs text-stone-500">Metode: {{ order.data.value.midtrans_payment_type_label }}</p>
              <p v-if="order.data.value.midtrans_transaction_status_label" class="text-xs text-stone-500">Status Midtrans: {{ order.data.value.midtrans_transaction_status_label }}</p>
              <p v-if="order.data.value.midtrans_transaction_id" class="font-mono text-xs text-stone-500">ID Transaksi: {{ order.data.value.midtrans_transaction_id }}</p>
              <p v-if="order.data.value.paid_at" class="text-xs text-stone-500">Dibayar: {{ formatDateTime(order.data.value.paid_at) }}</p>
            </div>
            <div v-if="order.data.value.notes">
              <p class="text-stone-500">Catatan</p>
              <p class="whitespace-pre-line">{{ order.data.value.notes }}</p>
            </div>
          </section>
        </div>

        <aside class="space-y-6">
          <section class="card p-6">
            <OrderSummary :subtotal="order.data.value.subtotal" :shipping="order.data.value.shipping_cost" :discount="order.data.value.discount" :total="order.data.value.total" />
          </section>

          <section class="card space-y-4 p-6">
            <div>
              <h2 class="mb-2 text-sm font-semibold">Status pesanan</h2>
              <div v-if="order.data.value.allowed_statuses.length" class="flex flex-wrap gap-2">
                <button
                  v-for="option in order.data.value.allowed_statuses"
                  :key="option.value"
                  type="button"
                  :class="option.value === 'cancelled' ? 'btn-danger btn-sm' : 'btn-primary btn-sm'"
                  :disabled="busy"
                  @click="change('status', option)"
                >
                  {{ option.value === 'cancelled' ? 'Batalkan' : `Tandai ${option.label}` }}
                </button>
              </div>
              <p v-else class="text-sm text-stone-500">Status akhir — tidak dapat diubah lagi.</p>
            </div>

            <div>
              <h2 class="mb-2 text-sm font-semibold">Pembayaran</h2>
              <div v-if="order.data.value.allowed_payment_statuses.length" class="flex flex-wrap gap-2">
                <button v-for="option in order.data.value.allowed_payment_statuses" :key="option.value" type="button" class="btn-secondary btn-sm" :disabled="busy" @click="change('payment', option)">
                  Tandai {{ option.label }}
                </button>
              </div>
              <p v-else class="text-sm text-stone-500">Tidak ada aksi pembayaran.</p>
            </div>

            <div v-if="order.data.value.status === 'cancelled'" class="border-t border-stone-100 pt-4">
              <button type="button" class="btn-danger btn-sm" :disabled="busy" @click="remove">Hapus pesanan</button>
            </div>
          </section>
        </aside>
      </div>
    </div>
  </LoadingState>
</template>
