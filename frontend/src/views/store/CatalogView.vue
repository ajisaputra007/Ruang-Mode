<script setup>
import { computed, watch } from 'vue'
import { catalogApi } from '@/api'
import { useAsync } from '@/composables/useAsync'
import { useQueryFilters } from '@/composables/useQueryFilters'
import EmptyState from '@/components/EmptyState.vue'
import LoadingState from '@/components/LoadingState.vue'
import PaginationNav from '@/components/PaginationNav.vue'
import ProductCard from '@/components/ProductCard.vue'

const { filters, update } = useQueryFilters({ search: '', category: '', sort: 'newest' })

const categories = useAsync(() => catalogApi.categories().then((r) => r.data))
const products = useAsync(() => catalogApi.products({ ...filters.value, per_page: 12 }), { immediate: false })

watch(filters, () => products.run(), { immediate: true })

const activeCategory = computed(() => categories.data.value?.find((c) => c.slug === filters.value.category))
</script>

<template>
  <div class="mx-auto max-w-7xl px-4 py-10 sm:px-6">
    <div class="flex flex-col gap-4 sm:flex-row sm:items-end sm:justify-between">
      <div>
        <h1 class="page-title">{{ activeCategory?.name ?? 'Semua produk' }}</h1>
        <p v-if="filters.search" class="mt-1 text-sm text-stone-500">
          Hasil pencarian “{{ filters.search }}”
          <button type="button" class="ml-1 text-brand-600 hover:underline" @click="update({ search: '' })">hapus</button>
        </p>
      </div>
      <div class="flex gap-3">
        <label class="sr-only" for="filter-sort">Urutkan</label>
        <select id="filter-sort" class="input w-auto" :value="filters.sort" @change="update({ sort: $event.target.value })">
          <option value="newest">Terbaru</option>
          <option value="price_asc">Harga terendah</option>
          <option value="price_desc">Harga tertinggi</option>
        </select>
      </div>
    </div>

    <div class="catalog-categories" role="group" aria-label="Filter kategori">
      <button type="button" :aria-pressed="!filters.category" @click="update({ category: '' })">Semua</button>
      <button v-for="c in categories.data.value ?? []" :key="c.id" type="button"
        :aria-pressed="filters.category === c.slug" @click="update({ category: c.slug })">
        {{ c.name }}
      </button>
    </div>
    <button v-if="categories.error.value" type="button" class="btn-secondary mt-3" @click="categories.run()">Muat ulang kategori</button>
    <div class="mt-8">
      <LoadingState :loading="products.loading.value" :error="products.error.value" @retry="products.run()">
        <EmptyState v-if="products.data.value && !products.data.value.data.length" title="Produk tidak ditemukan" description="Coba kata kunci lain atau pilih kategori berbeda.">
          <RouterLink :to="{ name: 'catalog' }" class="btn-secondary">Reset filter</RouterLink>
        </EmptyState>
        <template v-else-if="products.data.value">
          <div class="grid grid-cols-2 gap-x-4 gap-y-8 md:grid-cols-3 lg:grid-cols-4">
            <ProductCard v-for="product in products.data.value.data" :key="product.id" :product="product" />
          </div>
          <PaginationNav :meta="products.data.value.meta" @change="(page) => update({ page })" />
        </template>
      </LoadingState>
    </div>
  </div>
</template>
