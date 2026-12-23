<script setup>
import { computed, ref, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { accountApi, paymentApi } from '@/api'
import { useAsync } from '@/composables/useAsync'
import { loadSnap } from '@/utils/midtrans'
import { formatDateTime, formatEtd, formatGram, rupiah } from '@/utils/format'
import AlertMessage from '@/components/AlertMessage.vue'
import LoadingState from '@/components/LoadingState.vue'
import OrderItemsTable from '@/components/OrderItemsTable.vue'
import OrderSummary from '@/components/OrderSummary.vue'
import OrderTimeline from '@/components/OrderTimeline.vue'
import StatusBadge from '@/components/StatusBadge.vue'

const props = defineProps({ id: { type: Number, required: true } })
const route = useRoute()
const router = useRouter()
const order = useAsync(() => accountApi.order(props.id).then((r) => r.data))
const paymentConfig = useAsync(() => paymentApi.config().then((r) => r.data))

const paymentBusy = ref(false)
const syncing = ref(false)
const paymentNotice = ref(null)

const current = computed(() => order.data.value)
const isMidtrans = computed(() => current.value?.payment_method === 'midtrans')
const canPay = computed(() => {
  const o = current.value
  return isMidtrans.value && o.payment_status === 'unpaid' && o.status !== 'cancelled'
})
const paymentAvailable = computed(() => !paymentConfig.loading.value && !!paymentConfig.data.value?.enabled)

function setNotice(tone, text) {
  paymentNotice.value = { tone, text }
}

/** Minta backend mengecek status langsung ke Midtrans (aman meski webhook belum sampai). */
async function syncPayment(fallback = '') {
  if (syncing.value) return
  syncing.value = true
  try {
    const { data } = await accountApi.syncPayment(props.id)
    order.data.value = data
    if (data.payment_status === 'paid') {
      setNotice('success', 'Pembayaran berhasil dikonfirmasi. Pesanan Anda sedang diproses.')
    } else if (data.payment_status === 'refunded') {
      setNotice('info', 'Pembayaran pesanan ini telah dikembalikan.')
    } else if (data.status === 'cancelled') {
      setNotice('error', 'Transaksi Midtrans kedaluwarsa atau dibatalkan. Silakan buat pesanan baru.')
    } else {
      setNotice(
        'info',
        fallback || 'Pembayaran belum diterima. Jika Anda sudah membayar, tunggu beberapa saat lalu klik "Cek status pembayaran".',
      )
    }
  } catch (e) {
    setNotice('error', e.message)
  } finally {
    syncing.value = false
  }
}

/** Buka popup Midtrans Snap untuk token pesanan ini. */
async function openSnap() {
  if (paymentBusy.value || !canPay.value) return
  paymentBusy.value = true
  paymentNotice.value = null
  let finished = false

  try {
    const config = paymentConfig.data.value
    if (!config?.enabled) {
      throw new Error(config?.message || 'Integrasi Midtrans belum aktif.')
    }

    let token = order.data.value.midtrans_snap_token
    if (!token) {
      const { data } = await accountApi.createPayment(props.id)
      order.data.value = data
      token = data.midtrans_snap_token
    }
    if (!token) throw new Error('Token pembayaran Midtrans belum tersedia.')

    const snap = await loadSnap(config.snap_js_url, config.client_key)
    snap.pay(token, {
      onSuccess: () => {
        finished = true
        paymentBusy.value = false
        syncPayment('Pembayaran Anda sedang diproses. Klik "Cek status pembayaran" untuk memperbarui status.')
      },
      onPending: () => {
        finished = true
        paymentBusy.value = false
        syncPayment('Pembayaran Anda menunggu penyelesaian. Selesaikan pembayaran sesuai instruksi Midtrans.')
      },
      onError: async (result) => {
        finished = true
        paymentBusy.value = false
        const message = result?.status_message || 'Pembayaran gagal. Silakan coba lagi.'
        await syncPayment()
        if (order.data.value?.payment_status !== 'paid') setNotice('error', message)
      },
      onClose: () => {
        if (finished) return
        paymentBusy.value = false
        syncPayment('Jendela pembayaran ditutup. Jika Anda sudah membayar, klik "Cek status pembayaran".')
      },
    })
  } catch (e) {
    paymentBusy.value = false
    setNotice('error', e.message || 'Gagal membuka jendela pembayaran Midtrans.')
  }
}

// Setelah checkout Midtrans, buka Snap otomatis sekali lalu bersihkan query ?bayar=1.
let autoOpened = false
watch(
  () => [order.loading.value, current.value?.id, paymentConfig.loading.value, route.query.bayar],
  () => {
    if (autoOpened || !route.query.bayar) return
    if (order.loading.value || paymentConfig.loading.value) return
    if (!current.value || !canPay.value || !paymentAvailable.value) return

    autoOpened = true
    const query = { ...route.query }
    delete query.bayar
    router.replace({ name: route.name, params: route.params, query })
    openSnap()
  },
  { immediate: true },
)
</script>

<template>
  <div class="mx-auto max-w-4xl px-4 py-10 sm:px-6">
    <RouterLink :to="{ name: 'account.orders' }" class="text-sm text-stone-500 hover:text-brand-600">← Semua pesanan</RouterLink>

    <LoadingState :loading="order.loading.value" :error="order.error.value" @retry="order.run()">
      <template v-if="order.data.value">
        <AlertMessage v-if="route.query.baru" :tone="current.payment_status === 'paid' ? 'success' : 'info'" class="mt-6">
          Pesanan berhasil dibuat.
          <template v-if="current.payment_status === 'paid'">Pembayaran terkonfirmasi dan pesanan sedang diproses.</template>
          <template v-else-if="current.payment_method === 'midtrans'">Selesaikan pembayaran melalui Midtrans agar pesanan segera diproses.</template>
          <template v-else>Siapkan pembayaran tunai saat pesanan tiba.</template>
        </AlertMessage>

        <div class="mt-6 flex flex-wrap items-start justify-between gap-4">
          <div>
            <h1 class="page-title">{{ current.order_number }}</h1>
            <p class="mt-1 text-sm text-stone-500">{{ formatDateTime(current.created_at) }}</p>
          </div>
          <div class="flex gap-2">
            <StatusBadge :value="current.status" :label="current.status_label" />
            <StatusBadge :value="current.payment_status" :label="current.payment_status_label" />
          </div>
        </div>

        <section v-if="isMidtrans" class="card mt-6 p-6">
          <div class="flex flex-wrap items-start justify-between gap-4">
            <div>
              <h2 class="font-semibold">Pembayaran Midtrans</h2>
              <p class="mt-1 text-sm text-stone-500">
                Total tagihan: <span class="font-semibold text-stone-800">{{ rupiah(current.total) }}</span>
              </p>
              <p v-if="current.midtrans_transaction_status_label" class="mt-1 text-sm text-stone-500">
                Status transaksi: {{ current.midtrans_transaction_status_label }}
              </p>
            </div>
            <div v-if="canPay" class="flex flex-wrap gap-2">
              <button type="button" class="btn-primary" :disabled="paymentBusy || syncing || !paymentAvailable" @click="openSnap">
                {{ paymentBusy ? 'Membuka…' : current.midtrans_transaction_status ? 'Lanjutkan pembayaran' : 'Bayar sekarang' }}
              </button>
              <button type="button" class="btn-secondary" :disabled="syncing || paymentBusy" @click="syncPayment()">
                {{ syncing ? 'Memeriksa…' : 'Cek status pembayaran' }}
              </button>
            </div>
          </div>

          <p v-if="canPay && paymentAvailable" class="mt-3 text-sm text-stone-500">
            Jendela pembayaran Midtrans Snap akan terbuka. Pilih metode yang tersedia: Virtual Account, e-wallet, kartu kredit/debit, QRIS, atau gerai retail.
          </p>
          <p v-else-if="current.payment_status === 'paid'" class="mt-3 text-sm text-emerald-700">Pembayaran sudah terkonfirmasi.</p>
          <p v-else-if="current.payment_status === 'refunded'" class="mt-3 text-sm text-stone-500">Pembayaran telah dikembalikan.</p>
          <p v-else-if="current.status === 'cancelled'" class="mt-3 text-sm text-stone-500">Pesanan telah dibatalkan sehingga pembayaran tidak dapat dilanjutkan.</p>

          <AlertMessage v-if="paymentNotice" :tone="paymentNotice.tone" class="mt-4">{{ paymentNotice.text }}</AlertMessage>

          <AlertMessage v-if="paymentConfig.error.value" tone="info" class="mt-4">
            Gagal memuat konfigurasi Midtrans: {{ paymentConfig.error.value.message }}.
            <button type="button" class="font-semibold underline" @click="paymentConfig.run()">Muat ulang</button>
          </AlertMessage>
          <AlertMessage v-else-if="canPay && !paymentConfig.loading.value && paymentConfig.data.value && !paymentConfig.data.value.enabled" tone="info" class="mt-4">
            {{ paymentConfig.data.value.message }}
          </AlertMessage>
        </section>

        <div class="card mt-6 p-6"><OrderTimeline :status="current.status" /></div>

        <div class="mt-6 grid gap-6 md:grid-cols-3">
          <section class="card min-w-0 p-2 md:col-span-2"><OrderItemsTable :items="current.items" /></section>
          <section class="card space-y-5 p-6 text-sm">
            <OrderSummary :subtotal="current.subtotal" :shipping="current.shipping_cost" :discount="current.discount" :total="current.total" />
            <div>
              <p class="text-stone-500">Pembayaran</p>
              <p class="font-medium">{{ current.payment_method_label }}</p>
              <p v-if="current.payment_reference" class="font-mono text-xs text-stone-600">{{ current.payment_reference }}</p>
              <p v-if="current.midtrans_payment_type_label" class="text-xs text-stone-500">Metode: {{ current.midtrans_payment_type_label }}</p>
              <p v-if="current.midtrans_transaction_status_label" class="text-xs text-stone-500">Status Midtrans: {{ current.midtrans_transaction_status_label }}</p>
              <p v-if="current.midtrans_transaction_id" class="font-mono text-xs text-stone-600">ID Transaksi: {{ current.midtrans_transaction_id }}</p>
              <p v-if="current.paid_at" class="text-xs text-stone-500">Dibayar: {{ formatDateTime(current.paid_at) }}</p>
            </div>
            <div>
              <p class="text-stone-500">Dikirim ke</p>
              <p class="whitespace-pre-line">{{ current.shipping_address }}</p>
            </div>
            <div v-if="current.shipping_courier">
              <p class="text-stone-500">Pengiriman</p>
              <p class="font-medium">{{ current.shipping_courier.toUpperCase() }} · {{ current.shipping_service }}</p>
              <p v-if="current.shipping_etd" class="text-xs text-stone-500">Estimasi {{ formatEtd(current.shipping_etd) }}</p>
              <p v-if="current.shipping_destination_label" class="text-xs text-stone-500">Tujuan: {{ current.shipping_destination_label }}</p>
              <p v-if="current.shipping_weight" class="text-xs text-stone-500">Berat paket {{ formatGram(current.shipping_weight) }}</p>
            </div>
            <div v-if="current.notes">
              <p class="text-stone-500">Catatan</p>
              <p class="whitespace-pre-line">{{ current.notes }}</p>
            </div>
          </section>
        </div>
      </template>
    </LoadingState>
  </div>
</template>
