<script setup>
import { useRouter } from 'vue-router'
import { adminApi } from '@/api'
import { useAsync } from '@/composables/useAsync'
import { useForm } from '@/composables/useForm'
import AlertMessage from '@/components/AlertMessage.vue'
import FormField from '@/components/FormField.vue'
import LoadingState from '@/components/LoadingState.vue'

const props = defineProps({ id: { type: Number, default: null } })
const router = useRouter()
const form = useForm({ name: '', email: '', phone: '', address: '', password: '' })

const record = useAsync(async () => {
  if (!props.id) return null
  const { data } = await adminApi.customers.get(props.id)
  Object.assign(form.fields, { name: data.name, email: data.email, phone: data.phone ?? '', address: data.address ?? '' })
  return data
})

function save() {
  form.submit((fields) => (props.id ? adminApi.customers.update(props.id, fields) : adminApi.customers.create(fields)), {
    successMessage: props.id ? 'Data pelanggan diperbarui.' : 'Pelanggan ditambahkan.',
    onSuccess: () => router.push({ name: 'admin.customers' }),
  })
}
</script>

<template>
  <LoadingState :loading="record.loading.value" :error="record.error.value" @retry="record.run()">
    <form class="card max-w-2xl space-y-5 p-6" novalidate @submit.prevent="save">
      <AlertMessage v-if="form.message.value && !Object.keys(form.errors.value).length">{{ form.message.value }}</AlertMessage>
      <FormField id="name" label="Nama" required :error="form.errors.value.name">
        <input id="name" :aria-describedby="form.errors.value.name ? 'name-error' : undefined" v-model="form.fields.name" class="input" :aria-invalid="!!form.errors.value.name" />
      </FormField>
      <FormField id="email" label="Email" required :error="form.errors.value.email">
        <input id="email" :aria-describedby="form.errors.value.email ? 'email-error' : undefined" v-model="form.fields.email" type="email" class="input" :aria-invalid="!!form.errors.value.email" />
      </FormField>
      <FormField id="phone" label="No. HP" :error="form.errors.value.phone">
        <input id="phone" :aria-describedby="form.errors.value.phone ? 'phone-error' : undefined" v-model="form.fields.phone" type="tel" inputmode="numeric" maxlength="14" class="input" :aria-invalid="!!form.errors.value.phone" />
      </FormField>
      <FormField id="address" label="Alamat" :error="form.errors.value.address">
        <textarea id="address" :aria-describedby="form.errors.value.address ? 'address-error' : undefined" :aria-invalid="!!form.errors.value.address" v-model="form.fields.address" rows="3" class="input" />
      </FormField>
      <FormField id="password" :label="id ? 'Password baru' : 'Password'" :required="!id" :error="form.errors.value.password" :hint="id ? 'Kosongkan bila tidak diubah.' : 'Min. 6 karakter, huruf & angka.'">
        <input id="password" :aria-describedby="form.errors.value.password ? 'password-error' : undefined" v-model="form.fields.password" type="password" autocomplete="new-password" class="input" :aria-invalid="!!form.errors.value.password" />
      </FormField>
      <div class="flex gap-3 pt-2">
        <button type="submit" class="btn-primary" :disabled="form.submitting.value">Simpan</button>
        <RouterLink :to="{ name: 'admin.customers' }" class="btn-secondary">Batal</RouterLink>
      </div>
    </form>
  </LoadingState>
</template>
