<?php

namespace App\Enums;

enum PaymentMethod: string
{
    case Midtrans = 'midtrans';
    case Transfer = 'transfer';
    case EWallet = 'e-wallet';
    case Cod = 'cod';

    public function label(): string
    {
        return match ($this) {
            self::Midtrans => 'Midtrans',
            self::Transfer => 'Transfer Bank',
            self::EWallet => 'E-Wallet',
            self::Cod => 'COD (Bayar di Tempat)',
        };
    }

    /** Pembayaran online yang diproses melalui Midtrans Snap. */
    public function isOnline(): bool
    {
        return $this === self::Midtrans;
    }

    /** Prefix nomor referensi untuk pesanan lama/manual (Midtrans memakai nomor order sendiri). */
    public function referencePrefix(): ?string
    {
        return match ($this) {
            self::Transfer => 'VA',
            self::EWallet => 'TRX',
            self::Midtrans, self::Cod => null,
        };
    }
}
