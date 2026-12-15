<script setup>
import { ref, watch } from 'vue'
import { adminApi } from '@/api'
import { useAsync } from '@/composables/useAsync'
import { useQueryFilters } from '@/composables/useQueryFilters'
import { formatDateTime, rupiah } from '@/utils/format'
import EmptyState from '@/components/EmptyState.vue'
import LoadingState from '@/components/LoadingState.vue'
import PaginationNav from '@/components/PaginationNav.vue'
import StatusBadge from '@/components/StatusBadge.vue'

const { filters, update } = useQueryFilters({ search: '', status: '', payment_status: '' })
const search = ref(filters.value.search)
const list = useAsync(() => adminApi.orders.list(filters.value), { immediate: false })
watch(filters, () => list.run(), { immediate: true })

const statuses = { pending: 'Menunggu', processing: 'Diproses', shipped: 'Dikirim', completed: 'Selesai', cancelled: 'Dibatalkan' }
const paymentStatuses = { unpaid: 'Belum Bayar', paid: 'Sudah Bayar', refunded: 'Dikembalikan' }
</script>

<template>
  <div class="mb-5 flex flex-wrap items-center gap-3">
    <form class="min-w-48 flex-1" role="search" @submit.prevent="update({ search })">
      <label for="search" class="sr-only">Cari pesanan</label>
      <input id="search" v-model="search" type="search" placeholder="No. pesanan atau nama pelanggan…" class="input max-w-sm" />
    </form>
    <label for="status" class="sr-only">Status pesanan</label>
    <select id="status" class="input w-auto" :value="filters.status" @change="update({ status: $event.target.value })">
      <option value="">Semua status</option>
      <option v-for="(label, value) in statuses" :key="value" :value="value">{{ label }}</option>
    </select>
    <label for="payment" class="sr-only">Status pembayaran</label>
    <select id="payment" class="input w-auto" :value="filters.payment_status" @change="update({ payment_status: $event.target.value })">
      <option value="">Semua pembayaran</option>
      <option v-for="(label, value) in paymentStatuses" :key="value" :value="value">{{ label }}</option>
    </select>
    <RouterLink :to="{ name: 'admin.orders.create' }" class="btn-primary">Buat pesanan</RouterLink>
  </div>

  <LoadingState :loading="list.loading.value" :error="list.error.value" @retry="list.run()">
    <template v-if="list.data.value">
      <EmptyState v-if="!list.data.value.data.length" title="Pesanan tidak ditemukan" />
      <div v-else class="card overflow-x-auto">
        <table class="table-base">
          <thead><tr><th>No. Pesanan</th><th>Pelanggan</th><th>Metode</th><th>Status</th><th>Pembayaran</th><th class="text-right">Total</th></tr></thead>
          <tbody>
            <tr v-for="order in list.data.value.data" :key="order.id" class="hover:bg-stone-50">
              <td>
                <RouterLink :to="{ name: 'admin.orders.show', params: { id: order.id } }" class="font-medium whitespace-nowrap text-stone-900 hover:text-brand-600">{{ order.order_number }}</RouterLink>
                <p class="text-xs text-stone-500">{{ formatDateTime(order.created_at) }}</p>
              </td>
              <td>{{ order.customer?.name }}</td>
              <td class="whitespace-nowrap">{{ order.payment_method_label }}</td>
              <td><StatusBadge :value="order.status" :label="order.status_label" /></td>
              <td><StatusBadge :value="order.payment_status" :label="order.payment_status_label" /></td>
              <td class="text-right font-medium whitespace-nowrap">{{ rupiah(order.total) }}</td>
            </tr>
          </tbody>
        </table>
      </div>
      <PaginationNav :meta="list.data.value.meta" @change="(page) => update({ page })" />
    </template>
  </LoadingState>
</template>
