<script setup>
defineProps({ error: { type: Object, default: null }, loading: Boolean })
defineEmits(['retry'])
</script>

<template>
  <div v-if="loading" class="flex justify-center py-16" role="status">
    <span class="size-7 animate-spin rounded-full border-2 border-stone-300 border-t-brand-600" />
    <span class="sr-only">Memuat…</span>
  </div>
  <div v-else-if="error" class="py-16 text-center">
    <p class="text-sm text-stone-600">{{ error.message }}</p>
    <button type="button" class="btn-secondary mt-4" @click="$emit('retry')">Coba lagi</button>
  </div>
  <slot v-else />
</template>
