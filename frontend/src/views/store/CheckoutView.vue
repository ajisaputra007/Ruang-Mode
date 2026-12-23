<script setup>
import { computed, onScopeDispose, ref, watch } from 'vue'
import { useRouter } from 'vue-router'
import { accountApi, paymentApi, shippingApi } from '@/api'
import { useAsync } from '@/composables/useAsync'
import { useCartQuote } from '@/composables/useCartQuote'
import { useForm } from '@/composables/useForm'
import { auth } from '@/stores/auth'
import { cart } from '@/stores/cart'
import { formatEtd, formatGram, rupiah } from '@/utils/format'
import AlertMessage from '@/components/AlertMessage.vue'
import FormField from '@/components/FormField.vue'
import OrderSummary from '@/components/OrderSummary.vue'

const router = useRouter()

// Status integrasi RajaOngkir (aktif/tidak, gudang asal, daftar ekspedisi).
const meta = useAsync(() => shippingApi.meta().then((r) => r.data))
const shippingEnabled = computed(() => !!meta.data.value?.enabled)

// Dropdown wilayah bertingkat: provinsi -> kota/kabupaten -> kecamatan.
const provinces = ref([])
const cities = ref([])
const districts = ref([])
const selectedProvince = ref('')
const selectedCity = ref('')
const selectedDistrict = ref('')
const provincesLoading = ref(false)
const citiesLoading = ref(false)
const districtsLoading = ref(false)
const provincesError = ref('')
const citiesError = ref('')
const districtsError = ref('')
let provincesSeq = 0
let citiesSeq = 0
let districtsSeq = 0

const courier = ref('')
const selectedService = ref('')
// Snapshot tujuan & kurir saat tombol "Cek Ongkir" ditekan.
const shippingCheck = ref(null)

async function loadProvinces() {
  const call = ++provincesSeq
  provincesLoading.value = true
  provincesError.value = ''
  try {
    const { data } = await shippingApi.provinces()
    if (call === provincesSeq) provinces.value = data
  } catch (e) {
    if (call === provincesSeq) {
      provinces.value = []
      provincesError.value = e.message
    }
  } finally {
    if (call === provincesSeq) provincesLoading.value = false
  }
}

async function loadCities(provinceId) {
  const call = ++citiesSeq
  citiesLoading.value = true
  citiesError.value = ''
  try {
    const { data } = await shippingApi.cities(provinceId)
    if (call === citiesSeq) cities.value = data
  } catch (e) {
    if (call === citiesSeq) {
      cities.value = []
      citiesError.value = e.message
    }
  } finally {
    if (call === citiesSeq) citiesLoading.value = false
  }
}

async function loadDistricts(cityId) {
  const call = ++districtsSeq
  districtsLoading.value = true
  districtsError.value = ''
  try {
    const { data } = await shippingApi.districts(cityId)
    if (call === districtsSeq) districts.value = data
  } catch (e) {
    if (call === districtsSeq) {
      districts.value = []
      districtsError.value = e.message
    }
  } finally {
    if (call === districtsSeq) districtsLoading.value = false
  }
}

// Muat provinsi & pilih ekspedisi default saat integrasi aktif.
watch(
  shippingEnabled,
  (enabled) => {
    if (!enabled) return
    const couriers = meta.data.value?.couriers ?? []
    if (!courier.value) {
      courier.value = couriers.find((c) => c.code === 'jne')?.code ?? couriers[0]?.code ?? ''
    }
    if (!provinces.value.length && !provincesLoading.value) loadProvinces()
  },
  { immediate: true },
)

function resetShippingCheck() {
  shippingCheck.value = null
  selectedService.value = ''
}

function onProvinceChange() {
  citiesSeq++
  districtsSeq++
  selectedCity.value = ''
  selectedDistrict.value = ''
  cities.value = []
  districts.value = []
  citiesLoading.value = false
  districtsLoading.value = false
  citiesError.value = ''
  districtsError.value = ''
  resetShippingCheck()
  if (selectedProvince.value) loadCities(selectedProvince.value)
}

function onCityChange() {
  districtsSeq++
  selectedDistrict.value = ''
  districts.value = []
  districtsLoading.value = false
  districtsError.value = ''
  resetShippingCheck()
  if (selectedCity.value) loadDistricts(selectedCity.value)
}

function onDistrictChange() {
  resetShippingCheck()
}

function onCourierChange() {
  resetShippingCheck()
}

