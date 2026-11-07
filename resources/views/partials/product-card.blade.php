{{-- ============================================================ --}}
{{-- KARTU PRODUK (dipakai di beranda publik & katalog toko)     --}}
{{-- Parameter: $product (wajib), $showBuy (opsional)            --}}
{{-- $showBuy = true  -> tampilkan aksi beli / masuk              --}}
{{-- $showBuy = false -> tampilkan tombol lihat detail            --}}
{{-- ============================================================ --}}
@php($showBuy = $showBuy ?? false)

<div class="group flex h-full flex-col overflow-hidden rounded-2xl border border-gray-100 bg-white shadow-sm transition-all duration-300 hover:-translate-y-1 hover:border-pink-100 hover:shadow-xl">
    {{-- === GAMBAR PRODUK === --}}
    <div class="relative overflow-hidden">
        <a href="{{ route('store.show', $product) }}">
            @if($product->image)
                <img src="{{ $product->image }}" alt="{{ $product->name }}"
                    class="aspect-[4/5] w-full object-cover transition-transform duration-500 group-hover:scale-105">
            @else
                <div class="flex aspect-[4/5] w-full items-center justify-center bg-gradient-to-br from-pink-50 to-purple-100">
                    <svg class="h-14 w-14 text-pink-200" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z"/>
                    </svg>
                </div>
            @endif
        </a>

        {{-- Badge SALE --}}
        @if($product->is_on_sale)
            <span class="absolute left-3 top-3 rounded-full bg-gradient-to-r from-red-500 to-pink-500 px-3 py-1 text-xs font-bold text-white shadow-lg">SALE</span>
        @endif

        {{-- Badge Unggulan --}}
        @if($product->is_featured)
            <span class="absolute right-3 top-3 rounded-full bg-yellow-400 px-3 py-1 text-xs font-bold text-yellow-900 shadow-lg">Unggulan</span>
        @endif

        {{-- Badge Stok Habis --}}
        @if($product->stock <= 0)
            <span class="absolute bottom-3 left-3 rounded-full bg-gray-900/80 px-3 py-1 text-xs font-semibold text-white backdrop-blur-sm">Stok habis</span>
        @endif

        {{-- Overlay + tombol lihat detail saat hover --}}
        <div class="pointer-events-none absolute inset-0 bg-black/0 transition-colors duration-300 group-hover:bg-black/10"></div>
        <a href="{{ route('store.show', $product) }}"
            class="absolute bottom-3 right-3 translate-y-2 rounded-full bg-white/90 p-2.5 text-pink-500 opacity-0 shadow-lg backdrop-blur-sm transition-all duration-300 hover:bg-pink-500 hover:text-white group-hover:translate-y-0 group-hover:opacity-100"
            aria-label="Lihat detail {{ $product->name }}">
            <svg class="h-5 w-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"/>
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z"/>
            </svg>
        </a>
    </div>

    {{-- === INFORMASI PRODUK === --}}
    <div class="flex flex-1 flex-col p-5">
        <p class="mb-1 text-xs font-semibold uppercase tracking-wider text-pink-500">{{ $product->category->name ?? 'General' }}</p>
        <a href="{{ route('store.show', $product) }}" class="line-clamp-1 font-semibold text-gray-800 transition hover:text-pink-500">{{ $product->name }}</a>

        {{-- Harga: tampilkan sale_price jika diskon --}}
        <div class="mt-3 flex flex-wrap items-baseline gap-2">
            @if($product->is_on_sale)
                <span class="text-lg font-bold text-pink-500">Rp {{ number_format($product->sale_price, 0, ',', '.') }}</span>
                <span class="text-sm text-gray-400 line-through">Rp {{ number_format($product->price, 0, ',', '.') }}</span>
            @else
                <span class="text-lg font-bold text-gray-800">Rp {{ number_format($product->price, 0, ',', '.') }}</span>
            @endif
        </div>

        <div class="mt-4 flex-1"></div>

        {{-- === AKSI === --}}
        @if($showBuy)
            @auth
                <form method="POST" action="{{ route('store.add-cart', $product) }}">
                    @csrf
                    <input type="hidden" name="quantity" value="1">
                    <button type="submit" class="w-full rounded-xl bg-gradient-to-r from-pink-500 to-pink-600 py-2.5 text-sm font-semibold text-white shadow-md transition-all duration-300 hover:from-pink-600 hover:to-pink-700 hover:shadow-pink-200">
                        + Tambah ke Keranjang
                    </button>
                </form>
            @else
                <a href="{{ route('login') }}" class="flex w-full items-center justify-center gap-2 rounded-xl bg-gradient-to-r from-pink-500 to-pink-600 py-2.5 text-sm font-semibold text-white shadow-md transition-all duration-300 hover:from-pink-600 hover:to-pink-700 hover:shadow-pink-200">
                    <svg class="h-4 w-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 16l-4-4m0 0l4-4m-4 4h14m-5 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h7a3 3 0 013 3v1"/>
                    </svg>
                    Masuk untuk Membeli
                </a>
            @endauth
        @else
            <a href="{{ route('store.show', $product) }}" class="flex w-full items-center justify-center gap-2 rounded-xl bg-gradient-to-r from-pink-500 to-pink-600 py-2.5 text-sm font-semibold text-white shadow-md transition-all duration-300 hover:from-pink-600 hover:to-pink-700 hover:shadow-pink-200">
                Lihat Detail Produk
                <svg class="h-4 w-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/>
                </svg>
            </a>
        @endif
    </div>
</div>
