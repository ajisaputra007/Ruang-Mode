<?php

namespace App\Models\Concerns;

use Illuminate\Http\UploadedFile;
use Illuminate\Support\Facades\Storage;

/**
 * Kolom `image` dapat berisi:
 * - URL eksternal (http...)
 * - aset bawaan di public/ (images/...)
 * - file upload di disk "public" (categories/xxx.jpg)
 */
trait HasImage
{
    public function imageUrl(): ?string
    {
        $path = $this->image;

        return match (true) {
            ! $path => null,
            str_starts_with($path, 'http') => $path,
            str_starts_with($path, 'images/') => asset($path),
            default => Storage::disk('public')->url($path),
        };
    }

    public function replaceImage(UploadedFile $file): void
    {
        $this->deleteUploadedImage();
        $this->image = $file->store($this->getTable(), 'public');
    }

    public function deleteUploadedImage(): void
    {
        if ($this->image && ! str_starts_with($this->image, 'http') && ! str_starts_with($this->image, 'images/')) {
            Storage::disk('public')->delete($this->image);
        }
    }
}
