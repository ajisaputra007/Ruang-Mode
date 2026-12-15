<script setup>
defineProps({ title: { type: String, required: true }, description: { type: String, default: '' } })
</script>

<template>
  <div class="rounded-xl border border-dashed border-stone-300 px-6 py-14 text-center">
    <p class="font-semibold text-stone-800">{{ title }}</p>
    <p v-if="description" class="mt-1 text-sm text-stone-500">{{ description }}</p>
    <div v-if="$slots.default" class="mt-5"><slot /></div>
  </div>
</template>
