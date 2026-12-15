<script setup>
import { computed, ref } from 'vue'

const looks = [
  { name: 'Denim', image: '/images/denim.webp', alt: 'Paduan jaket dan celana denim', title: 'Santai dalam', accent: 'balutan denim.', intro: 'Mulai dari jaket favorit. Padukan denim dengan atasan sederhana untuk menemani hari yang panjang.' },
  { name: 'Rajut', image: '/images/rajut.webp', alt: 'Kardigan rajut lembut berwarna netral', title: 'Pelan sejenak,', accent: 'pakai rajut.', intro: 'Tekstur lembut dan warna tenang untuk pagi yang sejuk. Temukan rajut yang pas untuk gayamu.' },
  { name: 'Floral', image: '/images/floral.webp', alt: 'Blus bermotif bunga merah muda', title: 'Bawa bunga', accent: 'ke harimu.', intro: 'Sentuhan motif kecil memberi warna pada keseharian. Jelajahi koleksi floral dan pilih padananmu.' },
]
const index = ref(0)
const look = computed(() => looks[index.value])
const nextIndex = computed(() => (index.value + 1) % looks.length)
const next = computed(() => looks[nextIndex.value])
</script>

<template>
  <section class="lookbook" :data-look="look.name" aria-label="Lookbook koleksi">
    <div class="lookbook-inner">
      <div class="lookbook-copy">
        <p class="collection-label">Lookbook · Koleksi sehari-hari</p>
        <div :key="look.name" class="lookbook-story" aria-live="polite">
          <h1>{{ look.title }}<br><em>{{ look.accent }}</em></h1>
          <p class="lookbook-intro">{{ look.intro }}</p>
        </div>
        <div class="look-picker" role="group" aria-label="Pilih gaya koleksi">
          <button v-for="(item, i) in looks" :key="item.name" type="button" :aria-pressed="index === i" @click="index = i">
            <img :src="item.image" alt="" width="28" height="28">{{ item.name }}
          </button>
        </div>
        <RouterLink :to="{ name: 'catalog', query: { search: look.name } }" class="lookbook-action">
          Jelajahi {{ look.name.toLowerCase() }} <span aria-hidden="true">→</span>
        </RouterLink>
      </div>
      <div class="lookbook-photos">
        <div class="lookbook-frame">
          <img :key="look.image" :src="look.image" :alt="look.alt" fetchpriority="high" class="lookbook-cover">
        </div>
        <button type="button" class="lookbook-preview" :aria-label="`Tampilkan gaya ${next.name}`" @click="index = nextIndex">
          <img :src="next.image" alt="">
          <span>{{ next.name }} <b aria-hidden="true">↗</b></span>
        </button>
      </div>
    </div>
  </section>
</template>
