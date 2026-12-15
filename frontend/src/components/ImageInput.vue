<script setup>
import { onBeforeUnmount, ref } from 'vue'

const model = defineModel({ type: [File, null], default: null })
defineProps({ id: { type: String, required: true }, currentUrl: { type: String, default: null } })

const preview = ref(null)

function onChange(event) {
  const file = event.target.files[0] ?? null
  if (preview.value) URL.revokeObjectURL(preview.value)
  preview.value = file ? URL.createObjectURL(file) : null
  model.value = file
}

onBeforeUnmount(() => preview.value && URL.revokeObjectURL(preview.value))
</script>

<template>
  <div class="flex items-center gap-4">
    <div class="size-20 shrink-0 overflow-hidden rounded-lg bg-stone-100">
      <img v-if="preview || currentUrl" :src="preview || currentUrl" alt="Pratinjau gambar" class="size-full object-cover" />
    </div>
    <input :id="id" type="file" accept="image/jpeg,image/png,image/webp" class="text-sm file:mr-3 file:rounded-lg file:border-0 file:bg-stone-100 file:px-3 file:py-2 file:text-sm file:font-medium" @change="onChange" />
  </div>
</template>
