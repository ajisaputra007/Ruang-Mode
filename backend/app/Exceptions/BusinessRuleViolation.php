<?php

namespace App\Exceptions;

use RuntimeException;

/**
 * Permintaan valid secara format, tetapi bertentangan dengan aturan bisnis
 * atau kondisi data saat ini (dirender sebagai HTTP 409 Conflict).
 */
class BusinessRuleViolation extends RuntimeException {}
