<script setup>
import { catalogApi } from '@/api'
import { useAsync } from '@/composables/useAsync'
import CollectionLookbook from '@/components/CollectionLookbook.vue'
import EmptyState from '@/components/EmptyState.vue'
import LoadingState from '@/components/LoadingState.vue'
import ProductCard from '@/components/ProductCard.vue'

const home = useAsync(async () => {
  const [featured, latest, categories] = await Promise.all([
    catalogApi.products({ featured: 1, per_page: 4 }),
    catalogApi.products({ per_page: 8 }),
    catalogApi.categories(),
  ])
  return { featured: featured.data, latest: latest.data, categories: categories.data }
})

const steps = [
  ['Pilih produk', 'Jelajahi katalog tanpa perlu membuat akun.'],
  ['Atur keranjang', 'Pilih ukuran, warna, dan jumlah.'],
  ['Checkout', 'Masuk atau daftar, lalu isi alamat pengiriman.'],
  ['Bayar', 'Midtrans (VA, e-wallet, kartu, QRIS) atau bayar di tempat (COD).'],
]
</script>

<template>
  <CollectionLookbook />

  <div class="mx-auto max-w-7xl space-y-16 px-4 py-12 sm:px-6">
    <LoadingState :loading="home.loading.value" :error="home.error.value" @retry="home.run()">
      <template v-if="home.data.value">
        <nav v-if="home.data.value.categories.length" aria-label="Kategori produk" class="category-index">
          <h2 class="font-display text-2xl">Belanja per kategori</h2>
          <div>
            <RouterLink v-for="category in home.data.value.categories" :key="category.id"
              :to="{ name: 'catalog', query: { category: category.slug } }">
              <img v-if="category.image_url" :src="category.image_url" alt="" loading="lazy">
              {{ category.name }} <span aria-hidden="true">↗</span>
            </RouterLink>
          </div>
        </nav>
        <EmptyState v-if="!home.data.value.latest.length" title="Koleksi sedang disiapkan" description="Kunjungi kami kembali untuk melihat produk terbaru." />
        <section v-if="home.data.value.featured.length" class="pt-10">
          <div class="mb-6 flex items-end justify-between">
            <h2 class="page-title">Produk unggulan</h2>
            <RouterLink :to="{ name: 'catalog' }" class="text-sm font-medium text-brand-600 hover:underline">Lihat semua</RouterLink>
          </div>
          <div class="grid grid-cols-2 gap-x-4 gap-y-8 md:grid-cols-4">
            <ProductCard v-for="product in home.data.value.featured" :key="product.id" :product="product" />
          </div>
        </section>

        <section v-if="home.data.value.latest.length" class="pt-12">
          <h2 class="page-title mb-6">Produk terbaru</h2>
          <div class="grid grid-cols-2 gap-x-4 gap-y-8 md:grid-cols-4">
            <ProductCard v-for="product in home.data.value.latest" :key="product.id" :product="product" />
          </div>
        </section>
      </template>
    </LoadingState>

    <section class="rounded-2xl bg-brand-50 px-6 py-10 text-stone-700 sm:px-10">
      <h2 class="font-display text-2xl font-semibold text-stone-800">Cara belanja</h2>
      <ol class="mt-6 grid gap-6 sm:grid-cols-2 lg:grid-cols-4">
        <li v-for="([title, text], i) in steps" :key="title">
          <span class="text-sm font-semibold text-brand-600">0{{ i + 1 }}</span>
          <p class="mt-1 font-semibold text-stone-800">{{ title }}</p>
          <p class="mt-1 text-sm text-stone-600">{{ text }}</p>
        </li>
      </ol>
    </section>
  </div>
</template>
