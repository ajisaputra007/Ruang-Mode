{{-- ============================================================ --}}
{{-- BERANDA PUBLIK (LANDING PAGE)                               --}}
{{-- Halaman ini bisa diakses tanpa login/registrasi.             --}}
{{-- Pengunjung dapat melihat kategori, produk unggulan, dan      --}}
{{-- produk terbaru sebelum memutuskan untuk membuat akun.        --}}
{{-- ============================================================ --}}
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="FashionStore — belanja fashion online dengan koleksi baju, dress, jaket, dan aksesoris terbaru. Lihat katalog tanpa perlu daftar, checkout dengan transfer, e-wallet, atau COD.">
    <title>FashionStore — Belanja Fashion Online Tanpa Ribet</title>
    @vite(['resources/css/app.css', 'resources/js/app.js'])
    <style>
        .home-nav-link.is-active {
            color: #db2777;
            font-weight: 700;
        }

        .home-nav-link-mobile.is-active {
            background-color: #fdf2f8;
        }
    </style>
</head>
<body class="min-h-screen bg-gray-50 text-gray-900 antialiased">
    {{-- ============================================================ --}}
    {{-- NAVBAR                                                       --}}
    {{-- ============================================================ --}}
    <nav class="sticky top-0 z-50 border-b border-gray-100 bg-white/95 shadow-sm backdrop-blur-md">
        <div class="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
            <div class="flex h-16 items-center justify-between">
                {{-- Logo --}}
                <a href="{{ route('home') }}" class="group flex items-center gap-2 text-xl font-bold text-gray-800">
                    <span class="flex h-9 w-9 items-center justify-center rounded-xl bg-gradient-to-br from-pink-500 to-purple-600 text-lg text-white transition-all duration-300 group-hover:shadow-lg group-hover:shadow-pink-200">&#9827;</span>
                    <span>FashionStore</span>
                </a>

                {{-- Navigasi desktop --}}
                <div class="hidden items-center gap-1 md:flex">
                    <a href="#produk-unggulan" data-nav-section="produk-unggulan" class="home-nav-link px-4 py-2 text-sm font-medium text-gray-600 transition-colors hover:text-pink-500">Koleksi</a>
                    <a href="#kategori" data-nav-section="kategori" class="home-nav-link px-4 py-2 text-sm font-medium text-gray-600 transition-colors hover:text-pink-500">Kategori</a>
                    <a href="#produk-terbaru" data-nav-section="produk-terbaru" class="home-nav-link px-4 py-2 text-sm font-medium text-gray-600 transition-colors hover:text-pink-500">Produk Terbaru</a>
                    <a href="#cara-belanja" data-nav-section="cara-belanja" class="home-nav-link px-4 py-2 text-sm font-medium text-gray-600 transition-colors hover:text-pink-500">Cara Belanja</a>

                    <div class="mx-2 h-6 w-px bg-gray-200"></div>

                    <a href="{{ route('login') }}" class="px-4 py-2 text-sm font-semibold text-gray-600 transition-colors hover:text-pink-500">Masuk</a>
                    <a href="{{ route('register') }}" class="ml-1 rounded-xl bg-gradient-to-r from-pink-500 to-purple-600 px-5 py-2.5 text-sm font-semibold text-white shadow-md transition-all duration-300 hover:from-pink-600 hover:to-purple-700 hover:shadow-lg hover:shadow-pink-200">
                        Daftar Gratis
                    </a>
                </div>

                {{-- Navigasi mobile --}}
                <div class="flex items-center gap-2 md:hidden">
                    <a href="{{ route('login') }}" class="rounded-lg px-3 py-2 text-sm font-semibold text-gray-600 hover:text-pink-500">Masuk</a>
                    <button id="homeMenuBtn" type="button" aria-label="Buka menu"
                        class="rounded-xl p-2.5 text-gray-700 transition-all hover:bg-pink-50 hover:text-pink-500">
                        <svg class="h-6 w-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"/>
                        </svg>
                    </button>
                </div>
            </div>

            {{-- Menu mobile --}}
            <div id="homeMobileMenu" class="hidden border-t border-gray-100 py-3 md:hidden">
                <div class="space-y-1">
                    <a href="#produk-unggulan" data-nav-section="produk-unggulan" class="home-nav-link home-nav-link-mobile flex items-center gap-3 rounded-xl px-4 py-3 text-sm font-medium text-gray-700 hover:bg-pink-50 hover:text-pink-500">Koleksi</a>
                    <a href="#kategori" data-nav-section="kategori" class="home-nav-link home-nav-link-mobile flex items-center gap-3 rounded-xl px-4 py-3 text-sm font-medium text-gray-700 hover:bg-pink-50 hover:text-pink-500">Kategori</a>
                    <a href="#produk-terbaru" data-nav-section="produk-terbaru" class="home-nav-link home-nav-link-mobile flex items-center gap-3 rounded-xl px-4 py-3 text-sm font-medium text-gray-700 hover:bg-pink-50 hover:text-pink-500">Produk Terbaru</a>
                    <a href="#cara-belanja" data-nav-section="cara-belanja" class="home-nav-link home-nav-link-mobile flex items-center gap-3 rounded-xl px-4 py-3 text-sm font-medium text-gray-700 hover:bg-pink-50 hover:text-pink-500">Cara Belanja</a>
                    <a href="{{ route('register') }}" class="mt-2 flex items-center justify-center rounded-xl bg-gradient-to-r from-pink-500 to-purple-600 px-4 py-3 text-sm font-semibold text-white">Daftar Gratis</a>
                </div>
            </div>
        </div>
    </nav>

    {{-- ============================================================ --}}
    {{-- HERO                                                         --}}
    {{-- ============================================================ --}}
    <header class="relative overflow-hidden text-white"
        style="background: linear-gradient(135deg, rgba(15, 23, 42, 0.78) 0%, rgba(190, 24, 93, 0.55) 50%, rgba(88, 28, 135, 0.72) 100%), url('https://images.unsplash.com/photo-1441986300917-64674bd600d8?auto=format&fit=crop&w=1920&q=80') center/cover no-repeat;">
        <div class="absolute -right-24 -top-24 h-96 w-96 rounded-full bg-white/5"></div>
        <div class="absolute -bottom-24 -left-24 h-80 w-80 rounded-full bg-white/5"></div>
        <div class="absolute left-1/4 top-1/3 h-4 w-4 rounded-full bg-white/20"></div>
        <div class="absolute bottom-1/3 right-1/4 h-3 w-3 rounded-full bg-white/20"></div>

        <div class="relative mx-auto max-w-7xl px-4 pb-24 pt-20 sm:px-6 md:pb-32 md:pt-28 lg:px-8">
            <div class="mx-auto max-w-3xl text-center">
                <span class="mb-5 inline-flex items-center gap-2 rounded-full border border-white/20 bg-white/15 px-4 py-1.5 text-sm font-medium text-white backdrop-blur-sm">
                    <span class="h-2 w-2 animate-pulse rounded-full bg-green-300"></span>
                    Koleksi Terbaru 2026
                </span>

                <h1 class="text-4xl font-bold leading-tight md:text-6xl">
                    Temukan Gaya Terbaikmu<br class="hidden sm:block">
                    di <span class="text-yellow-300">FashionStore</span>
                </h1>

                <p class="mx-auto mt-5 max-w-2xl text-base leading-relaxed text-pink-50 md:text-lg">
                    Jelajahi koleksi fashion pilihan tanpa perlu daftar. Lihat katalog, detail produk, dan harga
                    dengan bebas — akun baru dibutuhkan saat kamu siap checkout.
                </p>

                <div class="mt-8 flex flex-col justify-center gap-3 sm:flex-row">
                    <a href="#produk-unggulan"
                        class="rounded-full bg-white px-8 py-3.5 text-sm font-bold text-pink-600 shadow-lg transition-all duration-300 hover:-translate-y-0.5 hover:bg-pink-50 hover:shadow-xl md:text-base">
                        Jelajahi Koleksi
                    </a>
                    <a href="{{ route('register') }}"
                        class="rounded-full border-2 border-white/40 px-8 py-3.5 text-sm font-bold text-white transition-all duration-300 hover:border-white/70 hover:bg-white/10 md:text-base">
                        Buat Akun Gratis
                    </a>
                </div>

                <p class="mt-5 flex items-center justify-center gap-2 text-sm text-pink-100">
                    <svg class="h-4 w-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"/>
                    </svg>
                    Tidak perlu registrasi untuk melihat-lihat
                </p>
            </div>
        </div>

    </header>

    {{-- Statistik singkat (di luar header agar tidak terpotong overflow) --}}
    <div class="relative z-10 mx-auto -mt-12 max-w-5xl px-4 sm:px-6 lg:px-8">
        <div class="grid grid-cols-2 divide-gray-100 rounded-2xl border border-gray-100 bg-white p-2 text-gray-800 shadow-xl sm:grid-cols-4 sm:divide-x">
                <div class="px-4 py-4 text-center">
                    <p class="text-2xl font-bold text-pink-500">{{ $productCount }}</p>
                    <p class="mt-1 text-xs font-medium text-gray-500">Produk Pilihan</p>
                </div>
                <div class="px-4 py-4 text-center">
                    <p class="text-2xl font-bold text-pink-500">{{ $categories->count() }}</p>
                    <p class="mt-1 text-xs font-medium text-gray-500">Kategori Fashion</p>
                </div>
                <div class="px-4 py-4 text-center">
                    <p class="text-2xl font-bold text-pink-500">3</p>
                    <p class="mt-1 text-xs font-medium text-gray-500">Metode Pembayaran</p>
                </div>
                <div class="px-4 py-4 text-center">
                    <p class="text-2xl font-bold text-pink-500">24/7</p>
                    <p class="mt-1 text-xs font-medium text-gray-500">Belanja Kapan Saja</p>
                </div>
        </div>
    </div>

    {{-- ============================================================ --}}
    {{-- KEUNGGULAN                                                   --}}
    {{-- ============================================================ --}}
    <section class="mx-auto max-w-7xl px-4 pb-4 pt-24 sm:px-6 lg:px-8">
        <div class="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
            <div class="flex items-start gap-4 rounded-2xl border border-gray-100 bg-white p-5 shadow-sm">
                <span class="flex h-11 w-11 flex-shrink-0 items-center justify-center rounded-xl bg-pink-50 text-pink-500">
                    <svg class="h-5 w-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m5.618-4.016A11.955 11.955 0 0112 2.944a11.955 11.955 0 01-8.618 3.04A12.02 12.02 0 003 9c0 5.591 3.824 10.29 9 11.622 5.176-1.332 9-6.03 9-11.622 0-1.042-.133-2.052-.382-3.016z"/>
                    </svg>
                </span>
                <div>
                    <h3 class="text-sm font-bold text-gray-800">Kualitas Premium</h3>
                    <p class="mt-1 text-xs leading-relaxed text-gray-500">Produk fashion pilihan dengan bahan nyaman dan jahitan rapi.</p>
                </div>
            </div>

            <div class="flex items-start gap-4 rounded-2xl border border-gray-100 bg-white p-5 shadow-sm">
                <span class="flex h-11 w-11 flex-shrink-0 items-center justify-center rounded-xl bg-purple-50 text-purple-500">
                    <svg class="h-5 w-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 10h18M7 15h1m4 0h1m-7 4h12a3 3 0 003-3V8a3 3 0 00-3-3H6a3 3 0 00-3 3v8a3 3 0 003 3z"/>
                    </svg>
                </span>
                <div>
                    <h3 class="text-sm font-bold text-gray-800">Pembayaran Fleksibel</h3>
                    <p class="mt-1 text-xs leading-relaxed text-gray-500">Transfer bank, e-wallet, atau bayar di tempat (COD).</p>
                </div>
            </div>

            <div class="flex items-start gap-4 rounded-2xl border border-gray-100 bg-white p-5 shadow-sm">
                <span class="flex h-11 w-11 flex-shrink-0 items-center justify-center rounded-xl bg-orange-50 text-orange-500">
                    <svg class="h-5 w-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 16V6a1 1 0 00-1-1H4a1 1 0 00-1 1v10a1 1 0 001 1h1m8-1a1 1 0 01-1 1H9m4-1V8a1 1 0 011-1h2.586a1 1 0 01.707.293l3.414 3.414a1 1 0 01.293.707V16a1 1 0 01-1 1h-1m-6-1a2 2 0 104 0m-4 0a2 2 0 11-4 0m12 0a2 2 0 104 0"/>
                    </svg>
                </span>
                <div>
                    <h3 class="text-sm font-bold text-gray-800">Ongkir Transparan</h3>
                    <p class="mt-1 text-xs leading-relaxed text-gray-500">Ongkos kirim flat Rp 15.000, tanpa biaya tersembunyi.</p>
                </div>
            </div>

            <div class="flex items-start gap-4 rounded-2xl border border-gray-100 bg-white p-5 shadow-sm">
                <span class="flex h-11 w-11 flex-shrink-0 items-center justify-center rounded-xl bg-green-50 text-green-500">
                    <svg class="h-5 w-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M18.364 5.636a9 9 0 010 12.728m-2.829-2.829a5 5 0 000-7.07m-7.07 7.07a5 5 0 010-7.07m-2.829 9.9a9 9 0 010-12.728"/>
                    </svg>
                </span>
                <div>
                    <h3 class="text-sm font-bold text-gray-800">Belanja Tanpa Ribet</h3>
                    <p class="mt-1 text-xs leading-relaxed text-gray-500">Lihat-lihat dulu, daftar hanya saat siap melakukan checkout.</p>
                </div>
            </div>
        </div>
    </section>

    {{-- ============================================================ --}}
    {{-- KATEGORI                                                     --}}
    {{-- ============================================================ --}}
    @if($categories->count())
    <section id="kategori" class="mx-auto max-w-7xl scroll-mt-20 px-4 py-16 sm:px-6 lg:px-8">
        <div class="mb-8 flex flex-col justify-between gap-3 sm:flex-row sm:items-end">
            <div>
                <span class="text-xs font-bold uppercase tracking-widest text-pink-500">Kategori</span>
                <h2 class="mt-1 text-2xl font-bold text-gray-800 md:text-3xl">Temukan Gayamu</h2>
                <p class="mt-1 text-sm text-gray-500">Pilih kategori favoritmu dan mulai jelajahi koleksinya.</p>
            </div>
            <a href="{{ route('store.index') }}" class="inline-flex items-center gap-1 text-sm font-semibold text-pink-500 transition hover:text-pink-600">
                Lihat Semua Produk
                <svg class="h-4 w-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/>
                </svg>
            </a>
        </div>

        <div class="grid grid-cols-2 gap-4 sm:grid-cols-3 lg:grid-cols-5">
            @foreach($categories as $category)
            <a href="{{ route('store.index', ['category' => $category->id]) }}"
                class="group relative aspect-[4/5] overflow-hidden rounded-2xl border border-gray-100 bg-gray-100 shadow-sm transition-all duration-300 hover:-translate-y-1 hover:shadow-xl">
                @if($category->image)
                    <img src="{{ $category->image }}" alt="{{ $category->name }}"
                        class="h-full w-full object-cover transition-transform duration-500 group-hover:scale-110">
                @else
                    <div class="flex h-full w-full items-center justify-center bg-gradient-to-br from-pink-100 to-purple-200">
                        <span class="text-4xl text-white/70">&#9827;</span>
                    </div>
                @endif

                <div class="absolute inset-0 bg-gradient-to-t from-gray-900/85 via-gray-900/10 to-transparent"></div>

                <div class="absolute inset-x-0 bottom-0 p-4 text-white">
                    <h3 class="text-sm font-bold sm:text-base">{{ $category->name }}</h3>
                    <p class="mt-1 text-xs text-gray-200">{{ $category->products_count }} produk</p>
                    <span class="mt-3 inline-flex items-center gap-1 text-xs font-semibold text-pink-200 opacity-0 transition-all duration-300 group-hover:opacity-100">
                        Jelajahi
                        <svg class="h-3.5 w-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/>
                        </svg>
                    </span>
                </div>
            </a>
            @endforeach
        </div>
    </section>
    @endif

    {{-- ============================================================ --}}
    {{-- PRODUK UNGGULAN                                              --}}
    {{-- ============================================================ --}}
    @if($featured->isNotEmpty())
    <section id="produk-unggulan" class="scroll-mt-20 bg-white py-16">
        <div class="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
            <div class="mb-8 flex flex-col justify-between gap-3 sm:flex-row sm:items-end">
                <div>
                    <span class="text-xs font-bold uppercase tracking-widest text-pink-500">Pilihan Terbaik</span>
                    <h2 class="mt-1 text-2xl font-bold text-gray-800 md:text-3xl">Produk Unggulan</h2>
                    <p class="mt-1 text-sm text-gray-500">Koleksi favorit yang paling banyak dicari.</p>
                </div>
                <a href="{{ route('store.index') }}" class="inline-flex items-center gap-1 text-sm font-semibold text-pink-500 transition hover:text-pink-600">
                    Lihat Semua
                    <svg class="h-4 w-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/>
                    </svg>
                </a>
            </div>

            <div class="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-4">
                @foreach($featured as $product)
                    @include('partials.product-card', ['product' => $product])
                @endforeach
            </div>
        </div>
    </section>
    @endif

    {{-- ============================================================ --}}
    {{-- PRODUK TERBARU                                               --}}
    {{-- ============================================================ --}}
    @if($latest->isNotEmpty())
    <section id="produk-terbaru" class="mx-auto max-w-7xl scroll-mt-20 px-4 py-16 sm:px-6 lg:px-8">
        <div class="mb-8 flex flex-col justify-between gap-3 sm:flex-row sm:items-end">
            <div>
                <span class="text-xs font-bold uppercase tracking-widest text-pink-500">Baru Masuk</span>
                <h2 class="mt-1 text-2xl font-bold text-gray-800 md:text-3xl">Produk Terbaru</h2>
                <p class="mt-1 text-sm text-gray-500">Update koleksi terbaru dari FashionStore.</p>
            </div>
            <a href="{{ route('store.index') }}" class="inline-flex items-center gap-1 text-sm font-semibold text-pink-500 transition hover:text-pink-600">
                Buka Katalog Lengkap
                <svg class="h-4 w-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/>
                </svg>
            </a>
        </div>

        <div class="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-4">
            @foreach($latest as $product)
                @include('partials.product-card', ['product' => $product])
            @endforeach
        </div>
    </section>
    @endif

    {{-- ============================================================ --}}
    {{-- CARA BELANJA                                                 --}}
    {{-- ============================================================ --}}
    <section id="cara-belanja" class="scroll-mt-20 bg-white py-16">
        <div class="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
            <div class="mx-auto max-w-2xl text-center">
                <span class="text-xs font-bold uppercase tracking-widest text-pink-500">Mudah & Cepat</span>
                <h2 class="mt-1 text-2xl font-bold text-gray-800 md:text-3xl">Cara Belanja di FashionStore</h2>
                <p class="mt-2 text-sm text-gray-500">Tiga langkah sederhana untuk mendapatkan fashion favoritmu.</p>
            </div>

            <div class="mt-10 grid grid-cols-1 gap-6 md:grid-cols-3">
                <div class="relative rounded-2xl border border-gray-100 bg-gray-50 p-6">
                    <span class="flex h-12 w-12 items-center justify-center rounded-full bg-gradient-to-br from-pink-500 to-purple-600 text-lg font-bold text-white shadow-lg shadow-pink-200">1</span>
                    <h3 class="mt-5 text-lg font-bold text-gray-800">Jelajahi Koleksi</h3>
                    <p class="mt-2 text-sm leading-relaxed text-gray-500">Buka katalog dan lihat detail produk tanpa perlu membuat akun terlebih dahulu.</p>
                </div>

                <div class="relative rounded-2xl border border-gray-100 bg-gray-50 p-6">
                    <span class="flex h-12 w-12 items-center justify-center rounded-full bg-gradient-to-br from-pink-500 to-purple-600 text-lg font-bold text-white shadow-lg shadow-pink-200">2</span>
                    <h3 class="mt-5 text-lg font-bold text-gray-800">Daftar Saat Siap Membeli</h3>
                    <p class="mt-2 text-sm leading-relaxed text-gray-500">Buat akun gratis dalam hitungan detik untuk menyimpan pesanan dan data pengirimanmu.</p>
                </div>

                <div class="relative rounded-2xl border border-gray-100 bg-gray-50 p-6">
                    <span class="flex h-12 w-12 items-center justify-center rounded-full bg-gradient-to-br from-pink-500 to-purple-600 text-lg font-bold text-white shadow-lg shadow-pink-200">3</span>
                    <h3 class="mt-5 text-lg font-bold text-gray-800">Checkout & Bayar</h3>
                    <p class="mt-2 text-sm leading-relaxed text-gray-500">Pilih transfer bank, e-wallet, atau COD. Pesanan langsung diproses setelahnya.</p>
                </div>
            </div>
        </div>
    </section>

    {{-- ============================================================ --}}
    {{-- CTA REGISTRASI                                               --}}
    {{-- ============================================================ --}}
    <section class="mx-auto max-w-7xl px-4 py-16 sm:px-6 lg:px-8">
        <div class="relative overflow-hidden rounded-3xl bg-gradient-to-r from-purple-600 via-pink-500 to-orange-400 shadow-xl">
            <div class="absolute -right-16 -top-16 h-64 w-64 rounded-full bg-white/10"></div>
            <div class="absolute -bottom-16 -left-16 h-56 w-56 rounded-full bg-white/10"></div>
            <div class="relative flex flex-col items-center justify-between gap-8 px-6 py-12 md:flex-row md:px-12 md:py-14">
                <div class="max-w-2xl text-center text-white md:text-left">
                    <span class="text-sm font-semibold uppercase tracking-widest text-yellow-300">Gratis & Tanpa Biaya</span>
                    <h2 class="mt-2 text-2xl font-bold md:text-3xl">Siap mulai belanja?</h2>
                    <p class="mt-2 text-sm leading-relaxed text-pink-50 md:text-base">
                        Buat akun sekarang untuk checkout lebih cepat dan pantau status pesananmu.
                        Daftar gratis, tanpa biaya bulanan.
                    </p>
                </div>
                <div class="flex flex-shrink-0 flex-col gap-3 sm:flex-row">
                    <a href="{{ route('register') }}" class="rounded-full bg-white px-7 py-3.5 text-center text-sm font-bold text-pink-600 shadow-lg transition-all duration-300 hover:-translate-y-0.5 hover:bg-pink-50">
                        Daftar Sekarang
                    </a>
                    <a href="{{ route('login') }}" class="rounded-full border-2 border-white/50 px-7 py-3.5 text-center text-sm font-bold text-white transition-all duration-300 hover:border-white hover:bg-white/10">
                        Sudah Punya Akun
                    </a>
                </div>
            </div>
        </div>
    </section>

    {{-- ============================================================ --}}
    {{-- FOOTER                                                       --}}
    {{-- ============================================================ --}}
    <footer class="bg-gray-900 text-gray-400">
        <div class="h-2 bg-gradient-to-r from-pink-500 via-purple-500 to-pink-500"></div>

        <div class="mx-auto max-w-7xl px-4 py-14 sm:px-6 lg:px-8">
            <div class="mb-10 grid grid-cols-1 gap-10 sm:grid-cols-2 lg:grid-cols-4">
                <div>
                    <a href="{{ route('home') }}" class="mb-4 flex items-center gap-2 text-xl font-bold text-white">
                        <span class="flex h-9 w-9 items-center justify-center rounded-xl bg-gradient-to-br from-pink-500 to-purple-600 text-lg text-white">&#9827;</span>
                        <span>FashionStore</span>
                    </a>
                    <p class="mb-5 text-sm leading-relaxed text-gray-500">Toko fashion online terpercaya dengan koleksi terbaru dan stylish untuk setiap kesempatan.</p>
                    <div class="flex items-center gap-3">
                        <a href="#" aria-label="Facebook" class="flex h-9 w-9 items-center justify-center rounded-xl bg-gray-800 text-gray-400 transition-all duration-300 hover:bg-pink-500 hover:text-white">
                            <svg class="h-4 w-4" fill="currentColor" viewBox="0 0 24 24"><path d="M22 12c0-5.523-4.477-10-10-10S2 6.477 2 12c0 4.991 3.657 9.128 8.438 9.878v-6.987h-2.54V12h2.54V9.797c0-2.506 1.492-3.89 3.777-3.89 1.094 0 2.238.195 2.238.195v2.46h-1.26c-1.243 0-1.63.771-1.63 1.562V12h2.773l-.443 2.89h-2.33v6.988C18.343 21.128 22 16.991 22 12z"/></svg>
                        </a>
                        <a href="#" aria-label="Instagram" class="flex h-9 w-9 items-center justify-center rounded-xl bg-gray-800 text-gray-400 transition-all duration-300 hover:bg-pink-500 hover:text-white">
                            <svg class="h-4 w-4" fill="currentColor" viewBox="0 0 24 24"><path d="M12.315 2c2.43 0 2.784.013 3.808.06 1.064.049 1.791.218 2.427.465a4.902 4.902 0 011.772 1.153 4.902 4.902 0 011.153 1.772c.247.636.416 1.363.465 2.427.048 1.067.06 1.407.06 4.123v.08c0 2.643-.012 2.987-.06 4.043-.049 1.064-.218 1.791-.465 2.427a4.902 4.902 0 01-1.153 1.772 4.902 4.902 0 01-1.772 1.153c-.636.247-1.363.416-2.427.465-1.067.048-1.407.06-4.123.06h-.08c-2.643 0-2.987-.012-4.043-.06-1.064-.049-1.791-.218-2.427-.465a4.902 4.902 0 01-1.772-1.153 4.902 4.902 0 01-1.153-1.772c-.247-.636-.416-1.363-.465-2.427-.047-1.024-.06-1.379-.06-3.808v-.63c0-2.43.013-2.784.06-3.808.049-1.064.218-1.791.465-2.427a4.902 4.902 0 011.153-1.772A4.902 4.902 0 016.11 2.525c.636-.247 1.363-.416 2.427-.465C8.83 2.012 9.185 2 11.615 2h.7zm-.08 1.802h-.468c-2.456 0-2.784.011-3.776.058-.994.046-1.653.203-2.26.433a3.065 3.065 0 00-1.107.72 3.065 3.065 0 00-.72 1.108c-.23.607-.387 1.266-.433 2.26-.047.992-.058 1.32-.058 3.776v.468c0 2.456.011 2.784.058 3.776.046.994.203 1.653.433 2.26.184.48.41.84.72 1.107.267.31.627.536 1.108.72.607.23 1.266.387 2.26.433.992.047 1.32.058 3.776.058h.468c2.455 0 2.784-.011 3.776-.058.994-.046 1.653-.203 2.26-.433a3.065 3.065 0 001.107-.72 3.065 3.065 0 00.72-1.108c.23-.607.387-1.266.433-2.26.047-.992.058-1.32.058-3.776v-.468c0-2.455-.011-2.784-.058-3.776-.046-.994-.203-1.653-.433-2.26a3.065 3.065 0 00-.72-1.107 3.065 3.065 0 00-1.108-.72c-.607-.23-1.266-.387-2.26-.433-.992-.047-1.32-.058-3.776-.058zm-.08 4.794a4.5 4.5 0 110 9 4.5 4.5 0 010-9zm0 1.8a2.7 2.7 0 100 5.4 2.7 2.7 0 000-5.4zm5.256-.216a1.08 1.08 0 110 2.16 1.08 1.08 0 010-2.16z"/></svg>
                        </a>
                        <a href="#" aria-label="Twitter" class="flex h-9 w-9 items-center justify-center rounded-xl bg-gray-800 text-gray-400 transition-all duration-300 hover:bg-pink-500 hover:text-white">
                            <svg class="h-4 w-4" fill="currentColor" viewBox="0 0 24 24"><path d="M8.29 20.251c7.547 0 11.675-6.253 11.675-11.675 0-.178 0-.355-.012-.53A8.348 8.348 0 0022 5.92a8.19 8.19 0 01-2.357.646 4.118 4.118 0 001.804-2.27 8.224 8.224 0 01-2.605.996 4.107 4.107 0 00-6.993 3.743 11.65 11.65 0 01-8.457-4.287 4.106 4.106 0 001.27 5.477A4.072 4.072 0 012.8 9.713v.052a4.105 4.105 0 003.292 4.022 4.095 4.095 0 01-1.853.07 4.108 4.108 0 003.834 2.85A8.233 8.233 0 012 18.407a11.616 11.616 0 006.29 1.84"/></svg>
                        </a>
                    </div>
                </div>

                <div>
                    <h4 class="mb-4 text-sm font-semibold uppercase tracking-wider text-white">Jelajahi</h4>
                    <ul class="space-y-3 text-sm">
                        <li><a href="{{ route('store.index') }}" class="flex items-center gap-2 text-gray-500 transition-colors duration-200 hover:text-pink-400"><span class="h-1 w-1 rounded-full bg-gray-600"></span>Semua Produk</a></li>
                        <li><a href="#kategori" class="flex items-center gap-2 text-gray-500 transition-colors duration-200 hover:text-pink-400"><span class="h-1 w-1 rounded-full bg-gray-600"></span>Kategori</a></li>
                        <li><a href="#produk-terbaru" class="flex items-center gap-2 text-gray-500 transition-colors duration-200 hover:text-pink-400"><span class="h-1 w-1 rounded-full bg-gray-600"></span>Produk Terbaru</a></li>
                        <li><a href="#cara-belanja" class="flex items-center gap-2 text-gray-500 transition-colors duration-200 hover:text-pink-400"><span class="h-1 w-1 rounded-full bg-gray-600"></span>Cara Belanja</a></li>
                    </ul>
                </div>

                <div>
                    <h4 class="mb-4 text-sm font-semibold uppercase tracking-wider text-white">Akun</h4>
                    <ul class="space-y-3 text-sm">
                        <li><a href="{{ route('login') }}" class="flex items-center gap-2 text-gray-500 transition-colors duration-200 hover:text-pink-400"><span class="h-1 w-1 rounded-full bg-gray-600"></span>Masuk</a></li>
                        <li><a href="{{ route('register') }}" class="flex items-center gap-2 text-gray-500 transition-colors duration-200 hover:text-pink-400"><span class="h-1 w-1 rounded-full bg-gray-600"></span>Daftar Gratis</a></li>
                    </ul>
                </div>

                <div>
                    <h4 class="mb-4 text-sm font-semibold uppercase tracking-wider text-white">Kontak</h4>
                    <ul class="space-y-3 text-sm">
                        <li class="flex items-start gap-3 text-gray-500">
                            <svg class="mt-0.5 h-4 w-4 flex-shrink-0 text-gray-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"/></svg>
                            <span>admin@fashionstore.id</span>
                        </li>
                        <li class="flex items-start gap-3 text-gray-500">
                            <svg class="mt-0.5 h-4 w-4 flex-shrink-0 text-gray-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 5a2 2 0 012-2h3.28a1 1 0 01.948.684l1.498 4.493a1 1 0 01-.502 1.21l-2.257 1.13a11.042 11.042 0 005.516 5.516l1.13-2.257a1 1 0 011.21-.502l4.493 1.498a1 1 0 01.684.949V19a2 2 0 01-2 2h-1C9.716 21 3 14.284 3 6V5z"/></svg>
                            <span>+62 812 3456 7890</span>
                        </li>
                        <li class="flex items-start gap-3 text-gray-500">
                            <svg class="mt-0.5 h-4 w-4 flex-shrink-0 text-gray-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z"/><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 11a3 3 0 11-6 0 3 3 0 016 0z"/></svg>
                            <span>Jakarta, Indonesia</span>
                        </li>
                    </ul>
                </div>
            </div>

            <div class="flex flex-col items-center justify-between gap-4 border-t border-gray-800 pt-6 sm:flex-row">
                <p class="text-sm text-gray-600">&copy; {{ date('Y') }} FashionStore. All rights reserved.</p>
                <div class="flex items-center gap-4 text-xs text-gray-600">
                    <a href="#" class="transition-colors hover:text-pink-400">Kebijakan Privasi</a>
                    <span class="h-1 w-1 rounded-full bg-gray-700"></span>
                    <a href="#" class="transition-colors hover:text-pink-400">Syarat &amp; Ketentuan</a>
                </div>
            </div>
        </div>
    </footer>

    {{-- Script menu mobile & status aktif navigasi --}}
    <script>
        document.getElementById('homeMenuBtn')?.addEventListener('click', function () {
            document.getElementById('homeMobileMenu')?.classList.toggle('hidden');
        });

        // Tutup menu mobile setelah salah satu anchor diklik
        document.querySelectorAll('#homeMobileMenu a[href^="#"]').forEach(function (link) {
            link.addEventListener('click', function () {
                document.getElementById('homeMobileMenu')?.classList.add('hidden');
            });
        });

        // Sorot menu sesuai bagian yang sedang dilihat.
        // Urutan section mengikuti urutan aslinya di halaman:
        // Kategori lebih dulu, baru Produk Unggulan (menu Koleksi).
        const homeNavLinks = document.querySelectorAll('[data-nav-section]');
        const homeSections = ['kategori', 'produk-unggulan', 'produk-terbaru', 'cara-belanja']
            .map(function (id) { return document.getElementById(id); })
            .filter(Boolean);

        function setActiveHomeNav(id) {
            homeNavLinks.forEach(function (link) {
                const isActive = link.dataset.navSection === id;

                link.classList.toggle('is-active', isActive);

                if (isActive) {
                    link.setAttribute('aria-current', 'location');
                } else {
                    link.removeAttribute('aria-current');
                }
            });
        }

        let homeNavTicking = false;

        function updateActiveHomeNav() {
            // Kompensasi navbar sticky + jarak nyaman di atas section
            const offset = 96;
            let activeId = null;
            let closestTop = -Infinity;

            // Pilih section yang paling dekat dengan posisi scroll saat ini
            // (bukan section pertama dalam urutan menu).
            homeSections.forEach(function (section) {
                const top = section.getBoundingClientRect().top;

                if (top <= offset && top > closestTop) {
                    closestTop = top;
                    activeId = section.id;
                }
            });

            // Saat sudah di dasar halaman, menu terakhir tetap aktif
            if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 4) {
                activeId = homeSections.length ? homeSections[homeSections.length - 1].id : activeId;
            }

            setActiveHomeNav(activeId);
            homeNavTicking = false;
        }

        window.addEventListener('scroll', function () {
            if (!homeNavTicking) {
                window.requestAnimationFrame(updateActiveHomeNav);
                homeNavTicking = true;
            }
        }, { passive: true });

        window.addEventListener('resize', updateActiveHomeNav);
        updateActiveHomeNav();
    </script>
</body>
</html>
