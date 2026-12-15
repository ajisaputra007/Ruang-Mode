<?php

namespace Tests\Feature;

use App\Enums\UserRole;
use App\Models\User;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Tests\TestCase;

class AuthTest extends TestCase
{
    use RefreshDatabase;

    private function registration(array $overrides = []): array
    {
        return [
            'name' => 'Budi Santoso',
            'email' => 'budi@example.com',
            'phone' => '08123456789',
            'password' => 'rahasia123',
            'password_confirmation' => 'rahasia123',
            ...$overrides,
        ];
    }

    public function test_register_creates_customer_and_returns_token(): void
    {
        $this->postJson('/api/v1/auth/register', $this->registration(['role' => 'admin']))
            ->assertCreated()
            ->assertJsonPath('data.role', 'customer')
            ->assertJsonStructure(['data' => ['id', 'email'], 'token']);

        $this->assertSame(UserRole::Customer, User::firstWhere('email', 'budi@example.com')->role);
    }

    public function test_register_validates_password_and_phone(): void
    {
        $this->postJson('/api/v1/auth/register', $this->registration([
            'password' => 'abcdef', 'password_confirmation' => 'abcdef', 'phone' => '08ab',
        ]))->assertUnprocessable()->assertJsonValidationErrors(['password', 'phone']);
    }

    public function test_login_with_wrong_password_is_rejected(): void
    {
        User::factory()->create(['email' => 'rina@example.com']);

        $this->postJson('/api/v1/auth/login', ['email' => 'rina@example.com', 'password' => 'salah'])
            ->assertUnprocessable()
            ->assertJsonValidationErrors('email');
    }

    public function test_token_grants_access_until_logout(): void
    {
        User::factory()->create(['email' => 'rina@example.com']);
        $token = $this->postJson('/api/v1/auth/login', ['email' => 'rina@example.com', 'password' => 'password'])
            ->assertOk()->json('token');

        $this->withToken($token)->getJson('/api/v1/auth/me')->assertOk()->assertJsonPath('data.email', 'rina@example.com');
        $this->withToken($token)->postJson('/api/v1/auth/logout')->assertNoContent();

        $this->app['auth']->forgetGuards();
        $this->withToken($token)->getJson('/api/v1/auth/me')->assertUnauthorized();
    }

    public function test_guest_receives_json_401(): void
    {
        $this->getJson('/api/v1/auth/me')->assertUnauthorized()->assertJsonStructure(['message']);
    }
}
