<script setup>
import { rupiah } from '@/utils/format'

defineProps({
  subtotal: { type: Number, required: true },
  shipping: { type: Number, required: true },
  discount: { type: Number, default: 0 },
  total: { type: Number, required: true },
  shippingPending: Boolean,
  shippingPendingLabel: { type: String, default: 'Dihitung saat checkout' },
  shippingNote: { type: String, default: '' },
})
</script>

<template>
  <dl class="space-y-2 text-sm">
    <div class="flex justify-between"><dt class="text-stone-500">Subtotal</dt><dd class="font-medium">{{ rupiah(subtotal) }}</dd></div>
    <div class="flex justify-between gap-3">
      <dt class="text-stone-500">
        Ongkos kirim
        <span v-if="shippingNote && !shippingPending" class="block text-xs text-stone-400">{{ shippingNote }}</span>
      </dt>
      <dd v-if="shippingPending" class="text-right font-medium text-stone-500">{{ shippingPendingLabel }}</dd>
      <dd v-else class="shrink-0 font-medium">{{ rupiah(shipping) }}</dd>
    </div>
    <div v-if="discount" class="flex justify-between"><dt class="text-stone-500">Diskon</dt><dd class="font-medium text-emerald-700">−{{ rupiah(discount) }}</dd></div>
    <div class="flex justify-between border-t border-stone-200 pt-3 text-base"><dt class="font-semibold">Total</dt><dd class="font-semibold text-stone-900">{{ rupiah(total) }}</dd></div>
  </dl>
</template>
