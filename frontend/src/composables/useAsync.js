import { ref, shallowRef } from 'vue'

/** Status loading/error/data untuk satu pemanggilan API yang bisa diulang. */
export function useAsync(loader, { immediate = true } = {}) {
  const data = shallowRef(null)
  const error = ref(null)
  const loading = ref(false)
  let latest = 0

  async function run(...args) {
    const call = ++latest
    loading.value = true
    error.value = null
    try {
      const result = await loader(...args)
      if (call === latest) data.value = result
      return result
    } catch (e) {
      if (call === latest) error.value = e
    } finally {
      if (call === latest) loading.value = false
    }
  }

  if (immediate) run()
  return { data, error, loading, run }
}
