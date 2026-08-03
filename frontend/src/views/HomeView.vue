<template>
  <div class="hero">
    <div class="hero-label">Bienvenido</div>
    <h1 class="hero-title">Tu tienda<br><em>inteligente</em></h1>
    <p class="hero-sub">Explora productos, gestiona tu carrito y realiza pedidos en segundos.</p>
    <button class="btn btn-primary" @click="router.push('/products')">Ver productos →</button>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'
const router = useRouter()
</script>

<style scoped>
.hero { text-align: center; padding: 5rem 2rem; }
.hero-label { font-family: 'DM Mono', monospace; font-size: 11px; text-transform: uppercase; letter-spacing: .15em; color: var(--accent); margin-bottom: 1rem; }
.hero-title { font-family: 'DM Serif Display', serif; font-size: clamp(2.5rem, 6vw, 4.5rem); line-height: 1.05; margin-bottom: 1.25rem; }
.hero-title em { color: var(--accent); font-style: italic; }
.hero-sub { color: var(--muted); font-size: 14px; margin-bottom: 2rem; max-width: 400px; margin-left: auto; margin-right: auto; }
</style>
