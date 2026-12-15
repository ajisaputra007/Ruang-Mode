<script setup>
import { computed } from 'vue'
import { adminApi } from '@/api'
import { useAsync } from '@/composables/useAsync'
import { formatDate, rupiah } from '@/utils/format'
import LoadingState from '@/components/LoadingState.vue'
import StatusBadge from '@/components/StatusBadge.vue'

const dashboard = useAsync(() => adminApi.dashboard().then((r) => r.data))

const stats = computed(() => {
  const s = dashboard.data.value?.stats
  return s
    ? [
        ['Pendapatan (lunas)', rupiah(s.total_revenue)],
        ['Total pesanan', s.total_orders],
        ['Produk', s.total_products],
        ['Pelanggan', s.total_customers],
      ]
    : []
})
const maxCategory = computed(() => Math.max(1, ...(dashboard.data.value?.top_categories.map((c) => c.products_count) ?? [])))
</script>

<template>
  <LoadingState :loading="dashboard.loading.value" :error="dashboard.error.value" @retry="dashboard.run()">
    <div v-if="dashboard.data.value" class="space-y-6">
      <div class="grid grid-cols-2 gap-4 lg:grid-cols-4">
        <div v-for="[label, value] in stats" :key="label" class="card min-w-0 p-4">
          <p class="text-sm text-stone-500">{{ label }}</p>
          <p class="mt-1 break-words text-lg font-semibold text-stone-900 sm:text-2xl">{{ value }}</p>
        </div>
      </div>

      <div class="grid gap-6 lg:grid-cols-3">
        <section class="card min-w-0 lg:col-span-2">
          <div class="flex items-center justify-between p-5 pb-2">
            <h2 class="font-semibold">Pesanan terbaru</h2>
            <RouterLink :to="{ name: 'admin.orders' }" class="text-sm text-brand-600 hover:underline">Semua</RouterLink>
          </div>
          <div class="overflow-x-auto">
            <table class="table-base">
              <thead><tr><th>No. Pesanan</th><th>Pelanggan</th><th>Status</th><th class="text-right">Total</th></tr></thead>
              <tbody>
                <tr v-for="order in dashboard.data.value.recent_orders" :key="order.id">
                  <td>
                    <RouterLink :to="{ name: 'admin.orders.show', params: { id: order.id } }" class="font-medium whitespace-nowrap hover:text-brand-600">{{ order.order_number }}</RouterLink>
                    <p class="text-xs text-stone-500">{{ formatDate(order.created_at) }}</p>
                  </td>
                  <td>{{ order.customer?.name }}</td>
                  <td><StatusBadge :value="order.status" :label="order.status_label" /></td>
                  <td class="text-right whitespace-nowrap">{{ rupiah(order.total) }}</td>
                </tr>
              </tbody>
            </table>
          </div>
        </section>

        <div class="space-y-6">
          <section class="card p-5">
            <h2 class="mb-4 font-semibold">Kategori (jumlah produk)</h2>
            <ul class="space-y-3 text-sm">
              <li v-for="category in dashboard.data.value.top_categories" :key="category.id">
                <div class="flex justify-between"><span>{{ category.name }}</span><span class="text-stone-500">{{ category.products_count }}</span></div>
                <div class="mt-1 h-1.5 rounded-full bg-stone-100">
                  <div class="h-full rounded-full bg-brand-500" :style="{ width: `${(category.products_count / maxCategory) * 100}%` }" />
                </div>
              </li>
            </ul>
          </section>

          <section class="card p-5">
            <h2 class="mb-3 font-semibold">Stok menipis</h2>
            <p v-if="!dashboard.data.value.low_stock_products.length" class="text-sm text-stone-500">Semua stok aman.</p>
            <ul v-else class="divide-y divide-stone-100 text-sm">
              <li v-for="product in dashboard.data.value.low_stock_products" :key="product.id" class="flex justify-between py-2">
                <RouterLink :to="{ name: 'admin.products.edit', params: { id: product.id } }" class="hover:text-brand-600">{{ product.name }}</RouterLink>
                <span class="font-semibold" :class="product.stock === 0 ? 'text-red-600' : 'text-amber-700'">{{ product.stock }}</span>
              </li>
            </ul>
          </section>
        </div>
      </div>
    </div>
  </LoadingState>
</template>
