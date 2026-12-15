import { toast } from '@/stores/toast'

/** Konfirmasi lalu jalankan aksi destruktif; pesan error API (mis. 409) ditampilkan apa adanya. */
export async function confirmAndRun(question, action, successMessage) {
  if (!window.confirm(question)) return false
  try {
    await action()
    toast.success(successMessage)
    return true
  } catch (e) {
    toast.error(e.message)
    return false
  }
}
