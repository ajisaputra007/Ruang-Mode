<?php

namespace App\Http\Requests\Admin;

use Illuminate\Foundation\Http\FormRequest;
use Illuminate\Validation\Rule;

class ProductRequest extends FormRequest
{
    public function rules(): array
    {
        return [
            'name' => ['required', 'string', 'max:255'],
            'category_id' => ['required', 'integer', 'exists:categories,id'],
            'description' => ['nullable', 'string', 'max:5000'],
            'sku' => ['required', 'string', 'max:50', Rule::unique('products', 'sku')->ignore($this->route('product'))],
            'price' => ['required', 'integer', 'min:0', 'max:1000000000'],
            'sale_price' => ['nullable', 'integer', 'min:0', 'lt:price'],
            'stock' => ['required', 'integer', 'min:0', 'max:1000000'],
            'weight' => ['sometimes', 'required', 'integer', 'min:1', 'max:100000'],
            'sizes' => ['nullable', 'array', 'max:10'],
            'sizes.*' => ['required', 'string', 'max:30', 'distinct:ignore_case'],
            'colors' => ['nullable', 'array', 'max:10'],
            'colors.*' => ['required', 'string', 'max:30', 'distinct:ignore_case'],
            'material' => ['nullable', 'string', 'max:100'],
            'image' => ['nullable', 'image', 'mimes:jpeg,png,jpg,webp', 'max:2048'],
            'is_active' => ['required', 'boolean'],
            'is_featured' => ['required', 'boolean'],
        ];
    }

    public function messages(): array
    {
        return [
            'sale_price.lt' => 'Harga diskon harus lebih kecil dari harga normal.',
            'sizes.*.distinct' => 'Ukuran tidak boleh duplikat.',
            'colors.*.distinct' => 'Warna tidak boleh duplikat.',
        ];
    }

    /** Rapikan pilihan varian: spasi dibuang, daftar kosong disimpan sebagai NULL. */
    protected function prepareForValidation(): void
    {
        foreach (['sizes', 'colors'] as $key) {
            $value = $this->input($key);
            if (is_array($value)) {
                $this->merge([$key => array_map(fn ($v) => is_string($v) ? trim($v) : $v, $value) ?: null]);
            }
        }
    }
}
