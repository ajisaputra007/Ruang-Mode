import { reactive, ref } from 'vue'
import { toast } from '@/stores/toast'

/**
 * Menangani submit form ke API: error validasi 422 dipetakan per field,
 * error lain (409, 500, jaringan) ditampilkan sebagai pesan umum.
 */
export function useForm(initial) {
  const fields = reactive({ ...initial })
  const errors = ref({})
  const message = ref('')
  const submitting = ref(false)

  /** Mengembalikan true bila sukses; error sudah ditangani di sini. */
  async function submit(action, { successMessage, onSuccess } = {}) {
    if (submitting.value) return false
    submitting.value = true
    errors.value = {}
    message.value = ''
    try {
      const result = await action(fields)
      if (successMessage) toast.success(successMessage)
      await onSuccess?.(result)
      return true
    } catch (e) {
      if (e.status === 422) {
        errors.value = Object.fromEntries(Object.entries(e.errors).map(([key, list]) => [key, list[0]]))
      }
      message.value = e.message
      return false
    } finally {
      submitting.value = false
    }
  }

  return { fields, errors, message, submitting, submit }
}
