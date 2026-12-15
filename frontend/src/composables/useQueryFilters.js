import { computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'

/**
 * Filter list disimpan di query string URL (bisa dibagikan, tombol "kembali" berfungsi).
 * Nilai yang sama dengan default tidak ditulis ke URL. Mengubah filter selain `page` mengembalikan ke halaman 1.
 */
export function useQueryFilters(defaults) {
  const route = useRoute()
  const router = useRouter()

  const filters = computed(() => {
    const result = { page: Number(route.query.page) || 1 }
    Object.entries(defaults).forEach(([key, value]) => (result[key] = route.query[key] ?? value))
    return result
  })

  function update(patch) {
    const next = { ...filters.value, ...patch }
    if (!('page' in patch)) next.page = 1
    const query = Object.fromEntries(
      Object.entries(next).filter(([key, value]) => value !== '' && value !== null && value !== (key === 'page' ? 1 : defaults[key])),
    )
    router.push({ query })
  }

  return { filters, update }
}
