<?php

namespace Tests\Feature;

use App\Models\User;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Tests\TestCase;

class LogoutTest extends TestCase
{
    use RefreshDatabase;

    public function test_user_is_redirected_to_public_homepage_after_logout(): void
    {
        $user = User::create([
            'name' => 'Rina Wijaya',
            'email' => 'rina@example.com',
            'password' => 'password',
            'role' => 'customer',
        ]);

        $response = $this->actingAs($user)->post(route('logout'));

        $response->assertRedirect(route('home'));
        $this->assertGuest();
    }
}
