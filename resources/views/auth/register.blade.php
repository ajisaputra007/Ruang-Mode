@extends('auth.layout')
@section('title', 'Daftar')

@section('content')
<div class="bg-white rounded-2xl shadow-xl p-8">
    <div class="text-center mb-8">
        <h1 class="text-3xl font-bold text-gray-800">
            <span class="text-pink-500">&#9827;</span> FashionStore
        </h1>
        <p class="text-gray-500 mt-2">Buat akun baru</p>
    </div>

    @if($errors->any())
        <div class="bg-red-50 text-red-600 text-sm p-4 rounded-lg mb-4">
            <ul class="list-disc list-inside">
                @foreach($errors->all() as $error)
                    <li>{{ $error }}</li>
                @endforeach
            </ul>
        </div>
    @endif

    <form method="POST" action="{{ route('register') }}" class="space-y-4">
        @csrf
        <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Nama Lengkap</label>
            <input type="text" name="name" value="{{ old('name') }}" required autocomplete="username"
                class="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-pink-500 focus:border-transparent">
        </div>
        <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Email</label>
            <input type="email" name="email" value="{{ old('email') }}" required autocomplete="email"
                class="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-pink-500 focus:border-transparent">
        </div>
        <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">No. Telepon</label>
            <input id="phone" type="tel" name="phone" value="{{ old('phone') }}" inputmode="numeric"
                pattern="[0-9]{1,14}" maxlength="14" autocomplete="tel"
                title="No. telepon hanya boleh berisi angka, maksimal 14 digit"
                class="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-pink-500 focus:border-transparent">
            <p class="mt-1 text-xs text-gray-500">Hanya angka, maksimal 14 digit.</p>
        </div>
        <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Alamat</label>
            <textarea name="address" rows="2"
                class="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-pink-500 focus:border-transparent">{{ old('address') }}</textarea>
        </div>
        <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Password</label>
            <input type="password" name="password" required minlength="6" autocomplete="new-password"
                class="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-pink-500 focus:border-transparent">
            <p class="mt-1 text-xs text-gray-500">Minimal 6 karakter, kombinasi huruf dan angka.</p>
        </div>
        <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Konfirmasi Password</label>
            <input type="password" name="password_confirmation" required minlength="6" autocomplete="new-password"
                class="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-pink-500 focus:border-transparent">
        </div>
        <button type="submit" class="w-full bg-pink-500 text-white py-3 rounded-lg font-semibold hover:bg-pink-600 transition">
            Daftar
        </button>
    </form>

    <div class="mt-6 text-center">
        <p class="text-gray-600 text-sm">
            Sudah punya akun? <a href="{{ route('login') }}" class="text-pink-500 font-semibold hover:underline">Masuk di sini</a>
        </p>
    </div>
</div>

<script>
    // Pastikan input no. telepon hanya berisi angka dan maksimal 14 digit
    document.getElementById('phone')?.addEventListener('input', function () {
        this.value = this.value.replace(/\D/g, '').slice(0, 14);
    });
</script>
@endsection