const destination = computed(() => {
  if (!selectedDistrict.value) return null
  const district = districts.value.find((item) => item.id === selectedDistrict.value)
  if (!district) return null
  const city = cities.value.find((item) => item.id === selectedCity.value)
  const province = provinces.value.find((item) => item.id === selectedProvince.value)
  return {
    id: district.id,
    label: [district.name, city?.name, province?.name].filter(Boolean).join(', '),
  }
})

// Konteks pengiriman hanya dikirim ke /cart/quote setelah tombol Cek Ongkir ditekan.
const { quote, loading, error, refresh } = useCartQuote(() => {
  if (!shippingEnabled.value || !shippingCheck.value) return {}
  return {
    destination_id: shippingCheck.value.destination_id,
    destination_label: shippingCheck.value.destination_label,
    courier: shippingCheck.value.courier,
    shipping_service: selectedService.value || null,
  }
})

function checkShipping() {
  if (!destination.value || !courier.value) return
  const snapshot = {
    destination_id: destination.value.id,
    destination_label: destination.value.label,
    courier: courier.value,
  }
  const same = JSON.stringify(snapshot) === JSON.stringify(shippingCheck.value)
  const hadService = !!selectedService.value
  selectedService.value = ''
  shippingCheck.value = snapshot
  // Bila pilihan sama persis dan layanan sebelumnya kosong, watcher tidak terpicu.
  if (same && !hadService && !loading.value) refresh()
}

onScopeDispose(() => {
  provincesSeq++
  citiesSeq++
  districtsSeq++
})

// Sinkronkan pilihan layanan dengan layanan yang dipilih server (termurah bila belum dipilih).
watch(quote, (value) => {
  const selected = value?.shipping?.selected
  if (value?.shipping?.source === 'rajaongkir' && selected?.service && selectedService.value !== selected.service) {
    selectedService.value = selected.service
  }
})

const shippingNote = computed(() => {
  const selected = quote.value?.shipping?.selected
  if (!selected) return ''
  const courierLabel = meta.data.value?.couriers?.find((c) => c.code === selected.code)?.label ?? selected.name
  const etd = formatEtd(selected.etd)
  return [courierLabel, selected.service, etd && `Est. ${etd}`].filter(Boolean).join(' · ')
})

const pendingShipping = computed(() => quote.value?.shipping?.source === 'pending')
const pendingShippingLabel = computed(() => (meta.loading.value ? 'Memuat layanan…' : 'Klik Cek Ongkir'))
const checkingShipping = computed(() => !!shippingCheck.value && loading.value)

const shippingReady = computed(() => {
  if (!quote.value?.valid || meta.loading.value || meta.error.value) return false
  if (!shippingEnabled.value) return true
  if (!shippingCheck.value) return false
  const selected = quote.value.shipping?.selected
  return (
    quote.value.shipping?.source === 'rajaongkir' &&
    !!selected &&
    selectedService.value === selected.service
  )
})

// Status integrasi Midtrans (hanya client key + snap.js yang diekspos backend).
const paymentConfig = useAsync(() => paymentApi.config().then((r) => r.data))
const midtransEnabled = computed(() => !!paymentConfig.data.value?.enabled)

const methods = computed(() => [
  {
    value: 'midtrans',
    label: 'Midtrans (Payment Gateway)',
    note: midtransEnabled.value
      ? 'Virtual Account, e-wallet (GoPay, ShopeePay, DANA), kartu kredit/debit, QRIS, dan gerai retail. Jendela pembayaran Snap terbuka setelah pesanan dibuat.'
      : paymentConfig.data.value?.message || 'Pembayaran online Midtrans belum aktif.',
    disabled: !midtransEnabled.value,
  },
  { value: 'cod', label: 'Bayar di Tempat (COD)', note: 'Bayar tunai saat pesanan diterima.', disabled: false },
])

const form = useForm({
  shipping_address: auth.state.user?.address ?? '',
  payment_method: 'midtrans',
  notes: '',
})

// Bila Midtrans belum dikonfigurasi, otomatis pilih COD agar tombol pesan tetap bisa dipakai.
watch(
  () => paymentConfig.loading.value,
  (loading) => {
    if (loading) return
    if (!midtransEnabled.value && form.fields.payment_method === 'midtrans') {
      form.fields.payment_method = 'cod'
    }
  },
  { immediate: true },
)

const paymentReady = computed(() => {
  if (paymentConfig.loading.value) return false
  const method = form.fields.payment_method
  if (!method) return false
  return method !== 'midtrans' || midtransEnabled.value
})

// Error per item dari backend (mis. "items.0": "Stok tersisa 2.")
const itemErrors = computed(() =>
  Object.entries(form.errors.value)
    .filter(([key]) => key.startsWith('items.'))
    .map(([key, message]) => `${cart.state.items[Number(key.split('.')[1])]?.name ?? 'Item'}: ${message}`),
)

