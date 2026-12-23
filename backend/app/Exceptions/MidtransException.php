<?php

namespace App\Exceptions;

use RuntimeException;

/** Kegagalan layanan Midtrans (jaringan, kredensial, notifikasi tidak valid, atau respons gagal). */
class MidtransException extends RuntimeException
{
    public function __construct(string $message, public readonly int $status = 502)
    {
        parent::__construct($message);
    }
}
