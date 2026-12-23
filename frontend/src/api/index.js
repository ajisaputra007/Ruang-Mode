import { http } from './http'

/**
 * Ubah objek menjadi multipart agar Laravel membacanya dengan tipe yang benar:
 * boolean -> '1'/'0', array -> key[] (array kosong -> '' = null), null -> dilewati.
 */
export function toFormData(fields, method) {
  const form = new FormData()
  Object.entries(fields).forEach(([key, value]) => {
    if (value === undefined || value === null) return
    if (typeof value === 'boolean') form.append(key, value ? '1' : '0')
    else if (Array.isArray(value)) {
      if (value.length === 0) form.append(key, '')
      value.forEach((item) => form.append(`${key}[]`, item))
    } else form.append(key, value)
  })
  if (method) form.append('_method', method)
  return form
}

export const catalogApi = {
  categories: () => http.get('/categories'),
  products: (query) => http.get('/products', query),
  product: (slug) => http.get(`/products/${encodeURIComponent(slug)}`),
  quote: (items, shipping = {}) => http.post('/cart/quote', { items, ...shipping }),
}

export const shippingApi = {
  meta: () => http.get('/shipping/meta'),
  provinces: () => http.get('/shipping/provinces'),
  cities: (provinceId) => http.get('/shipping/cities', { province_id: provinceId }),
  districts: (cityId) => http.get('/shipping/districts', { city_id: cityId }),
  cost: (data) => http.post('/shipping/cost', data),
}

export const paymentApi = {
  config: () => http.get('/payments/midtrans/config'),
}

export const authApi = {
  login: (credentials) => http.post('/auth/login', credentials),
  register: (data) => http.post('/auth/register', data),
  me: () => http.get('/auth/me'),
  logout: () => http.post('/auth/logout'),
}

export const accountApi = {
  updateProfile: (data) => http.put('/account/profile', data),
  updatePassword: (data) => http.put('/account/password', data),
  orders: (query) => http.get('/account/orders', query),
  order: (id) => http.get(`/account/orders/${id}`),
  checkout: (data) => http.post('/account/orders', data),
  createPayment: (id) => http.post(`/account/orders/${id}/payment`),
  syncPayment: (id) => http.post(`/account/orders/${id}/payment/sync`),
}

/** CRUD generik untuk resource admin; update memakai POST + _method=PUT agar file ikut terkirim. */
function adminResource(name, { multipart = false } = {}) {
  const base = `/admin/${name}`
  return {
    list: (query) => http.get(base, query),
    get: (id) => http.get(`${base}/${id}`),
    create: (data) => http.post(base, multipart ? toFormData(data) : data),
    update: (id, data) => (multipart ? http.post(`${base}/${id}`, toFormData(data, 'PUT')) : http.put(`${base}/${id}`, data)),
    remove: (id) => http.delete(`${base}/${id}`),
  }
}

export const adminApi = {
  dashboard: () => http.get('/admin/dashboard'),
  categories: adminResource('categories', { multipart: true }),
  products: adminResource('products', { multipart: true }),
  customers: adminResource('customers'),
  orders: {
    ...adminResource('orders'),
    updateStatus: (id, status) => http.patch(`/admin/orders/${id}/status`, { status }),
    updatePayment: (id, paymentStatus) => http.patch(`/admin/orders/${id}/payment`, { payment_status: paymentStatus }),
  },
  report: (period) => http.get('/admin/reports', { period }),
  exportReport: (period) => http.download('/admin/reports/export', { period }),
}
