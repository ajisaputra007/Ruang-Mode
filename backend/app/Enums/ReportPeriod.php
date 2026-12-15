<?php

namespace App\Enums;

use Carbon\CarbonImmutable;

enum ReportPeriod: string
{
    case Today = 'today';
    case Monthly = 'monthly';
    case Yearly = 'yearly';

    public function label(): string
    {
        $now = CarbonImmutable::now();

        return match ($this) {
            self::Today => 'Hari Ini ('.$now->translatedFormat('d F Y').')',
            self::Monthly => 'Bulan Ini ('.$now->translatedFormat('F Y').')',
            self::Yearly => 'Tahun Ini ('.$now->year.')',
        };
    }

    /** @return array{0: CarbonImmutable, 1: CarbonImmutable} */
    public function range(): array
    {
        $now = CarbonImmutable::now();

        return match ($this) {
            self::Today => [$now->startOfDay(), $now->endOfDay()],
            self::Monthly => [$now->startOfMonth(), $now->endOfMonth()],
            self::Yearly => [$now->startOfYear(), $now->endOfYear()],
        };
    }
}
