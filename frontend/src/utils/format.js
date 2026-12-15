const rupiahFormatter = new Intl.NumberFormat('id-ID', { style: 'currency', currency: 'IDR', maximumFractionDigits: 0 })
const dateFormatter = new Intl.DateTimeFormat('id-ID', { day: 'numeric', month: 'short', year: 'numeric' })
const dateTimeFormatter = new Intl.DateTimeFormat('id-ID', { dateStyle: 'medium', timeStyle: 'short' })

export const rupiah = (value) => rupiahFormatter.format(Number(value) || 0)
export const formatDate = (iso) => (iso ? dateFormatter.format(new Date(iso)) : '-')
export const formatDateTime = (iso) => (iso ? dateTimeFormatter.format(new Date(iso)) : '-')
