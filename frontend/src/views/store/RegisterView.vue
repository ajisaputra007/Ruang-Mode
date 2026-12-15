<script setup>
import { useRoute, useRouter } from 'vue-router'
import { useForm } from '@/composables/useForm'
import { auth } from '@/stores/auth'
import AlertMessage from '@/components/AlertMessage.vue'
import FormField from '@/components/FormField.vue'

const route = useRoute()
const router = useRouter()
const form = useForm({ name: '', email: '', phone: '', address: '', password: '', password_confirmation: '' })

function register() {
  form.submit((fields) => auth.register(fields), {
    successMessage: 'Akun berhasil dibuat. Selamat berbelanja!',
    onSuccess: () => {
      const target = String(route.query.redirect ?? '')
      router.replace(target.startsWith('/') && !target.startsWith('//') ? target : { name: 'home' })
    },
  })
}
</script>

<template>
  <div class="mx-auto max-w-lg px-4 py-14">
    <h1 class="page-title text-center">Buat akun</h1>
    <p class="mt-2 text-center text-sm text-stone-500">
      Sudah punya akun?
      <RouterLink :to="{ name: 'login', query: route.query }" class="font-semibold text-brand-600 hover:underline">Masuk</RouterLink>
    </p>

    <form class="card mt-8 space-y-5 p-6" novalidate @submit.prevent="register">
      <AlertMessage v-if="form.message.value && !Object.keys(form.errors.value).length">{{ form.message.value }}</AlertMessage>
      <FormField id="name" label="Nama lengkap" required :error="form.errors.value.name">
        <input id="name" :aria-describedby="form.errors.value.name ? 'name-error' : undefined" v-model="form.fields.name" autocomplete="name" class="input" maxlength="255" :aria-invalid="!!form.errors.value.name" />
      </FormField>
      <FormField id="email" label="Email" required :error="form.errors.value.email">
        <input id="email" :aria-describedby="form.errors.value.email ? 'email-error' : undefined" v-model="form.fields.email" type="email" autocomplete="email" class="input" :aria-invalid="!!form.errors.value.email" />
      </FormField>
      <FormField id="phone" label="No. HP" :error="form.errors.value.phone" hint="Angka saja, 8–14 digit.">
        <input id="phone" :aria-describedby="form.errors.value.phone ? 'phone-error' : 'phone-hint'" v-model="form.fields.phone" type="tel" inputmode="numeric" maxlength="14" autocomplete="tel" class="input" :aria-invalid="!!form.errors.value.phone" />
      </FormField>
      <FormField id="address" label="Alamat" :error="form.errors.value.address" hint="Akan diisikan otomatis saat checkout.">
        <textarea id="address" :aria-describedby="form.errors.value.address ? 'address-error' : 'address-hint'" :aria-invalid="!!form.errors.value.address" v-model="form.fields.address" rows="2" maxlength="500" autocomplete="street-address" class="input" />
      </FormField>
      <div class="grid gap-5 sm:grid-cols-2">
        <FormField id="password" label="Password" required :error="form.errors.value.password" hint="Min. 6 karakter, huruf & angka.">
          <input id="password" :aria-describedby="form.errors.value.password ? 'password-error' : 'password-hint'" v-model="form.fields.password" type="password" autocomplete="new-password" class="input" :aria-invalid="!!form.errors.value.password" />
        </FormField>
        <FormField id="password_confirmation" label="Ulangi password" required>
          <input id="password_confirmation" v-model="form.fields.password_confirmation" type="password" autocomplete="new-password" class="input" />
        </FormField>
      </div>
      <button type="submit" class="btn-primary w-full py-3" :disabled="form.submitting.value">{{ form.submitting.value ? 'Memproses…' : 'Daftar' }}</button>
    </form>
  </div>
</template>
