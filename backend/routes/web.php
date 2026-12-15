<?php

use Illuminate\Support\Facades\Route;

// Backend murni REST API; antarmuka pengguna ada di aplikasi frontend terpisah.
Route::get('/', fn () => response()->json([
    'name' => config('app.name').' API',
    'version' => 'v1',
    'base_url' => url('/api/v1'),
]));
