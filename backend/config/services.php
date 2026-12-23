<?php

return [

    /*
    |--------------------------------------------------------------------------
    | Third Party Services
    |--------------------------------------------------------------------------
    |
    | This file is for storing the credentials for third party services such
    | as Mailgun, Postmark, AWS and more. This file provides the de facto
    | location for this type of information, allowing packages to have
    | a conventional file to locate the various service credentials.
    |
    */

    'postmark' => [
        'key' => env('POSTMARK_API_KEY'),
    ],

    'resend' => [
        'key' => env('RESEND_API_KEY'),
    ],

    'ses' => [
        'key' => env('AWS_ACCESS_KEY_ID'),
        'secret' => env('AWS_SECRET_ACCESS_KEY'),
        'region' => env('AWS_DEFAULT_REGION', 'us-east-1'),
    ],

    'slack' => [
        'notifications' => [
            'bot_user_oauth_token' => env('SLACK_BOT_USER_OAUTH_TOKEN'),
            'channel' => env('SLACK_BOT_USER_DEFAULT_CHANNEL'),
        ],
    ],

    /*
    |--------------------------------------------------------------------------
    | RajaOngkir API V2 (Komerce) — ongkos kirim
    |--------------------------------------------------------------------------
    |
    | key          : API key dari dashboard RajaOngkir/Komerce.
    | origin_id    : ID kecamatan (district) gudang dari endpoint /destination/district/{city_id}.
    | origin_label : Nama gudang yang ditampilkan di checkout.
    | couriers     : Kode ekspedisi dipisah titik dua (:).
    |
    */

    'rajaongkir' => [
        'key' => env('RAJAONGKIR_API_KEY'),
        'base_url' => env('RAJAONGKIR_BASE_URL', 'https://rajaongkir.komerce.id/api/v1'),
        'origin_id' => env('RAJAONGKIR_ORIGIN_ID'),
        'origin_label' => env('RAJAONGKIR_ORIGIN_LABEL', 'Gudang Ruang Mode'),
        'couriers' => env('RAJAONGKIR_COURIERS', 'jne:sicepat:jnt:tiki:pos:anteraja:ninja:lion'),
        'timeout' => (int) env('RAJAONGKIR_TIMEOUT', 15),
        'cache_ttl' => (int) env('RAJAONGKIR_CACHE_TTL', 600),
    ],

    /*
    |--------------------------------------------------------------------------
    | Midtrans Snap — Payment Gateway
    |--------------------------------------------------------------------------
    |
    | server_key           : Server Key dari Dashboard Midtrans (rahasia, hanya backend).
    | client_key           : Client Key untuk snap.js di frontend (boleh terekspos).
    | signature_secret_key : Signature Secret Key untuk verifikasi webhook. Bila kosong
    |                        memakai server_key (kompatibel dengan akun sebelum 28 Okt 2026).
    | is_production        : false = sandbox, true = production.
    |
    */

    'midtrans' => [
        'server_key' => env('MIDTRANS_SERVER_KEY'),
        'client_key' => env('MIDTRANS_CLIENT_KEY'),
        'signature_secret_key' => env('MIDTRANS_SIGNATURE_SECRET_KEY'),
        'is_production' => filter_var(env('MIDTRANS_IS_PRODUCTION', false), FILTER_VALIDATE_BOOLEAN),
        'timeout' => (int) env('MIDTRANS_TIMEOUT', 15),
    ],

];
