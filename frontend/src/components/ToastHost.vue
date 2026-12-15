<script setup>
import { toast } from '@/stores/toast'
</script>

<template>
  <div class="pointer-events-none fixed inset-x-0 bottom-4 z-50 flex flex-col items-center gap-2 px-4" aria-live="polite">
    <TransitionGroup
      enter-from-class="translate-y-2 opacity-0"
      leave-to-class="opacity-0"
      enter-active-class="transition duration-200"
      leave-active-class="transition duration-150"
    >
      <div
        v-for="item in toast.state.items"
        :key="item.id"
        class="pointer-events-auto flex max-w-md items-center gap-3 rounded-lg px-4 py-3 text-sm font-medium shadow-lg"
        :class="item.type === 'error' ? 'bg-red-600 text-white' : 'bg-stone-900 text-white'"
        role="status"
      >
        <span>{{ item.message }}</span>
        <button type="button" class="text-white/70 hover:text-white" aria-label="Tutup" @click="toast.dismiss(item.id)">✕</button>
      </div>
    </TransitionGroup>
  </div>
</template>
