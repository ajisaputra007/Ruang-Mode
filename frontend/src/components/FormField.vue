<script setup>
defineProps({
  label: { type: String, required: true },
  id: { type: String, required: true },
  error: { type: String, default: '' },
  hint: { type: String, default: '' },
  required: Boolean,
})
</script>

<template>
  <div>
    <label :for="id" class="mb-1.5 block text-sm font-medium text-stone-700">
      {{ label }}<span v-if="required" class="text-brand-600"> *</span>
    </label>
    <slot />
    <p v-if="error" :id="`${id}-error`" class="mt-1 text-xs text-red-600">{{ error }}</p>
    <p v-else-if="hint" :id="`${id}-hint`" class="mt-1 text-xs text-stone-500">{{ hint }}</p>
  </div>
</template>
