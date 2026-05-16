<template>
  <nav>
    <div class="nav-brand" @click="router.push('/')">NOVA</div>

    <div class="nav-links">
      <router-link to="/products"   custom v-slot="{ navigate, isActive }">
        <button :class="['nav-btn', { active: isActive }]" @click="navigate">Productos</button>
      </router-link>
      <router-link to="/categories" custom v-slot="{ navigate, isActive }">
        <button :class="['nav-btn', { active: isActive }]" @click="navigate">Categorías</button>
      </router-link>
      <router-link to="/cart" custom v-slot="{ navigate, isActive }">
        <button :class="['nav-btn cart-badge', { active: isActive }]" @click="navigate">
          Carrito <span class="badge-count">{{ store.cartCount }}</span>
        </button>
      </router-link>
      <router-link to="/orders" custom v-slot="{ navigate, isActive }">
        <button :class="['nav-btn', { active: isActive }]" @click="navigate">Pedidos</button>
      </router-link>
    </div>

    <div class="nav-user">
      <span>{{ store.userEmail }}</span>
      <button class="nav-btn" @click="handleLogout">Salir</button>
    </div>
  </nav>
</template>

<script setup>
import { useRouter } from 'vue-router'
import { store } from '../services/store.js'

const router = useRouter()

function handleLogout() {
  store.logout()
  router.push('/login')
}
</script>

<style scoped>
nav {
  display: flex; align-items: center; justify-content: space-between;
  padding: 0 2rem; height: 60px; border-bottom: 1px solid var(--border);
  position: sticky; top: 0;
  background: rgba(14,14,14,0.92); backdrop-filter: blur(12px); z-index: 100;
}
.nav-brand {
  font-family: 'DM Serif Display', serif; font-size: 1.5rem;
  color: var(--accent); letter-spacing: -0.02em; cursor: pointer;
}
.nav-links { display: flex; align-items: center; gap: .25rem; }
.nav-btn {
  background: none; border: 1px solid transparent; color: var(--muted);
  font-family: 'DM Mono', monospace; font-size: 11px; padding: 6px 14px;
  border-radius: var(--radius); cursor: pointer; transition: all .2s;
  letter-spacing: .05em; text-transform: uppercase;
}
.nav-btn:hover  { color: var(--text); border-color: var(--border); }
.nav-btn.active { color: var(--accent); border-color: var(--accent); background: rgba(200,245,58,.06); }
.cart-badge { display: inline-flex; align-items: center; gap: 6px; }
.badge-count {
  background: var(--accent); color: #0e0e0e; font-family: 'DM Mono', monospace;
  font-size: 10px; font-weight: 500; padding: 1px 6px; border-radius: 20px; min-width: 18px; text-align: center;
}
.nav-user { display: flex; align-items: center; gap: 8px; font-size: 12px; color: var(--muted); font-family: 'DM Mono', monospace; }
.nav-user span { color: var(--accent); }
</style>
