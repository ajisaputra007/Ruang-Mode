{{-- MEMPERLUAS LAYOUT 'layouts.store' --}}
{{-- Artinya file ini akan mengisi bagian @yield('content') di layout utama --}}
@extends('layouts.store')

{{-- JUDUL HALAMAN --}}
@section('title', 'Beranda - FashionStore')

{{-- KONTEN UTAMA --}}
@section('content')

{{-- ============================================================ --}}
{{-- SECTION 1: HERO / BANNER UTAMA                              --}}
{{-- Menampilkan gambar toko baju sebagai background dengan       --}}
{{-- overlay gradien gelap pink-purple agar teks terbaca          --}}
{{-- ============================================================ --}}
<div class="relative text-white overflow-hidden" style="background: linear-gradient(135deg, rgba(0,0,0,0.7) 0%, rgba(219,39,119,0.4) 50%, rgba(88,28,135,0.6) 100%), url('https://images.unsplash.com/photo-1441986300917-64674bd600d8?auto=format&fit=crop&w=1920&q=80') center/cover no-repeat;">
    
    {{-- Elemen dekoratif: lingkaran transparan untuk efek visual --}}
    <div class="absolute top-0 right-0 w-96 h-96 bg-white/5 rounded-full -translate-y-1/2 translate-x-1/2"></div>
    <div class="absolute bottom-0 left-0 w-72 h-72 bg-white/5 rounded-full translate-y-1/2 -translate-x-1/2"></div>
    <div class="absolute top-1/2 left-1/4 w-4 h-4 bg-white/20 rounded-full"></div>
    <div class="absolute top-1/4 right-1/3 w-3 h-3 bg-white/20 rounded-full"></div>
    <div class="absolute bottom-1/3 right-1/4 w-5 h-5 bg-white/20 rounded-full"></div>

    <div class="relative max-w-7xl mx-auto px-4 py-20 md:py-28">
        <div class="text-center max-w-3xl mx-auto">
            {{-- Badge "New Collection" dengan efek transparan --}}
            <span class="inline-block bg-white/20 text-white text-sm px-4 py-1.5 rounded-full mb-4 backdrop-blur-sm">&#9733; New Collection 2026</span>
            
            {{-- Judul utama dengan aksen kuning pada kata "Fashion" --}}
            <h1 class="text-4xl md:text-6xl font-bold mb-4 leading-tight">Koleksi <span class="text-yellow-300">Fashion</span> Terbaru</h1>
            
            {{-- Deskripsi singkat --}}
            <p class="text-lg md:text-xl text-pink-100 mb-8 max-w-2xl mx-auto">Temukan gaya terbaik untuk setiap kesempatan. Dari casual hingga formal, kami punya semuanya.</p>
            
            {{-- Tombol CTA (Call to Action) --}}
            <div class="flex flex-col sm:flex-row gap-3 justify-center">
                <a href="#products" class="bg-white text-pink-600 px-8 py-3.5 rounded-full font-semibold hover:bg-pink-50 hover:shadow-lg hover:shadow-white/25 transition-all duration-300">Belanja Sekarang</a>
                @auth
                    <a href="{{ route('store.orders') }}" class="border-2 border-white/40 text-white px-8 py-3.5 rounded-full font-semibold hover:bg-white/10 hover:border-white/60 transition-all duration-300">Lihat Pesanan</a>
                @else
                    <a href="{{ route('register') }}" class="border-2 border-white/40 text-white px-8 py-3.5 rounded-full font-semibold hover:bg-white/10 hover:border-white/60 transition-all duration-300">Daftar</a>
                @endauth
            </div>

            @guest
                <p class="mt-5 text-sm text-pink-100">Tidak perlu daftar untuk melihat katalog — akun dibutuhkan saat checkout.</p>
            @endguest
        </div>
    </div>
</div>

{{-- ============================================================ --}}
{{-- SECTION: KATEGORI                                            --}}
{{-- ============================================================ --}}
@if($categories->count())
<section id="kategori" class="max-w-7xl mx-auto px-4 py-16 scroll-mt-20">
    <div class="flex flex-col sm:flex-row sm:items-end justify-between gap-3 mb-8">
        <div>
            <span class="text-xs font-bold uppercase tracking-widest text-pink-500">Kategori</span>
            <h2 class="text-2xl md:text-3xl font-bold text-gray-800 mt-1">Temukan Gayamu</h2>
            <p class="text-gray-500 text-sm mt-1">Pilih kategori favoritmu dan mulai jelajahi koleksinya.</p>
        </div>
        <a href="#products" class="inline-flex items-center gap-1 text-sm font-semibold text-pink-500 hover:text-pink-600 transition">
            Lihat Semua Produk
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
        </a>
    </div>

    <div class="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-5 gap-4">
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
                    <p class="text-xs text-gray-200 mt-1">{{ $category->products_count }} produk</p>
                </div>
            </a>
        @endforeach
    </div>
</section>
@endif