function placeOrder() {
  if (loading.value || form.submitting.value || !shippingReady.value || !paymentReady.value) return
  const shipping = shippingEnabled.value
    ? {
        destination_id: shippingCheck.value?.destination_id,
        destination_label: shippingCheck.value?.destination_label,
        courier: shippingCheck.value?.courier,
        shipping_service: selectedService.value,
      }
    : {}

  form.submit((fields) => accountApi.checkout({ ...fields, ...shipping, items: cart.payload() }), {
    onSuccess: ({ data }) => {
      cart.clear()
      const query = { baru: 1 }
      if (data.payment_method === 'midtrans' && data.midtrans_snap_token) query.bayar = 1
      router.replace({ name: 'account.order', params: { id: data.id }, query })
    },
  })
}
</script>

<template>
  <div class="mx-auto max-w-6xl px-4 py-10 sm:px-6">
    <h1 class="page-title">Checkout</h1>

    <div v-if="!cart.state.items.length" class="mt-8">
      <AlertMessage tone="info">Keranjang Anda kosong. <RouterLink :to="{ name: 'catalog' }" class="font-semibold underline">Belanja dulu</RouterLink>.</AlertMessage>
    </div>

    <form v-else class="mt-8 grid gap-8 lg:grid-cols-3" novalidate @submit.prevent="placeOrder">
      <div class="space-y-6 lg:col-span-2">
        <AlertMessage v-if="form.message.value && !itemErrors.length">{{ form.message.value }}</AlertMessage>
        <AlertMessage v-if="itemErrors.length">
          <p class="font-semibold">Beberapa item perlu diperbaiki:</p>
          <ul class="mt-1 list-disc pl-5"><li v-for="msg in itemErrors" :key="msg">{{ msg }}</li></ul>
          <RouterLink :to="{ name: 'cart' }" class="mt-2 inline-block font-semibold underline">Kembali ke keranjang</RouterLink>
        </AlertMessage>

        <section class="card p-6">
          <h2 class="mb-4 font-semibold">Alamat pengiriman</h2>
          <FormField id="shipping_address" label="Alamat lengkap" required :error="form.errors.value.shipping_address" hint="Jalan, nomor rumah, kota, provinsi, kode pos.">
            <textarea id="shipping_address" :aria-describedby="form.errors.value.shipping_address ? 'shipping_address-error' : 'shipping_address-hint'" v-model="form.fields.shipping_address" rows="3" class="input" :aria-invalid="!!form.errors.value.shipping_address" required />
          </FormField>
          <FormField id="notes" class="mt-4" label="Catatan untuk penjual" :error="form.errors.value.notes">
            <textarea id="notes" :aria-describedby="form.errors.value.notes ? 'notes-error' : undefined" :aria-invalid="!!form.errors.value.notes" v-model="form.fields.notes" rows="2" class="input" maxlength="500" placeholder="Opsional" />
          </FormField>
        </section>

        <section class="card p-6">
          <div class="mb-4 flex flex-wrap items-start justify-between gap-2">
            <div>
              <h2 class="font-semibold">Layanan Pengiriman</h2>
              <p v-if="quote?.weight" class="mt-1 text-sm text-stone-500">
                Total berat paket: <span class="font-medium text-stone-700">{{ formatGram(quote.weight) }}</span>
              </p>
            </div>
            <span class="text-xs text-stone-400">Dihitung otomatis dari berat keranjang</span>
          </div>

          <p v-if="meta.loading.value" role="status" class="text-sm text-stone-600">Memuat layanan pengiriman…</p>
          <AlertMessage v-else-if="meta.error.value">
            {{ meta.error.value.message }} <button type="button" class="underline" @click="meta.run()">Muat ulang</button>
          </AlertMessage>
          <AlertMessage v-else-if="!shippingEnabled" tone="info">
            {{ meta.data.value?.message || 'Integrasi RajaOngkir belum aktif.' }}
            Ongkos kirim flat {{ rupiah(meta.data.value?.flat_cost ?? 0) }} per pesanan.
          </AlertMessage>

          <div v-else class="space-y-4">
            <div class="grid gap-4 sm:grid-cols-3">
              <FormField id="destination_province" label="Provinsi" required>
                <select
                  id="destination_province"
                  v-model="selectedProvince"
                  class="input"
                  :disabled="provincesLoading || !provinces.length"
                  @change="onProvinceChange"
                >
                  <option value="" disabled>{{ provincesLoading ? 'Memuat provinsi…' : 'Pilih provinsi' }}</option>
                  <option v-for="province in provinces" :key="province.id" :value="province.id">{{ province.name }}</option>
                </select>
                <p v-if="provincesError" class="mt-1 text-xs text-red-600">
                  {{ provincesError }}
                  <button type="button" class="font-semibold underline" @click="loadProvinces">Muat ulang</button>
                </p>
              </FormField>

              <FormField id="destination_city" label="Kota / Kabupaten" required>
                <select
                  id="destination_city"
                  v-model="selectedCity"
                  class="input"
                  :disabled="!selectedProvince || citiesLoading || !cities.length"
                  @change="onCityChange"
                >
                  <option value="" disabled>{{ citiesLoading ? 'Memuat kota…' : 'Pilih kota / kabupaten' }}</option>
                  <option v-for="city in cities" :key="city.id" :value="city.id">{{ city.name }}</option>
                </select>
                <p v-if="citiesError" class="mt-1 text-xs text-red-600">
                  {{ citiesError }}
                  <button type="button" class="font-semibold underline" @click="loadCities(selectedProvince)">Muat ulang</button>
                </p>
              </FormField>

              <FormField
                id="destination_district"
                label="Kecamatan"
                required
                :error="form.errors.value.destination_id || form.errors.value.destination_label"
              >
                <select
                  id="destination_district"
                  v-model="selectedDistrict"
                  class="input"
                  :disabled="!selectedCity || districtsLoading || !districts.length"
                  :aria-invalid="!!(form.errors.value.destination_id || form.errors.value.destination_label)"
                  @change="onDistrictChange"
                >
                  <option value="" disabled>{{ districtsLoading ? 'Memuat kecamatan…' : 'Pilih kecamatan' }}</option>
                  <option v-for="district in districts" :key="district.id" :value="district.id">{{ district.name }}</option>
                </select>
                <p v-if="districtsError" class="mt-1 text-xs text-red-600">
                  {{ districtsError }}
                  <button type="button" class="font-semibold underline" @click="loadDistricts(selectedCity)">Muat ulang</button>
                </p>
              </FormField>
            </div>

            <div class="grid gap-4 sm:grid-cols-[minmax(0,1fr)_auto] sm:items-end">
              <FormField id="courier" label="Kurir" required :error="form.errors.value.courier">
                <select id="courier" v-model="courier" class="input" :aria-invalid="!!form.errors.value.courier" @change="onCourierChange">
                  <option value="" disabled>Pilih kurir</option>
                  <option v-for="c in meta.data.value?.couriers ?? []" :key="c.code" :value="c.code">{{ c.label }}</option>
                </select>
              </FormField>
              <button
                type="button"
                class="btn-primary h-[42px] px-5"
                :disabled="!destination || !courier || checkingShipping"
                @click="checkShipping"
              >
                {{ checkingShipping ? 'Menghitung…' : 'Cek Ongkir' }}
              </button>
            </div>

            <p class="text-xs text-stone-500">
              Tarif real-time dari RajaOngkir (asal: {{ meta.data.value?.origin?.label || '-' }}) berdasarkan total berat keranjang.
            </p>

            <p v-if="!shippingCheck" class="text-sm text-stone-500">
              Pilih provinsi, kota/kabupaten, kecamatan, dan kurir lalu klik <strong>Cek Ongkir</strong>.
            </p>
            <p v-else-if="loading" role="status" class="text-sm text-stone-500">Menghitung ongkos kirim…</p>
            <FormField
              v-else-if="quote?.shipping?.source === 'rajaongkir'"
              id="shipping_service"
              label="Layanan pengiriman"
              required
              :error="form.errors.value.shipping_service"
            >
              <div v-if="quote.shipping.options.length" class="space-y-2">
                <label
                  v-for="option in quote.shipping.options"
                  :key="`${option.code}-${option.service}`"
                  class="flex cursor-pointer items-start justify-between gap-3 rounded-lg border p-3 transition"
                  :class="selectedService === option.service ? 'border-brand-600 bg-brand-50' : 'border-stone-200 hover:border-stone-300'"
                >
                  <span class="flex items-start gap-3">
                    <input v-model="selectedService" type="radio" name="shipping_service" :value="option.service" class="mt-1 accent-brand-600" />
                    <span>
                      <span class="block text-sm font-semibold">{{ option.name }} {{ option.service }}</span>
                      <span class="block text-xs text-stone-500">
                        {{ option.description || 'Layanan pengiriman' }}<template v-if="option.etd"> · Estimasi {{ formatEtd(option.etd) }}</template>
                      </span>
                    </span>
                  </span>
                  <span class="shrink-0 text-sm font-semibold">{{ rupiah(option.cost) }}</span>
                </label>
              </div>
              <p v-else class="text-sm text-stone-500">{{ quote.shipping.message || 'Layanan pengiriman tidak tersedia.' }}</p>
              <p v-if="shippingNote" class="mt-2 text-xs text-stone-500">Terpilih: {{ shippingNote }}</p>
            </FormField>
            <p v-else-if="quote?.shipping?.message" class="text-sm text-stone-500">{{ quote.shipping.message }}</p>
          </div>
        </section>

        <fieldset class="card p-6">
          <legend class="sr-only">Metode pembayaran</legend>
          <h2 class="mb-4 font-semibold" aria-hidden="true">Metode pembayaran</h2>
          <p v-if="paymentConfig.loading.value" role="status" class="mb-3 text-sm text-stone-500">Memuat metode pembayaran…</p>
          <AlertMessage v-else-if="paymentConfig.error.value" tone="info" class="mb-3">
            Gagal memuat layanan pembayaran online: {{ paymentConfig.error.value.message }}.
            <button type="button" class="font-semibold underline" @click="paymentConfig.run()">Muat ulang</button>
          </AlertMessage>
          <AlertMessage v-else-if="!midtransEnabled" tone="info" class="mb-3">
            {{ paymentConfig.data.value?.message || 'Pembayaran online Midtrans belum aktif.' }}
            Sementara ini Anda dapat memesan dengan COD.
          </AlertMessage>
          <div class="space-y-3">
            <label
              v-for="method in methods"
              :key="method.value"
              class="flex items-start gap-3 rounded-lg border p-4 transition"
              :class="[
                form.fields.payment_method === method.value ? 'border-brand-600 bg-brand-50' : 'border-stone-200 hover:border-stone-300',
                method.disabled ? 'cursor-not-allowed opacity-60' : 'cursor-pointer',
              ]"
            >
              <input v-model="form.fields.payment_method" type="radio" name="payment_method" :value="method.value" :disabled="method.disabled" class="mt-1 accent-brand-600" />
              <span>
                <span class="block text-sm font-semibold">{{ method.label }}</span>
                <span class="block text-sm text-stone-500">{{ method.note }}</span>
              </span>
            </label>
          </div>
          <p v-if="form.errors.value.payment_method" class="mt-2 text-xs text-red-600">{{ form.errors.value.payment_method }}</p>
        </fieldset>
      </div>

      <aside class="card h-fit p-6 lg:sticky lg:top-24">
        <h2 class="mb-4 font-semibold">Pesanan Anda</h2>
        <ul class="mb-4 space-y-3 text-sm">
          <li v-for="(item, index) in cart.state.items" :key="item.key" class="flex justify-between gap-3">
            <span class="min-w-0">
              <span class="line-clamp-1">{{ item.name }} × {{ item.quantity }}</span>
              <span class="text-xs text-stone-500">{{ [item.size, item.color].filter(Boolean).join(' · ') }}</span>
              <span v-if="quote?.lines[index]?.error" class="block text-xs text-red-600">{{ quote.lines[index].error }}</span>
            </span>
            <span class="shrink-0">{{ rupiah((quote?.lines[index]?.price ?? item.price) * item.quantity) }}</span>
          </li>
        </ul>
        <OrderSummary
          v-if="quote"
          :subtotal="quote.subtotal"
          :shipping="quote.shipping_cost"
          :total="quote.total"
          :shipping-pending="pendingShipping"
          :shipping-pending-label="pendingShippingLabel"
          :shipping-note="shippingNote"
        />
        <p v-if="loading" role="status" class="text-sm text-stone-600">Memeriksa harga, stok, dan ongkos kirim…</p>
        <AlertMessage v-if="error">
          {{ error.message }} <button type="button" class="underline" @click="refresh">Hitung ulang</button>
        </AlertMessage>
        <RouterLink v-if="quote && !quote.valid" :to="{ name: 'cart' }" class="text-sm font-semibold text-brand-600 underline">Perbaiki isi keranjang</RouterLink>
        <button type="submit" class="btn-primary mt-6 w-full py-3" :disabled="form.submitting.value || loading || !shippingReady || !paymentReady">
          {{ form.submitting.value ? 'Memproses…' : form.fields.payment_method === 'midtrans' ? 'Buat pesanan & bayar' : 'Buat pesanan' }}
        </button>
      </aside>
    </form>
  </div>
</template>
