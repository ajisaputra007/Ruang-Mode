import { createRouter, createWebHistory } from 'vue-router'
import { auth } from '@/stores/auth'
import StoreLayout from '@/layouts/StoreLayout.vue'
import AdminLayout from '@/layouts/AdminLayout.vue'

/*
 * meta.auth  : wajib login
 * meta.role  : 'customer' | 'admin'
 * meta.guest : hanya untuk tamu (login/register)
 */
/** Parameter :id dikirim ke komponen sebagai Number, sama seperti `id` dari API. */
const idAsNumber = (route) => ({ id: Number(route.params.id) })

const routes = [
  {
    path: '/',
    component: StoreLayout,
    children: [
      { path: '', name: 'home', component: () => import('@/views/store/HomeView.vue') },
      { path: 'produk', name: 'catalog', component: () => import('@/views/store/CatalogView.vue'), meta: { title: 'Katalog' } },
      { path: 'produk/:slug', name: 'product', component: () => import('@/views/store/ProductView.vue'), props: true },
      { path: 'keranjang', name: 'cart', component: () => import('@/views/store/CartView.vue'), meta: { title: 'Keranjang' } },
      { path: 'checkout', name: 'checkout', component: () => import('@/views/store/CheckoutView.vue'), meta: { title: 'Checkout', auth: true, role: 'customer' } },
      { path: 'masuk', name: 'login', component: () => import('@/views/store/LoginView.vue'), meta: { title: 'Masuk', guest: true } },
      { path: 'daftar', name: 'register', component: () => import('@/views/store/RegisterView.vue'), meta: { title: 'Daftar', guest: true } },
      { path: 'akun/pesanan', name: 'account.orders', component: () => import('@/views/account/OrdersView.vue'), meta: { title: 'Pesanan Saya', auth: true, role: 'customer' } },
      { path: 'akun/pesanan/:id(\\d+)', name: 'account.order', component: () => import('@/views/account/OrderView.vue'), props: idAsNumber, meta: { title: 'Detail Pesanan', auth: true, role: 'customer' } },
      { path: 'akun/profil', name: 'account.profile', component: () => import('@/views/account/ProfileView.vue'), meta: { title: 'Profil', auth: true } },
    ],
  },
  {
    path: '/admin',
    component: AdminLayout,
    meta: { auth: true, role: 'admin' },
    children: [
      { path: '', name: 'admin.dashboard', component: () => import('@/views/admin/DashboardView.vue'), meta: { title: 'Dashboard' } },
      { path: 'kategori', name: 'admin.categories', component: () => import('@/views/admin/CategoryListView.vue'), meta: { title: 'Kategori' } },
      { path: 'kategori/baru', name: 'admin.categories.create', component: () => import('@/views/admin/CategoryFormView.vue'), meta: { title: 'Tambah Kategori' } },
      { path: 'kategori/:id(\\d+)', name: 'admin.categories.edit', component: () => import('@/views/admin/CategoryFormView.vue'), props: idAsNumber, meta: { title: 'Edit Kategori' } },
      { path: 'produk', name: 'admin.products', component: () => import('@/views/admin/ProductListView.vue'), meta: { title: 'Produk' } },
      { path: 'produk/baru', name: 'admin.products.create', component: () => import('@/views/admin/ProductFormView.vue'), meta: { title: 'Tambah Produk' } },
      { path: 'produk/:id(\\d+)', name: 'admin.products.edit', component: () => import('@/views/admin/ProductFormView.vue'), props: idAsNumber, meta: { title: 'Edit Produk' } },
      { path: 'pelanggan', name: 'admin.customers', component: () => import('@/views/admin/CustomerListView.vue'), meta: { title: 'Pelanggan' } },
      { path: 'pelanggan/baru', name: 'admin.customers.create', component: () => import('@/views/admin/CustomerFormView.vue'), meta: { title: 'Tambah Pelanggan' } },
      { path: 'pelanggan/:id(\\d+)', name: 'admin.customers.edit', component: () => import('@/views/admin/CustomerFormView.vue'), props: idAsNumber, meta: { title: 'Edit Pelanggan' } },
      { path: 'pesanan', name: 'admin.orders', component: () => import('@/views/admin/OrderListView.vue'), meta: { title: 'Pesanan' } },
      { path: 'pesanan/baru', name: 'admin.orders.create', component: () => import('@/views/admin/OrderCreateView.vue'), meta: { title: 'Buat Pesanan' } },
      { path: 'pesanan/:id(\\d+)', name: 'admin.orders.show', component: () => import('@/views/admin/OrderDetailView.vue'), props: idAsNumber, meta: { title: 'Detail Pesanan' } },
      { path: 'laporan', name: 'admin.reports', component: () => import('@/views/admin/ReportView.vue'), meta: { title: 'Laporan Penjualan' } },
    ],
  },
  { path: '/:pathMatch(.*)*', component: StoreLayout, children: [{ path: '', name: 'not-found', component: () => import('@/views/NotFoundView.vue'), meta: { title: 'Halaman tidak ditemukan' } }] },
]

export const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior: (to, from, saved) => saved ?? (to.path === from.path ? undefined : { top: 0 }),
})

router.beforeEach(async (to) => {
  await auth.init()
  const user = auth.state.user
  const homeFor = () => (user?.role === 'admin' ? { name: 'admin.dashboard' } : { name: 'home' })

  if (to.meta.guest && user) return homeFor()
  if (to.meta.auth && !user) return { name: 'login', query: { redirect: to.fullPath } }
  if (to.meta.role && user?.role !== to.meta.role) return homeFor()
})

router.afterEach((to) => {
  document.title = to.meta.title ? `${to.meta.title} — Ruang Mode` : 'Ruang Mode — Fashion Online'
})
