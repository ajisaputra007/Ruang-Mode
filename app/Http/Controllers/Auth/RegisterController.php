<?php

namespace App\Http\Controllers\Auth;

use App\Http\Controllers\Controller;
use App\Models\User;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\Auth;
use Illuminate\Support\Facades\Hash;
use Illuminate\Validation\Rules\Password;

class RegisterController extends Controller
{
    public function showRegistrationForm()
    {
        return view('auth.register');
    }

    public function register(Request $request)
    {
        $validated = $request->validate([
            'name' => 'required|string|max:255',
            'email' => 'required|string|email|max:255|unique:users',
            'phone' => 'nullable|string|digits_between:1,14',
            'address' => 'nullable|string|max:500',
            'password' => [
                'required',
                'string',
                'confirmed',
                Password::min(6)->letters()->numbers(),
            ],
        ], [
            'phone.digits_between' => 'No. telepon harus berupa angka dan tidak boleh lebih dari 14 digit.',
            'password.min' => 'Password minimal 6 karakter.',
            'password.letters' => 'Password harus merupakan kombinasi huruf dan angka.',
            'password.numbers' => 'Password harus merupakan kombinasi huruf dan angka.',
            'password.confirmed' => 'Konfirmasi password tidak sama dengan password.',
        ]);

        $user = User::create([
            'name' => $validated['name'],
            'email' => $validated['email'],
            'password' => Hash::make($validated['password']),
            'role' => 'customer',
            'phone' => $validated['phone'] ?? null,
            'address' => $validated['address'] ?? null,
        ]);

        Auth::login($user);

        return redirect()->route('store.index');
    }
}
