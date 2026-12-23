<?php

$allowedOrigins = array_values(array_filter(array_map(
    fn (string $origin) => trim($origin),
    explode(',', (string) env('FRONTEND_URL', 'http://localhost:5173')),
)));

// Vite dev server dapat dibuka lewat localhost maupun 127.0.0.1. Di luar production,
// izinkan keduanya agar CORS tidak memblokir request dari alamat dev yang berbeda.
if (env('APP_ENV', 'production') !== 'production') {
    $allowedOrigins = array_values(array_unique([
        ...$allowedOrigins,
        'http://localhost:5173',
        'http://127.0.0.1:5173',
    ]));
}

return [

    /*
    |--------------------------------------------------------------------------
    | Cross-Origin Resource Sharing (CORS) Configuration
    |--------------------------------------------------------------------------
    |
    | Here you may configure your settings for cross-origin resource sharing
    | or "CORS". This determines what cross-origin operations may execute
    | in web browsers. You are free to adjust these settings as needed.
    |
    | To learn more: https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS
    |
    */

    'paths' => ['api/*'],

    'allowed_methods' => ['*'],

    'allowed_origins' => $allowedOrigins,

    'allowed_origins_patterns' => [],

    'allowed_headers' => ['*'],

    'exposed_headers' => ['Content-Disposition'],

    'max_age' => 0,

    'supports_credentials' => false,

];
