<?php

namespace App\Exceptions;

use RuntimeException;

/** Kegagalan layanan RajaOngkir (jaringan, kredensial, atau respons tidak valid). */
class RajaOngkirException extends RuntimeException
{
    public function __construct(string $message, public readonly int $status = 502)
    {
        parent::__construct($message);
    }
}
