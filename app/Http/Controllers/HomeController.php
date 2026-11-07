<?php

namespace App\Http\Controllers;

use App\Models\Category;
use App\Models\Product;
use Illuminate\Support\Facades\Auth;

class HomeController extends Controller
{
    /**
     * MENAMPILKAN BERANDA PUBLIK
     * Pengunjung baru bisa melihat katalog, kategori, dan produk unggulan
     * tanpa harus membuat akun terlebih dahulu.
     * User yang sudah login tetap diarahkan ke halaman sesuai perannya.
     */
    public function index()
    {
        // User yang sudah login tidak perlu melihat landing page lagi
        if (Auth::check()) {
            return Auth::user()->isAdmin()
                ? redirect()->route('dashboard')
                : redirect()->route('store.index');
        }

        // Produk unggulan untuk showcase di beranda
        $featured = Product::with('category')
            ->where('is_active', true)
            ->where('is_featured', true)
            ->latest()
            ->take(4)
            ->get();

        // Produk terbaru agar pengunjung langsung melihat isi toko
        $latest = Product::with('category')
            ->where('is_active', true)
            ->latest()
            ->take(8)
            ->get();

        // Kategori aktif beserta jumlah produknya
        $categories = Category::where('is_active', true)
            ->withCount(['products' => fn ($query) => $query->where('is_active', true)])
            ->get();

        $productCount = Product::where('is_active', true)->count();

        return view('home', compact('featured', 'latest', 'categories', 'productCount'));
    }
}
