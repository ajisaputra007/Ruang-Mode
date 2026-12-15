<script setup>
import { ref, watch } from 'vue'
import { adminApi } from '@/api'
import { useAsync } from '@/composables/useAsync'
import { useQueryFilters } from '@/composables/useQueryFilters'
import { confirmAndRun } from '@/utils/actions'
import { rupiah } from '@/utils/format'
import EmptyState from '@/components/EmptyState.vue'
import LoadingState from '@/components/LoadingState.vue'
import PaginationNav from '@/components/PaginationNav.vue'
import ProductImage from '@/components/ProductImage.vue'

const { filters, update } = useQueryFilters({ search: '', category_id: '', status: '' })
const search = ref(filters.value.search)
const categories = useAsync(() => adminApi.categories.list({ per_page: 100 }).then((r) => r.data))
const list = useAsync(() => adminApi.products.list(filters.value), { immediate: false })
watch(filters, () => list.run(), { immediate: true })

async function remove(product) {
  const done = await confirmAndRun(`Hapus produk "${product.name}"?`, () => adminApi.products.remove(product.id), 'Produk dihapus.')
  if (done) list.run()
}
</script>

<template>
  <div class="mb-5 flex flex-wrap items-center gap-3">
    <form class="min-w-48 flex-1" role="search" @submit.prevent="update({ search })">
      <label for="search" class="sr-only">Cari produk</label>
      <input id="search" v-model="search" type="search" placeholder="Cari nama atau SKU…" class="input max-w-xs" />
    </form>
    <label for="category" class="sr-only">Kategori</label>
    <select id="category" class="input w-auto" :value="filters.category_id" @change="update({ category_id: $event.target.value })">
      <option value="">Semua kategori</option>
      <option v-for="c in categories.data.value ?? []" :key="c.id" :value="String(c.id)">{{ c.name }}</option>
    </select>
    <label for="status" class="sr-only">Status</label>
    <select id="status" class="input w-auto" :value="filters.status" @change="update({ status: $event.target.value })">
      <option value="">Semua status</option>
      <option value="active">Aktif</option>
      <option value="inactive">Nonaktif</option>
    </select>
    <RouterLink :to="{ name: 'admin.products.create' }" class="btn-primary">Tambah produk</RouterLink>
  </div>

  <LoadingState :loading="list.loading.value" :error="list.error.value" @retry="list.run()">
    <template v-if="list.data.value">
      <EmptyState v-if="!list.data.value.data.length" title="Produk tidak ditemukan" />
      <div v-else class="card overflow-x-auto">
        <table class="table-base">
          <thead><tr><th>Produk</th><th>Kategori</th><th class="text-right">Harga</th><th class="text-right">Stok</th><th>Status</th><th class="text-right">Aksi</th></tr></thead>
          <tbody>
            <tr v-for="product in list.data.value.data" :key="product.id">
              <td>
                <div class="flex items-center gap-3">
                  <div class="size-10 shrink-0 overflow-hidden rounded-lg"><ProductImage :src="product.image_url" :alt="product.name" /></div>
                  <div>
                    <p class="font-medium">{{ product.name }}</p>
                    <p class="text-xs text-stone-500">{{ product.sku }}</p>
                  </div>
                </div>
              </td>
              <td>{{ product.category?.name }}</td>
              <td class="text-right whitespace-nowrap">
                {{ rupiah(product.effective_price) }}
                <p v-if="product.is_on_sale" class="text-xs text-stone-400 line-through">{{ rupiah(product.price) }}</p>
              </td>
              <td class="text-right font-medium" :class="product.stock <= 10 && 'text-amber-700'">{{ product.stock }}</td>
              <td>
                <span :class="product.is_active ? 'text-emerald-700' : 'text-stone-400'">{{ product.is_active ? 'Aktif' : 'Nonaktif' }}</span>
                <span v-if="product.is_featured" class="ml-1 text-xs text-brand-600">★ Unggulan</span>
              </td>
              <td class="text-right whitespace-nowrap">
                <RouterLink :to="{ name: 'admin.products.edit', params: { id: product.id } }" class="btn-secondary btn-sm">Edit</RouterLink>
                <button type="button" class="btn-danger btn-sm ml-2" @click="remove(product)">Hapus</button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
      <PaginationNav :meta="list.data.value.meta" @change="(page) => update({ page })" />
    </template>
  </LoadingState>
</template>
