<script setup>
import { computed } from 'vue'

const props = defineProps({ value: { type: String, required: true }, label: { type: String, required: true } })

const colors = {
  pending: 'bg-stone-100 text-stone-700',
  processing: 'bg-amber-100 text-amber-800',
  shipped: 'bg-sky-100 text-sky-800',
  completed: 'bg-emerald-100 text-emerald-800',
  cancelled: 'bg-red-100 text-red-700',
  unpaid: 'bg-orange-100 text-orange-800',
  paid: 'bg-emerald-100 text-emerald-800',
  refunded: 'bg-violet-100 text-violet-800',
}
const color = computed(() => colors[props.value] ?? 'bg-stone-100 text-stone-700')
</script>

<template>
  <span class="inline-flex items-center rounded-full px-2.5 py-0.5 text-xs font-semibold whitespace-nowrap" :class="color">{{ label }}</span>
</template>
