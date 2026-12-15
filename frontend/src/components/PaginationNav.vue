<script setup>
defineProps({ meta: { type: Object, default: null } })
defineEmits(['change'])
</script>

<template>
  <nav v-if="meta && meta.last_page > 1" class="mt-6 flex items-center justify-between gap-4 text-sm" aria-label="Navigasi halaman">
    <p class="text-stone-500">{{ meta.from }}–{{ meta.to }} dari {{ meta.total }}</p>
    <div class="flex items-center gap-2">
      <button type="button" class="btn-secondary btn-sm" :disabled="meta.current_page <= 1" @click="$emit('change', meta.current_page - 1)">Sebelumnya</button>
      <span class="px-2 text-stone-600">{{ meta.current_page }} / {{ meta.last_page }}</span>
      <button type="button" class="btn-secondary btn-sm" :disabled="meta.current_page >= meta.last_page" @click="$emit('change', meta.current_page + 1)">Berikutnya</button>
    </div>
  </nav>
</template>
