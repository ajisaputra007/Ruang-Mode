<?php

namespace App\Http\Requests\Admin;

use Illuminate\Foundation\Http\FormRequest;
use Illuminate\Validation\Rule;
use Illuminate\Validation\Rules\Password;

class CustomerRequest extends FormRequest
{
    public function rules(): array
    {
        $isCreate = $this->route('customer') === null;

        return [
            'name' => ['required', 'string', 'max:255'],
            'email' => ['required', 'string', 'lowercase', 'email', 'max:255', Rule::unique('users', 'email')->ignore($this->route('customer'))],
            'phone' => ['nullable', 'digits_between:8,14'],
            'address' => ['nullable', 'string', 'max:500'],
            // Saat edit, password boleh dikosongkan (tidak diubah).
            'password' => [$isCreate ? 'required' : 'nullable', Password::defaults()],
        ];
    }
}