{{-- ============================================================ --}}
{{-- SECTION 2: PRODUK UNGGULAN (FEATURED PRODUCTS)               --}}
{{-- Hanya tampil jika ada produk dengan is_featured = true        --}}
{{-- Tampilan: grid 4 kolom dengan card yang punya hover effect   --}}
{{-- ============================================================ --}}
@if($featured->count())
<div id="produk-unggulan" class="max-w-7xl mx-auto px-4 py-16 scroll-mt-20">
    {{-- Header section dengan link "Lihat Semua" --}}
    <div class="flex items-center justify-between mb-8">
        <div>
            <h2 class="text-2xl md:text-3xl font-bold text-gray-800">Produk Unggulan</h2>
            <p class="text-gray-500 text-sm mt-1">Koleksi pilihan terbaik untukmu</p>
        </div>
        <a href="#products" class="hidden sm:flex items-center gap-1 text-pink-500 font-semibold text-sm hover:text-pink-600 transition">
            Lihat Semua
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
        </a>
    </div>

    {{-- Grid produk: 1 kolom di HP, 2 di tablet, 4 di desktop --}}
    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
        @foreach($featured as $product)
            @include('partials.product-card', ['product' => $product, 'showBuy' => true])
        @endforeach
    </div>
</div>
@endif

{{-- ============================================================ --}}
{{-- SECTION: PRODUK TERBARU                                      --}}
{{-- ============================================================ --}}
@if($latest->count())
<div id="produk-terbaru" class="max-w-7xl mx-auto px-4 py-16 scroll-mt-20">
    <div class="flex items-center justify-between mb-8 gap-4">
        <div>
            <span class="text-xs font-bold uppercase tracking-widest text-pink-500">Baru Masuk</span>
            <h2 class="text-2xl md:text-3xl font-bold text-gray-800 mt-1">Produk Terbaru</h2>
            <p class="text-gray-500 text-sm mt-1">Update koleksi terbaru dari FashionStore.</p>
        </div>
        <a href="#products" class="hidden sm:flex items-center gap-1 text-pink-500 font-semibold text-sm hover:text-pink-600 transition">
            Buka Katalog Lengkap
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
        </a>
    </div>

    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
        @foreach($latest as $product)
            @include('partials.product-card', ['product' => $product, 'showBuy' => true])
        @endforeach
    </div>
</div>
@endif

{{-- ============================================================ --}}
{{-- SECTION 3: PROMO BANNER                                      --}}
{{-- Banner promosi dengan gradien warna-warni, selalu tampil     --}}
{{-- ============================================================ --}}
<div class="max-w-7xl mx-auto px-4 py-8">
    <div class="relative bg-gradient-to-r from-purple-600 via-pink-500 to-orange-400 rounded-3xl overflow-hidden">
        <div class="absolute top-0 right-0 w-64 h-64 bg-white/5 rounded-full -translate-y-1/2 translate-x-1/2"></div>
        <div class="absolute bottom-0 left-0 w-48 h-48 bg-white/5 rounded-full translate-y-1/2 -translate-x-1/2"></div>
        <div class="relative px-8 py-12 md:py-16 md:px-12 text-white">
            <div class="flex flex-col md:flex-row items-center justify-between gap-6">
                <div>
                    <span class="text-yellow-300 font-semibold text-sm uppercase tracking-wider">Limited Offer</span>
                    <h3 class="text-2xl md:text-3xl font-bold mt-2">Diskon Spesial Hingga 50%</h3>
                    <p class="text-pink-100 mt-2 max-w-lg">Dapatkan fashion terbaik dengan harga spesial. Periode terbatas, jangan sampai kelewatan!</p>
                </div>
                <a href="#products" class="flex-shrink-0 bg-white text-pink-600 px-8 py-3.5 rounded-full font-semibold hover:bg-pink-50 hover:shadow-lg transition-all duration-300 shadow-lg">Belanja Sekarang</a>
            </div>
        </div>
    </div>
</div>

