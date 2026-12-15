const BASE_URL = (import.meta.env.VITE_API_URL ?? 'http://localhost:8000/api/v1').replace(/\/$/, '')

let getToken = () => null
let onUnauthorized = () => {}

/** Dipanggil sekali di main.js agar modul ini tidak bergantung pada store. */
export function configureHttp(options) {
  getToken = options.getToken
  onUnauthorized = options.onUnauthorized
}

/** Error terstandar dari kontrak API: { message, errors? } */
export class ApiError extends Error {
  constructor(status, message, errors = {}) {
    super(message)
    this.status = status
    this.errors = errors
  }
}

function buildUrl(path, query) {
  const url = new URL(BASE_URL + path)
  Object.entries(query ?? {}).forEach(([key, value]) => {
    if (value !== undefined && value !== null && value !== '') url.searchParams.set(key, value)
  })
  return url
}

async function send(method, path, { body, query, raw = false } = {}) {
  const headers = { Accept: 'application/json' }
  const token = getToken()
  if (token) headers.Authorization = `Bearer ${token}`

  const isForm = body instanceof FormData
  if (body !== undefined && !isForm) headers['Content-Type'] = 'application/json'

  let response
  try {
    response = await fetch(buildUrl(path, query), {
      method,
      headers,
      body: body === undefined ? undefined : isForm ? body : JSON.stringify(body),
    })
  } catch {
    throw new ApiError(0, 'Tidak dapat terhubung ke server. Periksa koneksi Anda.')
  }

  if (response.status === 401 && token && token === getToken()) onUnauthorized()

  if (!response.ok) {
    const payload = await response.json().catch(() => ({}))
    throw new ApiError(response.status, payload.message || `Terjadi kesalahan (${response.status}).`, payload.errors ?? {})
  }

  if (raw) return response
  return response.status === 204 ? null : response.json()
}

export const http = {
  get: (path, query) => send('GET', path, { query }),
  post: (path, body) => send('POST', path, { body }),
  put: (path, body) => send('PUT', path, { body }),
  patch: (path, body) => send('PATCH', path, { body }),
  delete: (path) => send('DELETE', path),

  /** Unduh file (mis. laporan Excel) yang membutuhkan token. */
  async download(path, query) {
    const response = await send('GET', path, { query, raw: true })
    const disposition = response.headers.get('Content-Disposition') ?? ''
    const fileName = disposition.match(/filename="?([^";]+)"?/)?.[1] ?? 'download'
    const url = URL.createObjectURL(await response.blob())
    const link = Object.assign(document.createElement('a'), { href: url, download: fileName })
    link.click()
    URL.revokeObjectURL(url)
  },
}
