<script setup>
import { ref, watch } from 'vue'
import { adminApi } from '@/api'
import { useAsync } from '@/composables/useAsync'
import { useQueryFilters } from '@/composables/useQueryFilters'
import { confirmAndRun } from '@/utils/actions'
import EmptyState from '@/components/EmptyState.vue'
import LoadingState from '@/components/LoadingState.vue'
import PaginationNav from '@/components/PaginationNav.vue'
import ProductImage from '@/components/ProductImage.vue'

const { filters, update } = useQueryFilters({ search: '' })
const search = ref(filters.value.search)
const list = useAsync(() => adminApi.categories.list(filters.value), { immediate: false })
watch(filters, () => list.run(), { immediate: true })

async function remove(category) {
  const done = await confirmAndRun(`Hapus kategori "${category.name}"?`, () => adminApi.categories.remove(category.id), 'Kategori dihapus.')
  if (done) list.run()
}
</script>

<template>
  <div class="mb-5 flex flex-wrap items-center gap-3">
    <form class="flex-1" role="search" @submit.prevent="update({ search })">
      <label for="search" class="sr-only">Cari kategori</label>
      <input id="search" v-model="search" type="search" placeholder="Cari kategori…" class="input max-w-xs" />
    </form>
    <RouterLink :to="{ name: 'admin.categories.create' }" class="btn-primary">Tambah kategori</RouterLink>
  </div>

  <LoadingState :loading="list.loading.value" :error="list.error.value" @retry="list.run()">
    <template v-if="list.data.value">
      <EmptyState v-if="!list.data.value.data.length" title="Belum ada kategori" />
      <div v-else class="card overflow-x-auto">
        <table class="table-base">
          <thead><tr><th>Kategori</th><th>Produk</th><th>Status</th><th class="text-right">Aksi</th></tr></thead>
          <tbody>
            <tr v-for="category in list.data.value.data" :key="category.id">
              <td>
                <div class="flex items-center gap-3">
                  <div class="size-10 shrink-0 overflow-hidden rounded-lg"><ProductImage :src="category.image_url" :alt="category.name" /></div>
                  <div>
                    <p class="font-medium">{{ category.name }}</p>
                    <p class="line-clamp-1 text-xs text-stone-500">{{ category.description }}</p>
                  </div>
                </div>
              </td>
              <td>{{ category.products_count }}</td>
              <td><span :class="category.is_active ? 'text-emerald-700' : 'text-stone-400'">{{ category.is_active ? 'Aktif' : 'Nonaktif' }}</span></td>
              <td class="text-right whitespace-nowrap">
                <RouterLink :to="{ name: 'admin.categories.edit', params: { id: category.id } }" class="btn-secondary btn-sm">Edit</RouterLink>
                <button type="button" class="btn-danger btn-sm ml-2" @click="remove(category)">Hapus</button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
      <PaginationNav :meta="list.data.value.meta" @change="(page) => update({ page })" />
    </template>
  </LoadingState>
</template>
