let snapPromise = null

/**
 * Muat Snap.js dari Midtrans secara dinamis (hanya saat dibutuhkan).
 * client_key berasal dari backend (bukan server key) dan dipasang di atribut data-client-key.
 */
export function loadSnap(scriptUrl, clientKey) {
  if (window.snap) return Promise.resolve(window.snap)
  if (snapPromise) return snapPromise

  if (!scriptUrl || !clientKey) {
    return Promise.reject(new Error('Konfigurasi Midtrans tidak lengkap.'))
  }

  snapPromise = new Promise((resolve, reject) => {
    document.getElementById('midtrans-snap-script')?.remove()

    const script = document.createElement('script')
    script.id = 'midtrans-snap-script'
    script.src = scriptUrl
    script.setAttribute('data-client-key', clientKey)
    script.async = true

    const fail = () => {
      script.remove()
      snapPromise = null
      reject(new Error('Gagal memuat Midtrans Snap. Periksa koneksi internet Anda lalu coba lagi.'))
    }

    script.addEventListener(
      'load',
      () => {
        if (window.snap) resolve(window.snap)
        else fail()
      },
      { once: true },
    )
    script.addEventListener('error', fail, { once: true })

    document.head.appendChild(script)
  })

  return snapPromise
}
