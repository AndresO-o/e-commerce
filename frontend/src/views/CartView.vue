<template>
  <div>
    <div class="page-header">
      <div>
        <div class="page-title">Carrito</div>
        <div class="page-subtitle">— {{ items.length }} producto{{ items.length !== 1 ? 's' : '' }}</div>
      </div>
    </div>

    <div class="cart-layout">
      <!-- Items -->
      <div class="table-wrap">
        <div v-if="!items.length" class="empty">
          <div class="empty-icon">🛒</div>
          <div class="empty-text">El carrito está vacío</div>
        </div>
        <div v-for="item in items" :key="item.id" class="cart-item">
          <div class="cart-item-info">
            <div class="cart-item-name">{{ item.product_name }}</div>
            <div class="cart-item-price">${{ item.unit_price.toFixed(2) }} c/u · IVA {{ item.iva }}%</div>
          </div>
          <div class="qty-control">
            <button class="qty-btn" @click="changeQty(item, item.quantity - 1)">−</button>
            <span class="qty-val">{{ item.quantity }}</span>
            <button class="qty-btn" @click="changeQty(item, item.quantity + 1)">+</button>
          </div>
          <div class="item-total">${{ itemTotal(item).toFixed(2) }}</div>
          <button class="btn btn-danger btn-sm" @click="removeItem(item.id)">✕</button>
        </div>
      </div>

      <!-- Resumen -->
      <div class="order-summary">
        <div class="summary-title">Resumen</div>
        <div v-for="item in items" :key="item.id" class="summary-row">
          <span>{{ item.product_name }} ×{{ item.quantity }}</span>
          <span>${{ itemTotal(item).toFixed(2) }}</span>
        </div>
        <div class="summary-total">
          <span>Total</span>
          <span>${{ total.toFixed(2) }}</span>
        </div>
        <button class="btn btn-primary btn-full mt2" :disabled="!items.length || processing" @click="checkout">
          <span v-if="processing" class="loader"></span>
          <span v-else>Confirmar pedido</span>
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { cartService, orderService } from '../services/api.js'
import { store } from '../services/store.js'
import { useToast } from '../composables/useToast.js'

const { toast }  = useToast()
const router     = useRouter()
const items      = ref([])
const processing = ref(false)

const itemTotal = (item) => {
  const sub = item.quantity * item.unit_price
  return sub + sub * item.iva / 100
}
const total = computed(() => items.value.reduce((s, i) => s + itemTotal(i), 0))

async function load() {
  const { ok, data } = await cartService.getAll()
  if (ok) {
    items.value = data
    store.setCartCount(data.reduce((s, i) => s + i.quantity, 0))
  }
}

async function changeQty(item, qty) {
  if (qty < 1) return removeItem(item.id)
  const { ok, data } = await cartService.update(item.id, qty)
  if (!ok) return toast(data.msg || 'Error', 'error')
  load()
}

async function removeItem(id) {
  const { ok, data } = await cartService.remove(id)
  if (!ok) return toast(data.msg || 'Error', 'error')
  toast('Producto eliminado', 'success')
  load()
}

async function checkout() {
  processing.value = true
  const { ok, data } = await orderService.create()
  processing.value = false
  if (!ok) return toast(data.msg || 'Error al procesar', 'error')
  toast(`Pedido #${data.order_id} creado — $${data.total}`, 'success')
  store.setCartCount(0)
  router.push('/orders')
}

onMounted(load)
</script>

<style scoped>
.cart-layout { display: grid; grid-template-columns: 1fr 300px; gap: 1.5rem; }
.cart-item { display: flex; align-items: center; gap: 1rem; padding: 1rem; border-bottom: 1px solid var(--border); }
.cart-item:last-child { border-bottom: none; }
.cart-item-info { flex: 1; }
.cart-item-name  { font-weight: 500; font-size: 14px; }
.cart-item-price { font-family: 'DM Mono', monospace; font-size: 11px; color: var(--muted); margin-top: 2px; }
.qty-control { display: flex; align-items: center; gap: 8px; }
.qty-btn {
  background: var(--surface2); border: 1px solid var(--border); color: var(--text);
  width: 28px; height: 28px; border-radius: var(--radius); cursor: pointer;
  font-size: 16px; display: flex; align-items: center; justify-content: center;
  transition: all .2s; font-family: 'DM Mono', monospace;
}
.qty-btn:hover { border-color: var(--accent); color: var(--accent); }
.qty-val { font-family: 'DM Mono', monospace; font-size: 13px; min-width: 24px; text-align: center; }
.item-total { font-family: 'DM Serif Display', serif; font-size: 1.1rem; min-width: 70px; text-align: right; }
.order-summary { background: var(--surface); border: 1px solid var(--border); border-radius: 6px; padding: 1.5rem; height: fit-content; position: sticky; top: 80px; }
.summary-title { font-family: 'DM Serif Display', serif; font-size: 1.2rem; margin-bottom: 1rem; padding-bottom: .75rem; border-bottom: 1px solid var(--border); }
.summary-row { display: flex; justify-content: space-between; font-size: 12px; padding: 4px 0; color: var(--muted); font-family: 'DM Mono', monospace; }
.summary-total { display: flex; justify-content: space-between; padding: 12px 0 0; margin-top: 8px; border-top: 1px solid var(--border); font-family: 'DM Serif Display', serif; font-size: 1.3rem; }
@media (max-width: 768px) { .cart-layout { grid-template-columns: 1fr; } }
</style>
