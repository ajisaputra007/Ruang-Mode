<script setup>
import { computed } from 'vue'

const props = defineProps({ status: { type: String, required: true } })

const steps = [
  ['pending', 'Menunggu'],
  ['processing', 'Diproses'],
  ['shipped', 'Dikirim'],
  ['completed', 'Selesai'],
]
const current = computed(() => steps.findIndex(([value]) => value === props.status))
</script>

<template>
  <p v-if="status === 'cancelled'" class="rounded-lg bg-red-50 px-4 py-3 text-sm font-medium text-red-700">Pesanan ini dibatalkan.</p>
  <ol v-else class="grid grid-cols-4 gap-2" aria-label="Status pesanan">
    <li v-for="([value, label], index) in steps" :key="value" :aria-current="index === current ? 'step' : undefined">
      <div class="h-1.5 rounded-full" :class="index <= current ? 'bg-brand-600' : 'bg-stone-200'" />
      <p class="mt-2 text-xs font-medium sm:text-sm" :class="index <= current ? 'text-stone-900' : 'text-stone-400'">{{ label }}</p>
    </li>
  </ol>
</template>
