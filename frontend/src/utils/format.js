const rupiahFormatter = new Intl.NumberFormat('id-ID', { style: 'currency', currency: 'IDR', maximumFractionDigits: 0 })
const dateFormatter = new Intl.DateTimeFormat('id-ID', { day: 'numeric', month: 'short', year: 'numeric' })
const dateTimeFormatter = new Intl.DateTimeFormat('id-ID', { dateStyle: 'medium', timeStyle: 'short' })

export const rupiah = (value) => rupiahFormatter.format(Number(value) || 0)
export const formatDate = (iso) => (iso ? dateFormatter.format(new Date(iso)) : '-')
export const formatDateTime = (iso) => (iso ? dateTimeFormatter.format(new Date(iso)) : '-')

/** Estimasi kirim dari RajaOngkir, mis. "2-3" -> "2-3 hari". */
export const formatEtd = (etd) => {
  const value = String(etd ?? '').trim()
  if (!value) return ''
  return /hari|day/i.test(value) ? value : `${value} hari`
}

/** Berat dalam gram, mis. 1400 -> "1.400 gram". */
export const formatGram = (gram) => `${new Intl.NumberFormat('id-ID').format(Number(gram) || 0)} gram`
