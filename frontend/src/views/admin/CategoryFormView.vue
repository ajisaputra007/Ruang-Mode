<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { adminApi } from '@/api'
import { useAsync } from '@/composables/useAsync'
import { useForm } from '@/composables/useForm'
import AlertMessage from '@/components/AlertMessage.vue'
import FormField from '@/components/FormField.vue'
import ImageInput from '@/components/ImageInput.vue'
import LoadingState from '@/components/LoadingState.vue'

const props = defineProps({ id: { type: Number, default: null } })
const router = useRouter()

const form = useForm({ name: '', description: '', is_active: true, image: null })
const imageUrl = ref(null)

const record = useAsync(async () => {
  if (!props.id) return null
  const { data } = await adminApi.categories.get(props.id)
  Object.assign(form.fields, { name: data.name, description: data.description ?? '', is_active: data.is_active })
  imageUrl.value = data.image_url
  return data
})

function save() {
  form.submit((fields) => (props.id ? adminApi.categories.update(props.id, fields) : adminApi.categories.create(fields)), {
    successMessage: props.id ? 'Kategori diperbarui.' : 'Kategori ditambahkan.',
    onSuccess: () => router.push({ name: 'admin.categories' }),
  })
}
</script>

<template>
  <LoadingState :loading="record.loading.value" :error="record.error.value" @retry="record.run()">
    <form class="card max-w-2xl space-y-5 p-6" novalidate @submit.prevent="save">
      <AlertMessage v-if="form.message.value && !Object.keys(form.errors.value).length">{{ form.message.value }}</AlertMessage>
      <FormField id="name" label="Nama kategori" required :error="form.errors.value.name">
        <input id="name" :aria-describedby="form.errors.value.name ? 'name-error' : undefined" v-model="form.fields.name" class="input" maxlength="255" :aria-invalid="!!form.errors.value.name" />
      </FormField>
      <FormField id="description" label="Deskripsi" :error="form.errors.value.description">
        <textarea id="description" :aria-describedby="form.errors.value.description ? 'description-error' : undefined" :aria-invalid="!!form.errors.value.description" v-model="form.fields.description" rows="3" class="input" />
      </FormField>
      <FormField id="image" label="Gambar" :error="form.errors.value.image" hint="JPG/PNG/WEBP, maks. 2 MB.">
        <ImageInput id="image" v-model="form.fields.image" :current-url="imageUrl" />
      </FormField>
      <label class="flex items-center gap-2 text-sm"><input v-model="form.fields.is_active" type="checkbox" class="size-4 accent-brand-600" /> Aktif (tampil di toko)</label>
      <div class="flex gap-3 pt-2">
        <button type="submit" class="btn-primary" :disabled="form.submitting.value">Simpan</button>
        <RouterLink :to="{ name: 'admin.categories' }" class="btn-secondary">Batal</RouterLink>
      </div>
    </form>
  </LoadingState>
</template>
