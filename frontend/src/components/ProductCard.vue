<script setup>
import ProductImage from './ProductImage.vue'
import { rupiah } from '@/utils/format'

defineProps({ product: { type: Object, required: true } })
</script>

<template>
  <RouterLink :to="{ name: 'product', params: { slug: product.slug } }" class="group block">
    <div class="relative aspect-[4/5] overflow-hidden rounded-xl bg-stone-100">
      <ProductImage :src="product.image_url" :alt="product.name" class="transition duration-500 group-hover:scale-105" />
      <span v-if="product.is_on_sale" class="absolute top-3 left-3 rounded-full bg-brand-100 px-2.5 py-1 text-xs font-semibold text-brand-700">
        −{{ Math.round((1 - product.sale_price / product.price) * 100) }}%
      </span>
      <span v-if="product.stock === 0" class="absolute inset-x-3 bottom-3 rounded-lg bg-white/90 py-1.5 text-center text-xs font-semibold text-stone-700">Stok habis</span>
    </div>
    <div class="mt-3 space-y-1">
      <p class="text-xs text-stone-500">{{ product.category?.name }}</p>
      <h3 class="line-clamp-1 font-medium text-stone-900 group-hover:text-brand-600">{{ product.name }}</h3>
      <p class="text-sm">
        <span class="font-semibold text-stone-900">{{ rupiah(product.effective_price) }}</span>
        <span v-if="product.is_on_sale" class="ml-2 text-stone-400 line-through">{{ rupiah(product.price) }}</span>
      </p>
    </div>
  </RouterLink>
</template>
