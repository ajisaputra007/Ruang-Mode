<script setup>
import { rupiah } from '@/utils/format'

defineProps({ items: { type: Array, required: true } })
</script>

<template>
  <div class="overflow-x-auto">
    <table class="table-base">
      <thead>
        <tr><th>Produk</th><th class="text-right">Harga</th><th class="text-right">Qty</th><th class="text-right">Subtotal</th></tr>
      </thead>
      <tbody>
        <tr v-for="item in items" :key="item.id">
          <td>
            <p class="font-medium">{{ item.product_name }}</p>
            <p class="text-xs text-stone-500">{{ [item.size, item.color].filter(Boolean).join(' · ') }}</p>
          </td>
          <td class="text-right whitespace-nowrap">{{ rupiah(item.price) }}</td>
          <td class="text-right">{{ item.quantity }}</td>
          <td class="text-right font-medium whitespace-nowrap">{{ rupiah(item.subtotal) }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>
