<template>
  <div class="mx-auto max-w-md px-4 py-24 text-center">
    <p class="font-display text-6xl font-semibold text-brand-600">404</p>
    <h1 class="mt-4 text-xl font-semibold">Halaman tidak ditemukan</h1>
    <p class="mt-2 text-stone-500">Tautan mungkin salah atau halaman sudah dipindahkan.</p>
    <RouterLink :to="{ name: 'home' }" class="btn-primary mt-8">Kembali ke beranda</RouterLink>
  </div>
</template>
