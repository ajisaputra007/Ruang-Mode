<script setup>
import { ref, watch } from 'vue'
import { adminApi } from '@/api'
import { useAsync } from '@/composables/useAsync'
import { useQueryFilters } from '@/composables/useQueryFilters'
import { toast } from '@/stores/toast'
import { formatDateTime, rupiah } from '@/utils/format'
import EmptyState from '@/components/EmptyState.vue'
import LoadingState from '@/components/LoadingState.vue'

const { filters, update } = useQueryFilters({ period: 'today' })
const report = useAsync(() => adminApi.report(filters.value.period).then((r) => r.data), { immediate: false })
watch(() => filters.value.period, () => report.run(), { immediate: true })

const periods = [['today', 'Hari ini'], ['monthly', 'Bulan ini'], ['yearly', 'Tahun ini']]
const exporting = ref(false)

async function exportExcel() {
  exporting.value = true
  try {
    await adminApi.exportReport(filters.value.period)
  } catch (e) {
    toast.error(e.message)
  } finally {
    exporting.value = false
  }
}
</script>

<template>
  <div class="mb-6 flex flex-wrap items-center justify-between gap-3">
    <div class="inline-flex rounded-lg border border-stone-300 bg-white p-1" role="group" aria-label="Periode laporan">
      <button
        v-for="[value, label] in periods"
        :key="value"
        type="button"
        class="rounded-md px-4 py-1.5 text-sm font-medium"
        :class="filters.period === value ? 'bg-brand-100 text-brand-700' : 'text-stone-600 hover:text-stone-900'"
        :aria-pressed="filters.period === value"
        @click="update({ period: value })"
      >
        {{ label }}
      </button>
    </div>
    <button type="button" class="btn-secondary" :disabled="exporting" @click="exportExcel">{{ exporting ? 'Menyiapkan…' : 'Ekspor Excel' }}</button>
  </div>

  <LoadingState :loading="report.loading.value" :error="report.error.value" @retry="report.run()">
    <div v-if="report.data.value" class="space-y-6">
      <p class="text-sm text-stone-500">Periode: {{ report.data.value.period_label }} · hanya pesanan berstatus lunas.</p>
      <div class="grid gap-4 sm:grid-cols-3">
        <div class="card p-5"><p class="text-sm text-stone-500">Pendapatan</p><p class="mt-1 text-2xl font-semibold">{{ rupiah(report.data.value.summary.total_revenue) }}</p></div>
        <div class="card p-5"><p class="text-sm text-stone-500">Pesanan lunas</p><p class="mt-1 text-2xl font-semibold">{{ report.data.value.summary.total_orders }}</p></div>
        <div class="card p-5"><p class="text-sm text-stone-500">Rata-rata nilai pesanan</p><p class="mt-1 text-2xl font-semibold">{{ rupiah(report.data.value.summary.average_order_value) }}</p></div>
      </div>

      <div class="grid gap-6 lg:grid-cols-2">
        <section class="card min-w-0 overflow-x-auto">
          <h2 class="p-5 pb-2 font-semibold">Produk terlaris</h2>
          <p v-if="!report.data.value.top_products.length" class="px-5 pb-5 text-sm text-stone-500">Belum ada penjualan.</p>
          <table v-else class="table-base">
            <thead><tr><th>Produk</th><th class="text-right">Terjual</th><th class="text-right">Pendapatan</th></tr></thead>
            <tbody>
              <tr v-for="row in report.data.value.top_products" :key="row.product_id">
                <td>{{ row.product_name }}</td><td class="text-right">{{ row.total_qty }}</td><td class="text-right whitespace-nowrap">{{ rupiah(row.total_revenue) }}</td>
              </tr>
            </tbody>
          </table>
        </section>
        <section class="card min-w-0 overflow-x-auto">
          <h2 class="p-5 pb-2 font-semibold">Kategori terlaris</h2>
          <p v-if="!report.data.value.top_categories.length" class="px-5 pb-5 text-sm text-stone-500">Belum ada penjualan.</p>
          <table v-else class="table-base">
            <thead><tr><th>Kategori</th><th class="text-right">Terjual</th><th class="text-right">Pendapatan</th></tr></thead>
            <tbody>
              <tr v-for="row in report.data.value.top_categories" :key="row.id">
                <td>{{ row.name }}</td><td class="text-right">{{ row.total_qty }}</td><td class="text-right whitespace-nowrap">{{ rupiah(row.total_revenue) }}</td>
              </tr>
            </tbody>
          </table>
        </section>
      </div>

      <section class="card min-w-0 overflow-x-auto">
        <h2 class="p-5 pb-2 font-semibold">Pesanan lunas terbaru</h2>
        <EmptyState v-if="!report.data.value.recent_orders.length" class="m-5" title="Belum ada pesanan lunas pada periode ini" />
        <div v-else class="overflow-x-auto">
          <table class="table-base">
            <thead><tr><th>No. Pesanan</th><th>Pelanggan</th><th>Tanggal</th><th class="text-right">Total</th></tr></thead>
            <tbody>
              <tr v-for="order in report.data.value.recent_orders" :key="order.id">
                <td><RouterLink :to="{ name: 'admin.orders.show', params: { id: order.id } }" class="font-medium whitespace-nowrap hover:text-brand-600">{{ order.order_number }}</RouterLink></td>
                <td>{{ order.customer?.name }}</td>
                <td class="whitespace-nowrap">{{ formatDateTime(order.created_at) }}</td>
                <td class="text-right whitespace-nowrap">{{ rupiah(order.total) }}</td>
              </tr>
            </tbody>
          </table>
        </div>
      </section>

      <section class="card p-5">
        <h2 class="mb-3 font-semibold">Stok menipis</h2>
        <p v-if="!report.data.value.low_stock_products.length" class="text-sm text-stone-500">Semua stok aman.</p>
        <ul v-else class="grid gap-2 text-sm sm:grid-cols-2">
          <li v-for="p in report.data.value.low_stock_products" :key="p.id" class="flex justify-between rounded-lg bg-stone-50 px-3 py-2">
            <span>{{ p.name }}</span><span class="font-semibold" :class="p.stock === 0 ? 'text-red-600' : 'text-amber-700'">{{ p.stock }}</span>
          </li>
        </ul>
      </section>
    </div>
  </LoadingState>
</template>
