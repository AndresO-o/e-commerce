<template>
  <div>
    <div class="page-header">
      <div>
        <div class="page-title">Categorías</div>
        <div class="page-subtitle">— {{ categories.length }} categorías</div>
      </div>
      <button class="btn btn-primary btn-sm" @click="openModal()">+ Nueva</button>
    </div>

    <div class="table-wrap">
      <table>
        <thead>
          <tr><th>ID</th><th>Nombre</th><th style="width:160px">Acciones</th></tr>
        </thead>
        <tbody>
          <tr v-if="!categories.length">
            <td colspan="3">
              <div class="empty"><div class="empty-icon">📂</div><div class="empty-text">Sin categorías</div></div>
            </td>
          </tr>
          <tr v-for="c in categories" :key="c.id">
            <td><span class="id-badge">#{{ c.id }}</span></td>
            <td>{{ c.name }}</td>
            <td>
              <div class="flex gap-sm">
                <button class="btn btn-ghost btn-sm"  @click="openModal(c)">Editar</button>
                <button class="btn btn-danger btn-sm" @click="remove(c.id)">Eliminar</button>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <Modal v-model="showModal" :title="editing ? 'Editar categoría' : 'Nueva categoría'">
      <div class="field">
        <label>Nombre *</label>
        <input v-model="name" @keydown.enter="save" />
      </div>
      <div class="flex gap-sm mt">
        <button class="btn btn-primary" @click="save">Guardar</button>
        <button class="btn btn-ghost"   @click="showModal = false">Cancelar</button>
      </div>
    </Modal>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import Modal from '../components/Modal.vue'
import { categoryService } from '../services/api.js'
import { useToast } from '../composables/useToast.js'

const { toast } = useToast()
const categories = ref([])
const showModal  = ref(false)
const editing    = ref(null)
const name       = ref('')

async function load() {
  const { ok, data } = await categoryService.getAll()
  if (ok) categories.value = data
}

function openModal(c = null) {
  editing.value   = c
  name.value      = c?.name || ''
  showModal.value = true
}

async function save() {
  if (!name.value.trim()) return toast('Nombre requerido', 'error')
  const { ok, data } = editing.value
    ? await categoryService.update(editing.value.id, { name: name.value })
    : await categoryService.create({ name: name.value })
  if (!ok) return toast(data.msg || 'Error', 'error')
  toast(editing.value ? 'Categoría actualizada' : 'Categoría creada', 'success')
  showModal.value = false
  load()
}

async function remove(id) {
  if (!confirm('¿Eliminar categoría?')) return
  const { ok, data } = await categoryService.remove(id)
  if (!ok) return toast(data.msg || 'Error', 'error')
  toast('Categoría eliminada', 'success')
  load()
}

onMounted(load)
</script>

<style scoped>
.id-badge { font-family: 'DM Mono', monospace; color: var(--muted); font-size: 11px; }
</style>
