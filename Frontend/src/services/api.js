const BASE = 'http://localhost:5000/api'

function getToken() {
  return localStorage.getItem('token')
}

export async function api(path, method = 'GET', body = null, auth = true) {
  const headers = { 'Content-Type': 'application/json' }
  if (auth && getToken()) headers['Authorization'] = `Bearer ${getToken()}`

  const opts = { method, headers }
  if (body) opts.body = JSON.stringify(body)

  const res  = await fetch(BASE + path, opts)
  const data = await res.json().catch(() => ({}))
  return { ok: res.ok, status: res.status, data }
}

// Auth
export const authService = {
  login:    (email, password) => api('/auth/login',    'POST', { email, password }, false),
  register: (email, password) => api('/auth/register', 'POST', { email, password }, false),
}

// Products
export const productService = {
  getAll:  ()         => api('/products/', 'GET', null, false),
  create:  (body)     => api('/products/', 'POST', body),
  update:  (id, body) => api(`/products/${id}`, 'PUT', body),
  remove:  (id)       => api(`/products/${id}`, 'DELETE'),
}

// Categories
export const categoryService = {
  getAll:  ()         => api('/categories/'),
  create:  (body)     => api('/categories/', 'POST', body),
  update:  (id, body) => api(`/categories/${id}`, 'PUT', body),
  remove:  (id)       => api(`/categories/${id}`, 'DELETE'),
}

// Cart
export const cartService = {
  getAll:  ()              => api('/cart/'),
  add:     (product_id)    => api('/cart/', 'POST', { product_id, quantity: 1 }),
  update:  (id, quantity)  => api(`/cart/${id}`, 'PUT', { quantity }),
  remove:  (id)            => api(`/cart/${id}`, 'DELETE'),
}

// Orders
export const orderService = {
  getAll:  () => api('/orders/'),
  create:  () => api('/orders/', 'POST'),
}
