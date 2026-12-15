<script setup>
import { useRoute } from 'vue-router'
import { accountApi } from '@/api'
import { useAsync } from '@/composables/useAsync'
import { formatDateTime } from '@/utils/format'
import AlertMessage from '@/components/AlertMessage.vue'
import LoadingState from '@/components/LoadingState.vue'
import OrderItemsTable from '@/components/OrderItemsTable.vue'
import OrderSummary from '@/components/OrderSummary.vue'
import OrderTimeline from '@/components/OrderTimeline.vue'
import StatusBadge from '@/components/StatusBadge.vue'

const props = defineProps({ id: { type: Number, required: true } })
const route = useRoute()
const order = useAsync(() => accountApi.order(props.id).then((r) => r.data))
</script>

<template>
  <div class="mx-auto max-w-4xl px-4 py-10 sm:px-6">
    <RouterLink :to="{ name: 'account.orders' }" class="text-sm text-stone-500 hover:text-brand-600">← Semua pesanan</RouterLink>

    <LoadingState :loading="order.loading.value" :error="order.error.value" @retry="order.run()">
      <template v-if="order.data.value">
        <AlertMessage v-if="route.query.baru" tone="success" class="mt-6">
          Pesanan berhasil dibuat.
          <template v-if="order.data.value.payment_status === 'paid'">Pembayaran terkonfirmasi dan pesanan sedang diproses.</template>
          <template v-else>Siapkan pembayaran tunai saat pesanan tiba.</template>
        </AlertMessage>

        <div class="mt-6 flex flex-wrap items-start justify-between gap-4">
          <div>
            <h1 class="page-title">{{ order.data.value.order_number }}</h1>
            <p class="mt-1 text-sm text-stone-500">{{ formatDateTime(order.data.value.created_at) }}</p>
          </div>
          <div class="flex gap-2">
            <StatusBadge :value="order.data.value.status" :label="order.data.value.status_label" />
            <StatusBadge :value="order.data.value.payment_status" :label="order.data.value.payment_status_label" />
          </div>
        </div>

        <div class="card mt-6 p-6"><OrderTimeline :status="order.data.value.status" /></div>

        <div class="mt-6 grid gap-6 md:grid-cols-3">
          <section class="card min-w-0 p-2 md:col-span-2"><OrderItemsTable :items="order.data.value.items" /></section>
          <section class="card space-y-5 p-6 text-sm">
            <OrderSummary :subtotal="order.data.value.subtotal" :shipping="order.data.value.shipping_cost" :discount="order.data.value.discount" :total="order.data.value.total" />
            <div>
              <p class="text-stone-500">Pembayaran</p>
              <p class="font-medium">{{ order.data.value.payment_method_label }}</p>
              <p v-if="order.data.value.payment_reference" class="font-mono text-xs text-stone-600">{{ order.data.value.payment_reference }}</p>
            </div>
            <div>
              <p class="text-stone-500">Dikirim ke</p>
              <p class="whitespace-pre-line">{{ order.data.value.shipping_address }}</p>
            </div>
            <div v-if="order.data.value.notes">
              <p class="text-stone-500">Catatan</p>
              <p class="whitespace-pre-line">{{ order.data.value.notes }}</p>
            </div>
          </section>
        </div>
      </template>
    </LoadingState>
  </div>
</template>
