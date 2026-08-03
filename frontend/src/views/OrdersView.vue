<template>
  <div>
    <div class="page-header">
      <div>
        <div class="page-title">Mis Pedidos</div>
        <div class="page-subtitle">— {{ orders.length }} pedido{{ orders.length !== 1 ? 's' : '' }}</div>
      </div>
    </div>

    <div v-if="loading" class="empty"><div class="loader"></div></div>
    <div v-else-if="!orders.length" class="empty">
      <div class="empty-icon">📋</div>
      <div class="empty-text">Sin pedidos aún</div>
    </div>

    <div v-for="order in orders" :key="order.id" class="order-card">
      <div class="order-header" @click="toggle(order.id)">
        <div class="order-id">Pedido <span>#{{ order.id }}</span></div>
        <div class="order-date">{{ formatDate(order.order_date) }}</div>
        <div class="order-total">${{ order.total.toFixed(2) }}</div>
        <span class="chevron">{{ open === order.id ? '▴' : '▾' }}</span>
      </div>
      <div v-if="open === order.id" class="order-items">
        <div v-for="item in order.items" :key="item.product_id" class="order-item-row">
          <b>{{ item.name }}</b>
          <span>{{ item.quantity }} × ${{ item.unit_price.toFixed(2) }} = ${{ item.subtotal.toFixed(2) }}</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { orderService } from '../services/api.js'
import { useToast } from '../composables/useToast.js'

const { toast } = useToast()
const orders  = ref([])
const loading = ref(true)
const open    = ref(null)

function toggle(id) { open.value = open.value === id ? null : id }

function formatDate(d) {
  return new Date(d).toLocaleDateString('es-CO', {
    day: '2-digit', month: 'short', year: 'numeric',
    hour: '2-digit', minute: '2-digit'
  })
}

async function load() {
  const { ok, data } = await orderService.getAll()
  if (!ok) return toast('Error cargando pedidos', 'error')
  orders.value  = data
  loading.value = false
}

onMounted(load)
</script>

<style scoped>
.order-card { background: var(--surface); border: 1px solid var(--border); border-radius: 6px; margin-bottom: 1rem; overflow: hidden; }
.order-header { display: flex; align-items: center; justify-content: space-between; padding: 1rem 1.25rem; border-bottom: 1px solid var(--border); cursor: pointer; transition: background .2s; }
.order-header:hover { background: var(--surface2); }
.order-id   { font-family: 'DM Mono', monospace; font-size: 11px; color: var(--muted); }
.order-id span { color: var(--accent); font-size: 13px; }
.order-date { font-family: 'DM Mono', monospace; font-size: 11px; color: var(--muted); }
.order-total { font-family: 'DM Serif Display', serif; font-size: 1.2rem; }
.chevron { color: var(--muted); font-size: 12px; }
.order-items { padding: .75rem 1.25rem; }
.order-item-row { display: flex; justify-content: space-between; font-size: 12px; padding: 4px 0; border-bottom: 1px solid var(--border); color: var(--muted); font-family: 'DM Mono', monospace; }
.order-item-row:last-child { border-bottom: none; }
.order-item-row b { color: var(--text); }
</style>
