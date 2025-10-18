/**
 * 用户状态管理
 */
import { setToken, clearToken, setUserInfo, clearUserInfo } from '@/utils/auth'
import { getUserInfo as fetchUserInfo, updateUserInfo, changeUserRole } from '@/api/user'

const state = {
  token: '',
  userInfo: null,
  loading: false
}

const mutations = {
  SET_TOKEN(state, token) {
    state.token = token
    setToken(token)
  },
  
  SET_USER_INFO(state, userInfo) {
    state.userInfo = userInfo
    setUserInfo(userInfo)
  },
  
  SET_LOADING(state, loading) {
    state.loading = loading
  },
  
  CLEAR_USER(state) {
    state.token = ''
    state.userInfo = null
    state.loading = false
    clearToken()
    clearUserInfo()
  }
}

const actions = {
  // 登录
  async login({ commit }, { access, user }) {
    commit('SET_TOKEN', access)
    commit('SET_USER_INFO', user)
  },
  
  // 获取用户信息
  async getUserInfo({ commit }) {
    commit('SET_LOADING', true)
    try {
      const res = await fetchUserInfo()
      if (res.success && res.data) {
        commit('SET_USER_INFO', res.data)
        return res.data
      }
    } catch (error) {
      // 获取用户信息失败
      throw error
    } finally {
      commit('SET_LOADING', false)
    }
  },
  
  // 更新用户信息
  async updateUserInfo({ commit }, data) {
    commit('SET_LOADING', true)
    try {
      const res = await updateUserInfo(data)
      if (res.success && res.data) {
        commit('SET_USER_INFO', res.data)
        return res.data
      }
    } catch (error) {
      // 更新用户信息失败
      throw error
    } finally {
      commit('SET_LOADING', false)
    }
  },
  
  // 切换用户角色
  async changeUserRole({ commit }, role) {
    commit('SET_LOADING', true)
    try {
      const res = await changeUserRole(role)
      if (res.success && res.data) {
        commit('SET_USER_INFO', res.data)
        return res.data
      }
    } catch (error) {
      // 切换角色失败
      throw error
    } finally {
      commit('SET_LOADING', false)
    }
  },
  
  // 登出
  logout({ commit }) {
    commit('CLEAR_USER')
  }
}

const getters = {
  isLoggedIn: state => !!state.token,
  userInfo: state => state.userInfo,
  userId: state => state.userInfo?.id || null,
  userRole: state => state.userInfo?.role || 'employer',
  userRoleDisplay: state => state.userInfo?.role_display || '雇主',
  isEmployer: state => state.userInfo?.role === 'employer',
  isWorker: state => state.userInfo?.role === 'worker',
  isBoth: state => state.userInfo?.role === 'both',
  loading: state => state.loading
}

export default {
  namespaced: true,
  state,
  mutations,
  actions,
  getters
}

