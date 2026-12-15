<script setup>
import { ref, watch } from 'vue'
import { accountApi } from '@/api'
import { useAsync } from '@/composables/useAsync'
import { formatDate, rupiah } from '@/utils/format'
import EmptyState from '@/components/EmptyState.vue'
import LoadingState from '@/components/LoadingState.vue'
import PaginationNav from '@/components/PaginationNav.vue'
import StatusBadge from '@/components/StatusBadge.vue'

const page = ref(1)
const orders = useAsync(() => accountApi.orders({ page: page.value }), { immediate: false })
watch(page, () => orders.run(), { immediate: true })
</script>

<template>
  <div class="mx-auto max-w-4xl px-4 py-10 sm:px-6">
    <h1 class="page-title">Pesanan saya</h1>
    <div class="mt-8">
      <LoadingState :loading="orders.loading.value" :error="orders.error.value" @retry="orders.run()">
        <EmptyState v-if="orders.data.value && !orders.data.value.data.length" title="Belum ada pesanan" description="Pesanan yang Anda buat akan muncul di sini.">
          <RouterLink :to="{ name: 'catalog' }" class="btn-primary">Mulai belanja</RouterLink>
        </EmptyState>
        <template v-else-if="orders.data.value">
          <ul class="space-y-3">
            <li v-for="order in orders.data.value.data" :key="order.id">
              <RouterLink :to="{ name: 'account.order', params: { id: order.id } }" class="card flex flex-wrap items-center gap-x-6 gap-y-2 p-4 hover:border-stone-300">
                <div class="min-w-40 flex-1">
                  <p class="font-semibold">{{ order.order_number }}</p>
                  <p class="text-sm text-stone-500">{{ formatDate(order.created_at) }} · {{ order.items_count }} produk</p>
                </div>
                <div class="flex gap-2">
                  <StatusBadge :value="order.status" :label="order.status_label" />
                  <StatusBadge :value="order.payment_status" :label="order.payment_status_label" />
                </div>
                <p class="w-full font-semibold sm:w-auto sm:text-right">{{ rupiah(order.total) }}</p>
              </RouterLink>
            </li>
          </ul>
          <PaginationNav :meta="orders.data.value.meta" @change="(p) => (page = p)" />
        </template>
      </LoadingState>
    </div>
  </div>
</template>
