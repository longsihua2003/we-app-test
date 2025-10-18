import Vue from 'vue'
import App from './App'
import store from './store'
import uView from 'uview-ui'

Vue.use(uView)
Vue.config.productionTip = false

App.mpType = 'app'

// 将 store 挂载到 Vue 实例
Vue.prototype.$store = store

const app = new Vue({
  store,
  ...App
})
app.$mount()

