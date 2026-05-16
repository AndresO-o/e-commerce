<template>
  <div>
    <div class="page-header">
      <div>
        <div class="page-title">Productos</div>
        <div class="page-subtitle">— {{ filtered.length }} productos</div>
      </div>
      <button class="btn btn-primary btn-sm" @click="openModal()">+ Nuevo</button>
    </div>

    <!-- Filtros -->
    <div class="filter-bar">
      <button :class="['filter-chip', { active: currentCat === 'all' }]" @click="currentCat = 'all'">Todos</button>
      <button
        v-for="cat in categories" :key="cat.id"
        :class="['filter-chip', { active: currentCat === cat.id }]"
        @click="currentCat = cat.id"
      >{{ cat.name }}</button>
      <input class="search-input" v-model="search" placeholder="Buscar..." />
    </div>

    <!-- Grid -->
    <div v-if="loading" class="empty"><div class="loader"></div></div>
    <div v-else-if="!filtered.length" class="empty">
      <div class="empty-icon">📦</div>
      <div class="empty-text">Sin resultados</div>
    </div>
    <div v-else class="products-grid">
      <div v-for="p in filtered" :key="p.id" class="product-card">
        <div class="product-cat">{{ p.category_name || 'Sin categoría' }}</div>
        <div class="product-name">{{ p.name }}</div>
        <div class="product-info">{{ p.info || p.description || '—' }}</div>
        <div class="product-footer">
          <div class="product-price">
            ${{ p.unit_price.toFixed(2) }}
            <small>+{{ p.iva }}% IVA</small>
          </div>
          <div class="flex gap-sm">
            <button class="btn btn-sm btn-secondary" @click="openModal(p)">✎</button>
            <button class="btn btn-sm btn-primary"   @click="addToCart(p.id)">+</button>
          </div>
        </div>
      </div>
    </div>

    <!-- Modal -->
    <Modal v-model="showModal" :title="editing ? 'Editar producto' : 'Nuevo producto'">
      <div class="field"><label>Nombre *</label><input v-model="form.name" /></div>
      <div class="field"><label>Descripción</label><input v-model="form.description" /></div>
      <div class="field"><label>Info adicional</label><input v-model="form.info" /></div>
      <div class="grid-2">
        <div class="field"><label>Precio *</label><input v-model.number="form.unit_price" type="number" step="0.01" /></div>
        <div class="field"><label>IVA (%)</label><input v-model.number="form.iva" type="number" step="0.01" /></div>
      </div>
      <div class="field">
        <label>Categoría</label>
        <select v-model="form.category_id">
          <option :value="null">Sin categoría</option>
          <option v-for="c in categories" :key="c.id" :value="c.id">{{ c.name }}</option>
        </select>
      </div>
      <div class="flex gap-sm mt">
        <button class="btn btn-primary" @click="save">Guardar</button>
        <button class="btn btn-ghost"   @click="showModal = false">Cancelar</button>
      </div>
    </Modal>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import Modal from '../components/Modal.vue'
import { productService, categoryService, cartService } from '../services/api.js'
import { store } from '../services/store.js'
import { useToast } from '../composables/useToast.js'

const { toast } = useToast()

const products   = ref([])
const categories = ref([])
const loading    = ref(true)
const showModal  = ref(false)
const editing    = ref(null)
const search     = ref('')
const currentCat = ref('all')

const emptyForm = () => ({ name: '', description: '', info: '', unit_price: '', iva: 21, category_id: null })
const form = ref(emptyForm())

const filtered = computed(() => {
  let list = products.value
  if (currentCat.value !== 'all') list = list.filter(p => p.category_id == currentCat.value)
  if (search.value) {
    const q = search.value.toLowerCase()
    list = list.filter(p => p.name.toLowerCase().includes(q) || (p.description || '').toLowerCase().includes(q))
  }
  return list
})

async function load() {
  loading.value = true
  const [prod, cats] = await Promise.all([productService.getAll(), categoryService.getAll()])
  if (prod.ok) products.value   = prod.data
  if (cats.ok) categories.value = cats.data
  loading.value = false
}

function openModal(p = null) {
  editing.value  = p
  form.value     = p ? { ...p } : emptyForm()
  showModal.value = true
}

async function save() {
  if (!form.value.name || form.value.unit_price === '') return toast('Nombre y precio requeridos', 'error')
  const { ok, data } = editing.value
    ? await productService.update(editing.value.id, form.value)
    : await productService.create(form.value)
  if (!ok) return toast(data.msg || 'Error', 'error')
  toast(editing.value ? 'Producto actualizado' : 'Producto creado', 'success')
  showModal.value = false
  load()
}

async function addToCart(id) {
  const { ok, data } = await cartService.add(id)
  if (!ok) return toast(data.msg || 'Error', 'error')
  toast('Agregado al carrito', 'success')
  const cart = await cartService.getAll()
  if (cart.ok) store.setCartCount(cart.data.reduce((s, i) => s + i.quantity, 0))
}

onMounted(load)
</script>

<style scoped>
.filter-bar { display: flex; gap: 8px; margin-bottom: 1.5rem; flex-wrap: wrap; align-items: center; }
.filter-chip {
  background: none; border: 1px solid var(--border); color: var(--muted);
  font-family: 'DM Mono', monospace; font-size: 10px; text-transform: uppercase;
  letter-spacing: .06em; padding: 5px 12px; border-radius: 20px; cursor: pointer; transition: all .2s;
}
.filter-chip:hover { border-color: var(--muted); color: var(--text); }
.filter-chip.active { background: var(--accent); color: #0e0e0e; border-color: var(--accent); }
.search-input {
  background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius);
  color: var(--text); font-family: 'DM Mono', monospace; font-size: 12px;
  padding: 7px 14px; outline: none; width: 220px; margin-left: auto; transition: border-color .2s;
}
.search-input:focus { border-color: var(--accent); }
.search-input::placeholder { color: var(--muted); }
.products-grid {
  display: grid; grid-template-columns: repeat(auto-fill, minmax(240px, 1fr));
  gap: 1px; border: 1px solid var(--border); border-radius: 6px; overflow: hidden;
}
.product-card {
  background: var(--surface); padding: 1.25rem; transition: background .2s;
  display: flex; flex-direction: column; gap: 8px;
}
.product-card:hover { background: var(--surface2); }
.product-cat  { font-family: 'DM Mono', monospace; font-size: 10px; text-transform: uppercase; letter-spacing: .08em; color: var(--accent); }
.product-name { font-size: 15px; font-weight: 500; line-height: 1.3; }
.product-info { font-size: 11px; color: var(--muted); line-height: 1.4; flex: 1; }
.product-footer { display: flex; align-items: center; justify-content: space-between; margin-top: 4px; }
.product-price { font-family: 'DM Serif Display', serif; font-size: 1.3rem; }
.product-price small { font-family: 'DM Mono', monospace; font-size: 10px; color: var(--muted); display: block; }
</style>
