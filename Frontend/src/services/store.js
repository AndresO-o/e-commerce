import { reactive } from 'vue'

export const store = reactive({
  token:     localStorage.getItem('token') || null,
  userEmail: localStorage.getItem('email') || '',
  cartCount: 0,

  login(token, email) {
    this.token     = token
    this.userEmail = email
    localStorage.setItem('token', token)
    localStorage.setItem('email', email)
  },

  logout() {
    this.token     = null
    this.userEmail = ''
    this.cartCount = 0
    localStorage.removeItem('token')
    localStorage.removeItem('email')
  },

  setCartCount(n) {
    this.cartCount = n
  }
})
