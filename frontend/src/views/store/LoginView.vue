<script setup>
import { useRoute, useRouter } from 'vue-router'
import { useForm } from '@/composables/useForm'
import { auth } from '@/stores/auth'
import AlertMessage from '@/components/AlertMessage.vue'
import FormField from '@/components/FormField.vue'

const route = useRoute()
const router = useRouter()
const form = useForm({ email: '', password: '' })

/** Hanya terima redirect internal agar tidak bisa dipakai untuk open redirect. */
function redirectTarget() {
  const target = String(route.query.redirect ?? '')
  if (target.startsWith('/') && !target.startsWith('//')) return target
  return auth.isAdmin.value ? { name: 'admin.dashboard' } : { name: 'home' }
}

function login() {
  form.submit((fields) => auth.login(fields), {
    onSuccess: () => router.replace(redirectTarget()),
  })
}
</script>

<template>
  <div class="mx-auto max-w-md px-4 py-14">
    <h1 class="page-title text-center">Masuk</h1>
    <p class="mt-2 text-center text-sm text-stone-500">
      Belum punya akun?
      <RouterLink :to="{ name: 'register', query: route.query }" class="font-semibold text-brand-600 hover:underline">Daftar</RouterLink>
    </p>

    <form class="card mt-8 space-y-5 p-6" novalidate @submit.prevent="login">
      <AlertMessage v-if="form.message.value && !form.errors.value.email">{{ form.message.value }}</AlertMessage>
      <FormField id="email" label="Email" :error="form.errors.value.email">
        <input id="email" :aria-describedby="form.errors.value.email ? 'email-error' : undefined" v-model="form.fields.email" type="email" autocomplete="email" class="input" :aria-invalid="!!form.errors.value.email" required />
      </FormField>
      <FormField id="password" label="Password" :error="form.errors.value.password">
        <input id="password" :aria-describedby="form.errors.value.password ? 'password-error' : undefined" :aria-invalid="!!form.errors.value.password" v-model="form.fields.password" type="password" autocomplete="current-password" class="input" required />
      </FormField>
      <button type="submit" class="btn-primary w-full py-3" :disabled="form.submitting.value">{{ form.submitting.value ? 'Memproses…' : 'Masuk' }}</button>
    </form>
  </div>
</template>
