import { createRouter, createWebHistory } from 'vue-router'
import { store } from '../services/store.js'

import LoginView     from '../views/LoginView.vue'
import HomeView      from '../views/HomeView.vue'
import ProductsView  from '../views/ProductsView.vue'
import CategoriesView from '../views/CategoriesView.vue'
import CartView      from '../views/CartView.vue'
import OrdersView    from '../views/OrdersView.vue'

const routes = [
  { path: '/login',       component: LoginView,      meta: { public: true } },
  { path: '/',            component: HomeView },
  { path: '/products',    component: ProductsView },
  { path: '/categories',  component: CategoriesView },
  { path: '/cart',        component: CartView },
  { path: '/orders',      component: OrdersView },
  { path: '/:pathMatch(.*)*', redirect: '/' }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// Guard: redirige a /login si no hay token
router.beforeEach((to) => {
  if (!to.meta.public && !store.token) return '/login'
})

export default router
