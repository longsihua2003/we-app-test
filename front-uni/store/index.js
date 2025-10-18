import Vue from 'vue'
import Vuex from 'vuex'
import user from './modules/user'
import app from './modules/app'
import task from './modules/task'

Vue.use(Vuex)

const store = new Vuex.Store({
  modules: {
    user,
    app,
    task
  }
})

export default store

