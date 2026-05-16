<template>
  <Navbar v-if="store.token" />
  <main>
    <router-view />
  </main>
  <ToastContainer />
</template>

<script setup>
import { onMounted } from 'vue'
import Navbar         from './components/Navbar.vue'
import ToastContainer from './components/ToastContainer.vue'
import { store }      from './services/store.js'
import { cartService } from './services/api.js'

onMounted(async () => {
  if (store.token) {
    const { ok, data } = await cartService.getAll()
    if (ok) store.setCartCount(data.reduce((s, i) => s + i.quantity, 0))
  }
})
</script>

<style>
main {
  flex: 1;
  padding: 2rem;
  max-width: 1200px;
  margin: 0 auto;
  width: 100%;
}
#app { display: flex; flex-direction: column; min-height: 100vh; }
</style>
