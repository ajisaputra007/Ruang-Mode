<script setup>
import { nextTick, ref, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import BrandLogo from '@/components/BrandLogo.vue'
import { auth } from '@/stores/auth'

const route = useRoute()
const router = useRouter()
const drawerOpen = ref(false)
const drawerToggle = ref(null)
const closeButton = ref(null)

function closeDrawer() {
  drawerOpen.value = false
  drawerToggle.value?.focus()
}

watch(() => route.fullPath, () => (drawerOpen.value = false))

const menu = [
  { label: 'Dashboard', name: 'admin.dashboard' },
  { label: 'Pesanan', name: 'admin.orders' },
  { label: 'Produk', name: 'admin.products' },
  { label: 'Kategori', name: 'admin.categories' },
  { label: 'Pelanggan', name: 'admin.customers' },
  { label: 'Laporan', name: 'admin.reports' },
]

// "admin.products.edit" tetap menandai menu "Produk" sebagai aktif.
const isActive = (name) => route.name === name || String(route.name).startsWith(`${name}.`)

async function logout() {
  await auth.logout()
  router.push({ name: 'login' })
}
</script>

<template>
  <div class="min-h-screen lg:pl-60">
    <div v-if="drawerOpen" class="fixed inset-0 z-30 bg-stone-900/40 lg:hidden" aria-hidden="true" @click="drawerOpen = false" />

    <aside
      class="fixed inset-y-0 left-0 z-40 flex w-60 flex-col border-r border-brand-200 bg-brand-50 text-stone-700 transition-transform lg:translate-x-0"
      :class="drawerOpen ? 'translate-x-0' : 'invisible -translate-x-full lg:visible'"
      id="admin-menu"
      @keydown.esc="closeDrawer"
      aria-label="Menu admin"
    >
      <div class="flex h-16 items-center px-5 text-stone-800">
        <RouterLink :to="{ name: 'admin.dashboard' }"><BrandLogo /></RouterLink>
        <button ref="closeButton" type="button" class="ml-auto p-2 lg:hidden" @click="closeDrawer" aria-label="Tutup menu">✕</button>
      </div>
      <nav class="flex-1 space-y-0.5 px-3 py-2">
        <RouterLink
          v-for="item in menu"
          :key="item.name"
          :to="{ name: item.name }"
          class="block rounded-lg px-3 py-2 text-sm font-medium hover:bg-brand-100 hover:text-brand-700"
          :class="{ 'bg-brand-100 text-brand-700': isActive(item.name) }"
          :aria-current="isActive(item.name) ? 'page' : undefined"
        >
          {{ item.label }}
        </RouterLink>
      </nav>
      <div class="border-t border-brand-200 p-3 text-sm">
        <RouterLink :to="{ name: 'home' }" class="block rounded-lg px-3 py-2 hover:bg-brand-100 hover:text-brand-700">Lihat toko ↗</RouterLink>
      </div>
    </aside>

    <header class="sticky top-0 z-20 flex h-16 items-center gap-3 border-b border-stone-200 bg-white px-4 sm:px-6">
      <button type="button" class="rounded-md p-2 text-stone-700 lg:hidden" ref="drawerToggle" aria-label="Buka menu" aria-controls="admin-menu" :aria-expanded="drawerOpen" @click="drawerOpen = true; nextTick(() => closeButton?.focus())">
        <svg class="size-6" fill="none" stroke="currentColor" stroke-width="1.6" viewBox="0 0 24 24" aria-hidden="true"><path stroke-linecap="round" d="M3.75 6.75h16.5M3.75 12h16.5m-16.5 5.25h16.5" /></svg>
      </button>
      <p class="font-semibold text-stone-900">{{ route.meta.title }}</p>
      <div class="ml-auto flex items-center gap-3 text-sm">
        <span class="hidden text-stone-600 sm:inline">{{ auth.state.user?.name }}</span>
        <button type="button" class="btn-secondary btn-sm" @click="logout">Keluar</button>
      </div>
    </header>

    <main class="mx-auto max-w-7xl p-4 sm:p-6"><RouterView :key="route.path" /></main>
  </div>
</template>
