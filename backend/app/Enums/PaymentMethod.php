<?php

namespace App\Enums;

enum PaymentMethod: string
{
    case Transfer = 'transfer';
    case EWallet = 'e-wallet';
    case Cod = 'cod';

    public function label(): string
    {
        return match ($this) {
            self::Transfer => 'Transfer Bank',
            self::EWallet => 'E-Wallet',
            self::Cod => 'COD (Bayar di Tempat)',
        };
    }

    /** Pembayaran online disimulasikan langsung terkonfirmasi saat checkout. */
    public function isOnline(): bool
    {
        return $this !== self::Cod;
    }

    /** Prefix nomor referensi: Virtual Account untuk transfer, Transaction ID untuk e-wallet. */
    public function referencePrefix(): ?string
    {
        return match ($this) {
            self::Transfer => 'VA',
            self::EWallet => 'TRX',
            self::Cod => null,
        };
    }
}
