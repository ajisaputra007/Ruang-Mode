import { reactive } from 'vue'

const state = reactive({ items: [] })
let nextId = 1

function push(message, type) {
  const id = nextId++
  state.items.push({ id, message, type })
  setTimeout(() => dismiss(id), 4000)
}

function dismiss(id) {
  state.items = state.items.filter((t) => t.id !== id)
}

export const toast = {
  state,
  success: (message) => push(message, 'success'),
  error: (message) => push(message, 'error'),
  dismiss,
}
