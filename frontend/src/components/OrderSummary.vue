<script setup>
import { rupiah } from '@/utils/format'

defineProps({
  subtotal: { type: Number, required: true },
  shipping: { type: Number, required: true },
  discount: { type: Number, default: 0 },
  total: { type: Number, required: true },
})
</script>

<template>
  <dl class="space-y-2 text-sm">
    <div class="flex justify-between"><dt class="text-stone-500">Subtotal</dt><dd class="font-medium">{{ rupiah(subtotal) }}</dd></div>
    <div class="flex justify-between"><dt class="text-stone-500">Ongkos kirim</dt><dd class="font-medium">{{ rupiah(shipping) }}</dd></div>
    <div v-if="discount" class="flex justify-between"><dt class="text-stone-500">Diskon</dt><dd class="font-medium text-emerald-700">−{{ rupiah(discount) }}</dd></div>
    <div class="flex justify-between border-t border-stone-200 pt-3 text-base"><dt class="font-semibold">Total</dt><dd class="font-semibold text-stone-900">{{ rupiah(total) }}</dd></div>
  </dl>
</template>
