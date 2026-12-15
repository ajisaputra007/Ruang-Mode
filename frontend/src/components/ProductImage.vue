<script setup>
import { ref, watch } from 'vue'

const props = defineProps({ src: { type: String, default: null }, alt: { type: String, required: true } })
const failed = ref(false)
watch(() => props.src, () => (failed.value = false))
</script>

<template>
  <img v-if="src && !failed" :src="src" :alt="alt" loading="lazy" class="size-full object-cover" @error="failed = true" />
  <div v-else class="flex size-full items-center justify-center bg-stone-100 text-xs text-stone-400" role="img" :aria-label="alt">Tanpa foto</div>
</template>
