import { ref } from 'vue'

const toasts = ref([])
let counter = 0

export function useToast() {
  function toast(msg, type = 'info') {
    const id = ++counter
    toasts.value.push({ id, msg, type })
    setTimeout(() => {
      toasts.value = toasts.value.filter(t => t.id !== id)
    }, 3500)
  }
  return { toasts, toast }
}
