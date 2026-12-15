<script setup>
const model = defineModel({ type: Number, required: true })
const props = defineProps({ max: { type: Number, default: 999 }, label: { type: String, default: 'Jumlah' } })

function set(value) {
  const n = Math.floor(Number(value))
  model.value = Number.isFinite(n) ? Math.min(Math.max(n, 1), Math.max(props.max, 1)) : 1
}
</script>

<template>
  <div class="inline-flex items-center rounded-lg border border-stone-300 bg-white">
    <button type="button" class="px-3 py-2 text-stone-600 hover:text-brand-600 disabled:opacity-40" :disabled="model <= 1" :aria-label="`Kurangi ${label}`" @click="set(model - 1)">−</button>
    <input
      :value="model"
      type="number"
      inputmode="numeric"
      min="1"
      :max="max"
      :aria-label="label"
      class="w-12 border-x border-stone-200 py-2 text-center text-sm font-semibold [appearance:textfield] focus:outline-none [&::-webkit-inner-spin-button]:appearance-none"
      @change="set($event.target.value)"
    />
    <button type="button" class="px-3 py-2 text-stone-600 hover:text-brand-600 disabled:opacity-40" :disabled="model >= max" :aria-label="`Tambah ${label}`" @click="set(model + 1)">+</button>
  </div>
</template>
