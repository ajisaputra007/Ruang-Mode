<?php

namespace Tests\Feature;

use App\Models\User;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Tests\TestCase;

class RegistrationTest extends TestCase
{
    use RefreshDatabase;

    private function validData(array $overrides = []): array
    {
        return array_merge([
            'name' => 'Budi Santoso',
            'email' => 'budi@example.com',
            'phone' => '08123456789012',
            'address' => 'Jl. Merdeka No. 1',
            'password' => 'rahasia123',
            'password_confirmation' => 'rahasia123',
        ], $overrides);
    }

    public function test_registration_accepts_valid_data(): void
    {
        $response = $this->post(route('register'), $this->validData());

        $response->assertRedirect(route('store.index'));

        $this->assertAuthenticated();
        $this->assertDatabaseHas('users', [
            'name' => 'Budi Santoso',
            'email' => 'budi@example.com',
            'phone' => '08123456789012',
        ]);
    }

    public function test_registration_requires_a_valid_email(): void
    {
        $this->post(route('register'), $this->validData(['email' => 'bukan-email']))
            ->assertSessionHasErrors('email');

        $this->assertGuest();
    }

    public function test_phone_must_only_contain_digits(): void
    {
        $this->post(route('register'), $this->validData(['phone' => '0812abc345']))
            ->assertSessionHasErrors('phone');

        $this->assertGuest();
    }

    public function test_phone_cannot_exceed_fourteen_digits(): void
    {
        $this->post(route('register'), $this->validData(['phone' => '081234567890123']))
            ->assertSessionHasErrors('phone');

        $this->assertGuest();
    }

    public function test_phone_is_optional(): void
    {
        $this->post(route('register'), $this->validData(['phone' => '']))
            ->assertRedirect(route('store.index'));

        $this->assertAuthenticated();
        $this->assertDatabaseHas('users', [
            'email' => 'budi@example.com',
            'phone' => null,
        ]);
    }

    public function test_password_must_have_at_least_six_characters(): void
    {
        $this->post(route('register'), $this->validData([
            'password' => 'Ab1',
            'password_confirmation' => 'Ab1',
        ]))->assertSessionHasErrors('password');

        $this->assertGuest();
    }

    public function test_password_must_contain_letters_and_numbers(): void
    {
        foreach (['abcdef', '123456'] as $password) {
            $this->post(route('register'), $this->validData([
                'password' => $password,
                'password_confirmation' => $password,
            ]))->assertSessionHasErrors('password');
        }

        $this->assertGuest();
        $this->assertDatabaseCount('users', 0);
    }

    public function test_password_confirmation_must_match(): void
    {
        $this->post(route('register'), $this->validData([
            'password_confirmation' => 'rahasia321',
        ]))->assertSessionHasErrors('password');

        $this->assertGuest();
        $this->assertDatabaseCount('users', 0);
    }

    public function test_registration_form_uses_expected_input_types_and_limits(): void
    {
        $this->get(route('register'))
            ->assertOk()
            ->assertSee('type="email"', false)
            ->assertSee('type="tel"', false)
            ->assertSee('inputmode="numeric"', false)
            ->assertSee('maxlength="14"', false)
            ->assertSee('minlength="6"', false)
            ->assertSee('Minimal 6 karakter, kombinasi huruf dan angka.');
    }
}
