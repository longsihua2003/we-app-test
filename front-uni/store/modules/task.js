/**
 * 任务状态管理
 */

const state = {
  taskList: [],
  currentTask: null,
  filters: {
    city: '',
    category: '',
    tags: [],
    status: 'open'
  }
}

const mutations = {
  SET_TASK_LIST(state, list) {
    state.taskList = list
  },
  
  SET_CURRENT_TASK(state, task) {
    state.currentTask = task
  },
  
  SET_FILTERS(state, filters) {
    state.filters = { ...state.filters, ...filters }
  },
  
  CLEAR_FILTERS(state) {
    state.filters = {
      city: '',
      category: '',
      tags: [],
      status: 'open'
    }
  }
}

const actions = {
  // 设置任务列表
  setTaskList({ commit }, list) {
    commit('SET_TASK_LIST', list)
  },
  
  // 设置当前任务
  setCurrentTask({ commit }, task) {
    commit('SET_CURRENT_TASK', task)
  },
  
  // 设置筛选条件
  setFilters({ commit }, filters) {
    commit('SET_FILTERS', filters)
  },
  
  // 清空筛选条件
  clearFilters({ commit }) {
    commit('CLEAR_FILTERS')
  }
}

const getters = {
  taskList: state => state.taskList,
  currentTask: state => state.currentTask,
  filters: state => state.filters
}

export default {
  namespaced: true,
  state,
  mutations,
  actions,
  getters
}

