<script setup>
import { ref, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import BrandLogo from '@/components/BrandLogo.vue'
import { auth } from '@/stores/auth'
import { cart } from '@/stores/cart'

const route = useRoute()
const router = useRouter()
const menuButton = ref(null)
const menuOpen = ref(false)
const search = ref('')

watch(() => route.fullPath, () => (menuOpen.value = false))
watch(() => route.query.search, (value) => (search.value = value ?? ''), { immediate: true })

function submitSearch() {
  menuOpen.value = false
  router.push({ name: 'catalog', query: search.value.trim() ? { search: search.value.trim() } : {} })
}

async function logout() {
  await auth.logout()
  router.push({ name: 'home' })
}

const navLink = 'rounded-md px-3 py-2 text-sm font-medium text-stone-600 hover:text-stone-900'
const activeLink = '!text-brand-600'
</script>

<template>
  <div class="flex min-h-screen flex-col">
    <a href="#isi-utama" class="sr-only focus:not-sr-only focus:fixed focus:top-2 focus:left-2 focus:z-50 focus:bg-white focus:p-3">Langsung ke konten</a>
    <header class="sticky top-0 z-30 border-b border-stone-200 bg-white/95 backdrop-blur">
      <div class="mx-auto flex h-16 max-w-7xl items-center gap-4 px-4 sm:px-6">
        <RouterLink :to="{ name: 'home' }" class="shrink-0"><BrandLogo /></RouterLink>

        <nav class="hidden items-center md:flex" aria-label="Navigasi utama">
          <RouterLink :to="{ name: 'home' }" :class="navLink" :exact-active-class="activeLink">Beranda</RouterLink>
          <RouterLink :to="{ name: 'catalog' }" :class="navLink" :active-class="activeLink">Katalog</RouterLink>
          <RouterLink v-if="auth.isLoggedIn.value && !auth.isAdmin.value" :to="{ name: 'account.orders' }" :class="navLink" :active-class="activeLink">Pesanan Saya</RouterLink>
        </nav>

        <form class="ml-auto hidden max-w-xs flex-1 sm:block" role="search" @submit.prevent="submitSearch">
          <label for="site-search" class="sr-only">Cari produk</label>
          <input id="site-search" v-model="search" type="search" placeholder="Cari produk…" class="input py-2" />
        </form>

        <div class="ml-auto flex items-center gap-1 sm:ml-0">
          <RouterLink :to="{ name: 'cart' }" class="relative rounded-md p-2 text-stone-700 hover:text-brand-600" :aria-label="`Keranjang, ${cart.count.value} barang`">
            <svg class="size-6" fill="none" stroke="currentColor" stroke-width="1.6" viewBox="0 0 24 24" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M15.75 10.5V6a3.75 3.75 0 1 0-7.5 0v4.5m11.356-1.993 1.263 12A1.125 1.125 0 0 1 19.747 21.75H4.253a1.125 1.125 0 0 1-1.12-1.243l1.264-12A1.125 1.125 0 0 1 5.513 7.5h12.974c.576 0 1.059.435 1.119 1.007Z" /></svg>
            <span v-if="cart.count.value" class="absolute -top-0.5 -right-0.5 flex min-w-5 items-center justify-center rounded-full bg-brand-600 px-1 text-[11px] font-bold text-white">{{ cart.count.value > 99 ? '99+' : cart.count.value }}</span>
          </RouterLink>

          <template v-if="auth.isLoggedIn.value">
            <RouterLink v-if="auth.isAdmin.value" :to="{ name: 'admin.dashboard' }" class="btn-secondary btn-sm hidden md:inline-flex">Panel Admin</RouterLink>
            <RouterLink :to="{ name: 'account.profile' }" class="hidden rounded-md px-3 py-2 text-sm font-medium text-stone-700 hover:text-brand-600 md:block">{{ auth.state.user.name.split(' ')[0] }}</RouterLink>
            <button type="button" class="hidden rounded-md px-3 py-2 text-sm text-stone-500 hover:text-stone-900 md:block" @click="logout">Keluar</button>
          </template>
          <template v-else>
            <RouterLink :to="{ name: 'login', query: { redirect: route.fullPath } }" class="hidden px-3 py-2 text-sm font-medium text-stone-700 hover:text-brand-600 md:block">Masuk</RouterLink>
            <RouterLink :to="{ name: 'register' }" class="btn-primary btn-sm hidden md:inline-flex">Daftar</RouterLink>
          </template>

          <button type="button" class="rounded-md p-2 text-stone-700 md:hidden" :aria-expanded="menuOpen" ref="menuButton" aria-controls="mobile-menu" aria-label="Menu" @click="menuOpen = !menuOpen">
            <svg class="size-6" fill="none" stroke="currentColor" stroke-width="1.6" viewBox="0 0 24 24" aria-hidden="true"><path stroke-linecap="round" :d="menuOpen ? 'M6 18 18 6M6 6l12 12' : 'M3.75 6.75h16.5M3.75 12h16.5m-16.5 5.25h16.5'" /></svg>
          </button>
        </div>
      </div>

      <div v-if="menuOpen" id="mobile-menu" @keydown.esc="menuOpen = false; menuButton?.focus()" class="space-y-1 border-t border-stone-200 px-4 pt-3 pb-4 md:hidden">
        <form role="search" class="mb-3" @submit.prevent="submitSearch">
          <label for="mobile-search" class="sr-only">Cari produk</label>
          <input id="mobile-search" v-model="search" type="search" placeholder="Cari produk…" class="input" />
        </form>
        <RouterLink :to="{ name: 'home' }" class="block py-2 font-medium">Beranda</RouterLink>
        <RouterLink :to="{ name: 'catalog' }" class="block py-2 font-medium">Katalog</RouterLink>
        <template v-if="auth.isLoggedIn.value">
          <RouterLink v-if="auth.isAdmin.value" :to="{ name: 'admin.dashboard' }" class="block py-2 font-medium">Panel Admin</RouterLink>
          <RouterLink v-else :to="{ name: 'account.orders' }" class="block py-2 font-medium">Pesanan Saya</RouterLink>
          <RouterLink :to="{ name: 'account.profile' }" class="block py-2 font-medium">Profil</RouterLink>
          <button type="button" class="block py-2 font-medium text-stone-500" @click="logout">Keluar</button>
        </template>
        <div v-else class="flex gap-2 pt-2">
          <RouterLink :to="{ name: 'login', query: { redirect: route.fullPath } }" class="btn-secondary flex-1">Masuk</RouterLink>
          <RouterLink :to="{ name: 'register' }" class="btn-primary flex-1">Daftar</RouterLink>
        </div>
      </div>
    </header>

    <main id="isi-utama" tabindex="-1" class="flex-1"><RouterView :key="route.path" /></main>

    <footer class="mt-16 border-t border-stone-200 bg-white">
      <div class="mx-auto grid max-w-7xl gap-8 px-4 py-10 text-sm text-stone-600 sm:grid-cols-3 sm:px-6">
        <div>
          <BrandLogo />
          <p class="mt-2 max-w-xs">Koleksi fashion pilihan untuk keseharian. Bayar via Midtrans (VA, e-wallet, kartu, QRIS) atau COD.</p>
        </div>
        <div>
          <p class="font-semibold text-stone-900">Belanja</p>
          <ul class="mt-2 space-y-1">
            <li><RouterLink :to="{ name: 'catalog' }" class="hover:text-brand-600">Semua produk</RouterLink></li>
            <li><RouterLink :to="{ name: 'cart' }" class="hover:text-brand-600">Keranjang</RouterLink></li>
          </ul>
        </div>
        <div>
          <p class="font-semibold text-stone-900">Pengiriman</p>
          <p class="mt-2">Ongkos kirim flat ke seluruh Indonesia, dihitung otomatis saat checkout.</p>
        </div>
      </div>
      <p class="border-t border-stone-100 py-4 text-center text-xs text-stone-400">© {{ new Date().getFullYear() }} Ruang Mode</p>
    </footer>
  </div>
</template>
