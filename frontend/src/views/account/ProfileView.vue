<script setup>
import { accountApi } from '@/api'
import { useForm } from '@/composables/useForm'
import { auth } from '@/stores/auth'
import AlertMessage from '@/components/AlertMessage.vue'
import FormField from '@/components/FormField.vue'

const user = auth.state.user
const profile = useForm({ name: user.name, phone: user.phone ?? '', address: user.address ?? '' })
const password = useForm({ current_password: '', password: '', password_confirmation: '' })

function saveProfile() {
  profile.submit((fields) => accountApi.updateProfile(fields), {
    successMessage: 'Profil diperbarui.',
    onSuccess: ({ data }) => auth.setUser(data),
  })
}

function savePassword() {
  password.submit((fields) => accountApi.updatePassword(fields), {
    successMessage: 'Password diperbarui. Sesi di perangkat lain telah dikeluarkan.',
    onSuccess: () => Object.assign(password.fields, { current_password: '', password: '', password_confirmation: '' }),
  })
}
</script>

<template>
  <div class="mx-auto max-w-3xl space-y-8 px-4 py-10 sm:px-6">
    <h1 class="page-title">Profil</h1>

    <form class="card space-y-5 p-6" novalidate @submit.prevent="saveProfile">
      <h2 class="font-semibold">Data diri</h2>
      <AlertMessage v-if="profile.message.value && !Object.keys(profile.errors.value).length">{{ profile.message.value }}</AlertMessage>
      <FormField id="email" label="Email" hint="Email tidak dapat diubah.">
        <input id="email" :value="user.email" class="input bg-stone-50" disabled />
      </FormField>
      <FormField id="name" label="Nama lengkap" required :error="profile.errors.value.name">
        <input id="name" :aria-describedby="profile.errors.value.name ? 'name-error' : undefined" v-model="profile.fields.name" class="input" :aria-invalid="!!profile.errors.value.name" />
      </FormField>
      <FormField id="phone" label="No. HP" :error="profile.errors.value.phone">
        <input id="phone" :aria-describedby="profile.errors.value.phone ? 'phone-error' : undefined" v-model="profile.fields.phone" type="tel" inputmode="numeric" maxlength="14" class="input" :aria-invalid="!!profile.errors.value.phone" />
      </FormField>
      <FormField id="address" label="Alamat" :error="profile.errors.value.address">
        <textarea id="address" :aria-describedby="profile.errors.value.address ? 'address-error' : undefined" :aria-invalid="!!profile.errors.value.address" v-model="profile.fields.address" rows="3" maxlength="500" class="input" />
      </FormField>
      <button type="submit" class="btn-primary" :disabled="profile.submitting.value">Simpan profil</button>
    </form>

    <form class="card space-y-5 p-6" novalidate @submit.prevent="savePassword">
      <h2 class="font-semibold">Ganti password</h2>
      <FormField id="current_password" label="Password saat ini" required :error="password.errors.value.current_password">
        <input id="current_password" :aria-describedby="password.errors.value.current_password ? 'current_password-error' : undefined" v-model="password.fields.current_password" type="password" autocomplete="current-password" class="input" :aria-invalid="!!password.errors.value.current_password" />
      </FormField>
      <div class="grid gap-5 sm:grid-cols-2">
        <FormField id="new_password" label="Password baru" required :error="password.errors.value.password" hint="Min. 6 karakter, huruf & angka.">
          <input id="new_password" :aria-describedby="password.errors.value.password ? 'new_password-error' : 'new_password-hint'" v-model="password.fields.password" type="password" autocomplete="new-password" class="input" :aria-invalid="!!password.errors.value.password" />
        </FormField>
        <FormField id="password_confirmation" label="Ulangi password baru" required>
          <input id="password_confirmation" v-model="password.fields.password_confirmation" type="password" autocomplete="new-password" class="input" />
        </FormField>
      </div>
      <button type="submit" class="btn-primary" :disabled="password.submitting.value">Ganti password</button>
    </form>
  </div>
</template>
