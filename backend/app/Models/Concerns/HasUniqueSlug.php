<?php

namespace App\Models\Concerns;

use Illuminate\Support\Str;

/**
 * Membuat slug unik dari kolom `name` setiap kali nama berubah,
 * mis. "Kaos Polos" -> "kaos-polos", lalu "kaos-polos-2" bila sudah dipakai.
 */
trait HasUniqueSlug
{
    protected static function bootHasUniqueSlug(): void
    {
        static::saving(function (self $model) {
            if ($model->slug && ! $model->isDirty('name')) {
                return;
            }

            $base = Str::slug($model->name) ?: 'item';
            $slug = $base;

            for ($i = 2; static::query()->where('slug', $slug)->whereKeyNot($model->getKey())->exists(); $i++) {
                $slug = "{$base}-{$i}";
            }

            $model->slug = $slug;
        });
    }
}
