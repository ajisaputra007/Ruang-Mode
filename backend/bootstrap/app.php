<?php

use App\Exceptions\BusinessRuleViolation;
use App\Exceptions\MidtransException;
use App\Exceptions\RajaOngkirException;
use App\Http\Middleware\EnsureUserHasRole;
use Illuminate\Auth\AuthenticationException;
use Illuminate\Foundation\Application;
use Illuminate\Foundation\Configuration\Exceptions;
use Illuminate\Foundation\Configuration\Middleware;
use Illuminate\Http\Request;
use Symfony\Component\HttpKernel\Exception\NotFoundHttpException;

return Application::configure(basePath: dirname(__DIR__))
    ->withRouting(
        web: __DIR__.'/../routes/web.php',
        api: __DIR__.'/../routes/api.php',
        commands: __DIR__.'/../routes/console.php',
        health: '/up',
    )
    ->withMiddleware(function (Middleware $middleware): void {
        $middleware->alias(['role' => EnsureUserHasRole::class]);
        $middleware->throttleApi();
        // API tidak punya halaman login: tamu cukup menerima 401 JSON.
        $middleware->redirectGuestsTo(fn () => null);
    })
    ->withExceptions(function (Exceptions $exceptions): void {
        $isApi = fn (Request $request) => $request->is('api/*');

        $exceptions->shouldRenderJsonWhen($isApi);

        $exceptions->render(fn (AuthenticationException $e, Request $request) => $isApi($request)
            ? response()->json(['message' => 'Sesi tidak valid atau telah berakhir. Silakan login kembali.'], 401)
            : null);

        // Termasuk ModelNotFoundException; jangan bocorkan nama class model ke klien.
        $exceptions->render(fn (NotFoundHttpException $e, Request $request) => $isApi($request)
            ? response()->json(['message' => 'Data atau endpoint tidak ditemukan.'], 404)
            : null);

        $exceptions->render(fn (BusinessRuleViolation $e) => response()->json(['message' => $e->getMessage()], 409));

        // Kegagalan layanan eksternal (RajaOngkir / Midtrans): 502, atau 503 bila belum dikonfigurasi.
        $exceptions->render(fn (RajaOngkirException $e, Request $request) => $isApi($request)
            ? response()->json(['message' => $e->getMessage()], $e->status)
            : null);

        $exceptions->render(fn (MidtransException $e, Request $request) => $isApi($request)
            ? response()->json(['message' => $e->getMessage()], $e->status)
            : null);
    })->create();
