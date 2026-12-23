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

const form = useForm({
  name: '', category_id: '', sku: '', description: '', price: '', sale_price: '', stock: 0, weight: 500,
  sizes: '', colors: '', material: '', is_active: true, is_featured: false, image: null,
})

// Varian diketik sebagai teks "S, M, L" tetapi dikirim ke API sebagai array ['S', 'M', 'L'].
const toList = (text) => text.split(/[,/]/).map((s) => s.trim()).filter(Boolean)
const imageUrl = ref(null)

// Semua kategori (termasuk nonaktif) agar produk lama tidak berpindah kategori diam-diam saat diedit.
const categories = useAsync(() => adminApi.categories.list({ per_page: 100 }).then((r) => r.data))

const record = useAsync(async () => {
  if (!props.id) return null
  const { data } = await adminApi.products.get(props.id)
  Object.keys(form.fields).forEach((key) => {
    if (key !== 'image' && key !== 'category_id') form.fields[key] = data[key] ?? ''
  })
  form.fields.sizes = data.sizes.join(', ')
  form.fields.colors = data.colors.join(', ')
  form.fields.category_id = data.category?.id ?? ''
  imageUrl.value = data.image_url
  return data
})

function save() {
  const payload = (fields) => ({ ...fields, sizes: toList(fields.sizes), colors: toList(fields.colors) })
  form.submit((fields) => (props.id ? adminApi.products.update(props.id, payload(fields)) : adminApi.products.create(payload(fields))), {
    successMessage: props.id ? 'Produk diperbarui.' : 'Produk ditambahkan.',
    onSuccess: () => router.push({ name: 'admin.products' }),
  })
}

// Galat varian bisa datang per item (sizes.1), tampilkan yang pertama.
const err = (key) => form.errors.value[key] ?? Object.entries(form.errors.value).find(([k]) => k.startsWith(`${key}.`))?.[1]
</script>

<template>
  <LoadingState :loading="record.loading.value" :error="record.error.value" @retry="record.run()">
    <form class="card max-w-3xl space-y-5 p-6" novalidate @submit.prevent="save">
      <AlertMessage v-if="form.message.value">{{ form.message.value }}</AlertMessage>
      <p v-if="record.data.value?.order_items_count" class="text-sm text-stone-500">
        Produk ini muncul di {{ record.data.value.order_items_count }} item pesanan. Riwayat pesanan tetap memakai nama & harga saat dipesan.
      </p>

      <div class="grid gap-5 sm:grid-cols-2">
        <FormField id="name" label="Nama produk" required :error="err('name')">
          <input id="name" :aria-describedby="err('name') ? 'name-error' : undefined" v-model="form.fields.name" class="input" :aria-invalid="!!err('name')" />
        </FormField>
        <FormField id="sku" label="SKU" required :error="err('sku')">
          <input id="sku" :aria-describedby="err('sku') ? 'sku-error' : undefined" v-model="form.fields.sku" class="input" :aria-invalid="!!err('sku')" />
        </FormField>
        <FormField id="category_id" label="Kategori" required :error="err('category_id')">
          <select id="category_id" :aria-describedby="err('category_id') ? 'category_id-error' : undefined" v-model="form.fields.category_id" class="input" :aria-invalid="!!err('category_id')">
            <option value="" disabled>Pilih kategori</option>
            <option v-for="c in categories.data.value ?? []" :key="c.id" :value="c.id">{{ c.name }}{{ c.is_active ? '' : ' (nonaktif)' }}</option>
          </select>
        </FormField>
        <FormField id="stock" label="Stok" required :error="err('stock')">
          <input id="stock" :aria-describedby="err('stock') ? 'stock-error' : undefined" v-model.number="form.fields.stock" type="number" min="0" step="1" class="input" :aria-invalid="!!err('stock')" />
        </FormField>
        <FormField id="weight" label="Berat (gram)" required :error="err('weight')" hint="Dipakai untuk menghitung ongkos kirim.">
          <input id="weight" :aria-describedby="err('weight') ? 'weight-error' : 'weight-hint'" v-model.number="form.fields.weight" type="number" min="1" step="1" class="input" :aria-invalid="!!err('weight')" />
        </FormField>
        <FormField id="price" label="Harga normal (Rp)" required :error="err('price')">
          <input id="price" :aria-describedby="err('price') ? 'price-error' : undefined" v-model.number="form.fields.price" type="number" min="0" step="1" class="input" :aria-invalid="!!err('price')" />
        </FormField>
        <FormField id="sale_price" label="Harga diskon (Rp)" :error="err('sale_price')" hint="Kosongkan bila tidak diskon.">
          <input id="sale_price" :aria-describedby="err('sale_price') ? 'sale_price-error' : 'sale_price-hint'" v-model.number="form.fields.sale_price" type="number" min="0" step="1" class="input" :aria-invalid="!!err('sale_price')" />
        </FormField>
        <FormField id="sizes" label="Pilihan ukuran" :error="err('sizes')" hint="Pisahkan dengan koma, mis. S, M, L">
          <input id="sizes" :aria-describedby="err('sizes') ? 'sizes-error' : 'sizes-hint'" v-model="form.fields.sizes" class="input" :aria-invalid="!!err('sizes')" />
        </FormField>
        <FormField id="colors" label="Pilihan warna" :error="err('colors')" hint="Pisahkan dengan koma, mis. Hitam, Putih">
          <input id="colors" :aria-describedby="err('colors') ? 'colors-error' : 'colors-hint'" v-model="form.fields.colors" class="input" :aria-invalid="!!err('colors')" />
        </FormField>
        <FormField id="material" label="Bahan" :error="err('material')">
          <input id="material" :aria-describedby="err('material') ? 'material-error' : undefined" :aria-invalid="!!err('material')" v-model="form.fields.material" class="input" />
        </FormField>
      </div>

      <FormField id="description" label="Deskripsi" :error="err('description')">
        <textarea id="description" :aria-describedby="err('description') ? 'description-error' : undefined" :aria-invalid="!!err('description')" v-model="form.fields.description" rows="4" class="input" />
      </FormField>
      <FormField id="image" label="Foto produk" :error="err('image')" hint="JPG/PNG/WEBP, maks. 2 MB.">
        <ImageInput id="image" v-model="form.fields.image" :current-url="imageUrl" />
      </FormField>

      <div class="flex flex-wrap gap-6 text-sm">
        <label class="flex items-center gap-2"><input v-model="form.fields.is_active" type="checkbox" class="size-4 accent-brand-600" /> Aktif (tampil di toko)</label>
        <label class="flex items-center gap-2"><input v-model="form.fields.is_featured" type="checkbox" class="size-4 accent-brand-600" /> Produk unggulan</label>
      </div>

      <div class="flex gap-3 pt-2">
        <button type="submit" class="btn-primary" :disabled="form.submitting.value">Simpan</button>
        <RouterLink :to="{ name: 'admin.products' }" class="btn-secondary">Batal</RouterLink>
      </div>
    </form>
  </LoadingState>
</template>
