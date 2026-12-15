<script setup>
import { ref, watch } from 'vue'
import { adminApi } from '@/api'
import { useAsync } from '@/composables/useAsync'
import { useQueryFilters } from '@/composables/useQueryFilters'
import { confirmAndRun } from '@/utils/actions'
import { formatDate } from '@/utils/format'
import EmptyState from '@/components/EmptyState.vue'
import LoadingState from '@/components/LoadingState.vue'
import PaginationNav from '@/components/PaginationNav.vue'

const { filters, update } = useQueryFilters({ search: '' })
const search = ref(filters.value.search)
const list = useAsync(() => adminApi.customers.list(filters.value), { immediate: false })
watch(filters, () => list.run(), { immediate: true })

async function remove(customer) {
  const done = await confirmAndRun(`Hapus pelanggan "${customer.name}"?`, () => adminApi.customers.remove(customer.id), 'Pelanggan dihapus.')
  if (done) list.run()
}
</script>

<template>
  <div class="mb-5 flex flex-wrap items-center gap-3">
    <form class="flex-1" role="search" @submit.prevent="update({ search })">
      <label for="search" class="sr-only">Cari pelanggan</label>
      <input id="search" v-model="search" type="search" placeholder="Cari nama, email, atau no. HP…" class="input max-w-sm" />
    </form>
    <RouterLink :to="{ name: 'admin.customers.create' }" class="btn-primary">Tambah pelanggan</RouterLink>
  </div>

  <LoadingState :loading="list.loading.value" :error="list.error.value" @retry="list.run()">
    <template v-if="list.data.value">
      <EmptyState v-if="!list.data.value.data.length" title="Pelanggan tidak ditemukan" />
      <div v-else class="card overflow-x-auto">
        <table class="table-base">
          <thead><tr><th>Nama</th><th>Kontak</th><th class="text-right">Pesanan</th><th>Terdaftar</th><th class="text-right">Aksi</th></tr></thead>
          <tbody>
            <tr v-for="customer in list.data.value.data" :key="customer.id">
              <td class="font-medium">{{ customer.name }}</td>
              <td>
                <p>{{ customer.email }}</p>
                <p class="text-xs text-stone-500">{{ customer.phone || '-' }}</p>
              </td>
              <td class="text-right">{{ customer.orders_count }}</td>
              <td class="whitespace-nowrap">{{ formatDate(customer.created_at) }}</td>
              <td class="text-right whitespace-nowrap">
                <RouterLink :to="{ name: 'admin.customers.edit', params: { id: customer.id } }" class="btn-secondary btn-sm">Edit</RouterLink>
                <button type="button" class="btn-danger btn-sm ml-2" :disabled="customer.orders_count > 0" :title="customer.orders_count ? 'Pelanggan dengan riwayat pesanan tidak dapat dihapus' : undefined" @click="remove(customer)">Hapus</button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
      <PaginationNav :meta="list.data.value.meta" @change="(page) => update({ page })" />
    </template>
  </LoadingState>
</template>