{{-- ============================================================ --}}
{{-- SECTION 4: SEMUA PRODUK                                      --}}
{{-- Menampilkan semua produk dengan fitur pencarian & filter      --}}
{{-- ============================================================ --}}
<div id="products" class="max-w-7xl mx-auto px-4 py-12">
    {{-- Header dengan form search & filter kategori --}}
    <div class="flex flex-col md:flex-row justify-between items-start md:items-center mb-8 gap-4">
        <div>
            <h2 class="text-2xl md:text-3xl font-bold text-gray-800">Semua Produk</h2>
            <p class="text-gray-500 text-sm mt-1">Jelajahi koleksi lengkap kami</p>
        </div>
        
        {{-- Form filter: method GET agar parameter muncul di URL (bisa di-bookmark) --}}
        <form method="GET" action="{{ route('store.index') }}" class="flex flex-wrap gap-3">
            {{-- Input pencarian dengan icon search di dalamnya --}}
            <div class="relative">
                <svg class="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/></svg>
                <input type="text" name="search" value="{{ request('search') }}" placeholder="Cari produk..." class="pl-10 pr-4 py-2.5 border border-gray-200 rounded-xl text-sm focus:ring-2 focus:ring-pink-500 focus:border-transparent bg-gray-50 w-full md:w-48">
            </div>
            
            {{-- Dropdown filter kategori --}}
            <select name="category" class="px-4 py-2.5 border border-gray-200 rounded-xl text-sm bg-gray-50 focus:ring-2 focus:ring-pink-500 focus:border-transparent">
                <option value="">Semua Kategori</option>
                @foreach($categories as $cat)
                    <option value="{{ $cat->id }}" {{ request('category') == $cat->id ? 'selected' : '' }}>{{ $cat->name }}</option>
                @endforeach
            </select>
            
            <button type="submit" class="bg-gradient-to-r from-pink-500 to-pink-600 text-white px-5 py-2.5 rounded-xl text-sm font-semibold hover:from-pink-600 hover:to-pink-700 transition-all duration-300 shadow-md hover:shadow-pink-200">Filter</button>
        </form>
    </div>

    {{-- Jika tidak ada produk --}}
    @if($products->isEmpty())
        <div class="text-center py-20">
            {{-- Icon kotak kosong --}}
            <svg class="w-16 h-16 mx-auto text-gray-300 mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M20 13V6a2 2 0 00-2-2H6a2 2 0 00-2 2v7m16 0v5a2 2 0 01-2 2H6a2 2 0 01-2-2v-5m16 0h-2.586a1 1 0 00-.707.293l-2.414 2.414a1 1 0 01-.707.293h-3.172a1 1 0 01-.707-.293l-2.414-2.414A1 1 0 006.586 13H4"/></svg>
            <p class="text-gray-400 text-lg">Tidak ada produk ditemukan.</p>
            <a href="{{ route('store.index') }}" class="inline-block mt-3 text-pink-500 font-semibold hover:text-pink-600 transition">Reset Filter</a>
        </div>
    @else
        {{-- Grid produk (sama seperti featured) --}}
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
            @foreach($products as $product)
                @include('partials.product-card', ['product' => $product, 'showBuy' => true])
            @endforeach
        </div>

        {{-- Navigasi halaman (pagination) --}}
        <div class="mt-12">
            {{ $products->links() }}
        </div>
    @endif
</div>

{{-- ============================================================ --}}
{{-- SECTION: CARA BELANJA                                        --}}
{{-- ============================================================ --}}
<section id="cara-belanja" class="scroll-mt-20 bg-white py-16">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="max-w-2xl mx-auto text-center">
            <span class="text-xs font-bold uppercase tracking-widest text-pink-500">Mudah &amp; Cepat</span>
            <h2 class="text-2xl md:text-3xl font-bold text-gray-800 mt-1">Cara Belanja di FashionStore</h2>
            <p class="text-gray-500 text-sm mt-2">Tiga langkah sederhana untuk mendapatkan fashion favoritmu.</p>
        </div>

        <div class="mt-10 grid grid-cols-1 md:grid-cols-3 gap-6">
            <div class="relative rounded-2xl border border-gray-100 bg-gray-50 p-6">
                <span class="flex h-12 w-12 items-center justify-center rounded-full bg-gradient-to-br from-pink-500 to-purple-600 text-lg font-bold text-white shadow-lg shadow-pink-200">1</span>
                <h3 class="text-lg font-bold text-gray-800 mt-5">Jelajahi Koleksi</h3>
                <p class="text-gray-500 text-sm leading-relaxed mt-2">Buka katalog dan lihat detail produk tanpa perlu membuat akun terlebih dahulu.</p>
            </div>

            <div class="relative rounded-2xl border border-gray-100 bg-gray-50 p-6">
                <span class="flex h-12 w-12 items-center justify-center rounded-full bg-gradient-to-br from-pink-500 to-purple-600 text-lg font-bold text-white shadow-lg shadow-pink-200">2</span>
                <h3 class="text-lg font-bold text-gray-800 mt-5">Daftar Saat Siap Membeli</h3>
                <p class="text-gray-500 text-sm leading-relaxed mt-2">Buat akun gratis dalam hitungan detik untuk menyimpan pesanan dan data pengirimanmu.</p>
            </div>

            <div class="relative rounded-2xl border border-gray-100 bg-gray-50 p-6">
                <span class="flex h-12 w-12 items-center justify-center rounded-full bg-gradient-to-br from-pink-500 to-purple-600 text-lg font-bold text-white shadow-lg shadow-pink-200">3</span>
                <h3 class="text-lg font-bold text-gray-800 mt-5">Checkout &amp; Bayar</h3>
                <p class="text-gray-500 text-sm leading-relaxed mt-2">Pilih transfer bank, e-wallet, atau COD. Pesanan langsung diproses setelahnya.</p>
            </div>
        </div>
    </div>
</section>
@endsection
