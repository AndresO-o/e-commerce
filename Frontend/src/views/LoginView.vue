<template>
  <div class="auth-wrapper">
    <div class="auth-card">
      <div class="auth-title">NOVA<em>.</em></div>
      <div class="auth-subtitle">// e-commerce platform</div>

      <div class="auth-tabs">
        <button :class="['auth-tab', { active: mode === 'login' }]"    @click="mode = 'login'">Ingresar</button>
        <button :class="['auth-tab', { active: mode === 'register' }]" @click="mode = 'register'">Registrar</button>
      </div>

      <div class="field">
        <label>Email</label>
        <input v-model="email" type="email" placeholder="correo@ejemplo.com" @keydown.enter="doAuth" />
      </div>
      <div class="field">
        <label>Contraseña</label>
        <input v-model="password" type="password" placeholder="••••••••" @keydown.enter="doAuth" />
      </div>

      <button class="btn btn-primary btn-full mt" :disabled="loading" @click="doAuth">
        <span v-if="loading" class="loader"></span>
        <span v-else>{{ mode === 'login' ? 'Ingresar' : 'Registrarse' }}</span>
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { authService } from '../services/api.js'
import { store } from '../services/store.js'
import { useToast } from '../composables/useToast.js'
import { cartService } from '../services/api.js'

const router   = useRouter()
const { toast } = useToast()

const mode     = ref('login')
const email    = ref('')
const password = ref('')
const loading  = ref(false)

async function doAuth() {
  if (!email.value || !password.value) return toast('Completa todos los campos', 'error')

  loading.value = true
  const { ok, data } = mode.value === 'login'
    ? await authService.login(email.value, password.value)
    : await authService.register(email.value, password.value)
  loading.value = false

  if (!ok) return toast(data.msg || data.error || 'Error', 'error')

  if (mode.value === 'register') {
    toast('Cuenta creada. Inicia sesión.', 'success')
    mode.value = 'login'
    return
  }

  store.login(data.token, email.value)

  // cargar count carrito
  const cart = await cartService.getAll()
  if (cart.ok) store.setCartCount(cart.data.reduce((s, i) => s + i.quantity, 0))

  router.push('/')
}
</script>

<style scoped>
.auth-wrapper { display: flex; align-items: center; justify-content: center; min-height: 80vh; }
.auth-card {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: 8px; padding: 2.5rem; width: 100%; max-width: 380px;
}
.auth-title { font-family: 'DM Serif Display', serif; font-size: 2rem; margin-bottom: .25rem; }
.auth-title em { color: var(--accent); font-style: normal; }
.auth-subtitle { color: var(--muted); font-size: 12px; margin-bottom: 2rem; font-family: 'DM Mono', monospace; }
.auth-tabs { display: flex; margin-bottom: 1.5rem; border-bottom: 1px solid var(--border); }
.auth-tab {
  background: none; border: none; color: var(--muted);
  font-family: 'DM Mono', monospace; font-size: 11px; text-transform: uppercase;
  letter-spacing: .08em; padding: 8px 16px; cursor: pointer;
  border-bottom: 2px solid transparent; margin-bottom: -1px; transition: all .2s;
}
.auth-tab.active { color: var(--accent); border-bottom-color: var(--accent); }
</style>
