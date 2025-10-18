/**
 * 应用状态管理
 */
import { getDict } from '@/api/common'
import { STORAGE_KEYS } from '@/utils/config'

const state = {
  cityCode: '',
  cityName: '',
  categories: [],
  cities: []
}

const mutations = {
  SET_CITY(state, { code, name }) {
    state.cityCode = code
    state.cityName = name
    uni.setStorageSync(STORAGE_KEYS.CITY_CODE, code)
  },
  
  SET_DICT_DATA(state, { categories, cities }) {
    state.categories = categories || []
    state.cities = cities || []
  }
}

const actions = {
  // 设置城市
  setCity({ commit }, city) {
    commit('SET_CITY', city)
  },
  
  // 加载字典数据
  async loadDictData({ commit }) {
    try {
      const res = await getDict()
      if (res.success && res.data) {
        commit('SET_DICT_DATA', res.data)
        return res.data
      }
    } catch (error) {
      // 加载字典数据失败
    }
  }
}

const getters = {
  currentCity: state => ({
    code: state.cityCode,
    name: state.cityName
  }),
  categories: state => state.categories,
  cities: state => state.cities
}

export default {
  namespaced: true,
  state,
  mutations,
  actions,
  getters
}

