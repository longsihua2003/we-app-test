/**
 * TabBar全局状态管理
 * 解决自定义tabBar状态同步问题
 */

// 全局tabBar状态
let globalTabBarState = {
  selected: 0,
  isSwitching: false,
  list: [
    { pagePath: 'pages/index/index', text: '首页' },
    { pagePath: 'pages/store/list', text: '门店' },
    { pagePath: 'pages/announcement/list', text: '公告' },
    { pagePath: 'pages/user/index', text: '我的' }
  ]
}

// 全局事件监听器
const tabBarListeners = []

/**
 * 更新全局tabBar状态
 * @param {Object} newState 新状态
 */
export function updateGlobalTabBarState(newState) {
  const oldState = { ...globalTabBarState }
  globalTabBarState = { ...globalTabBarState, ...newState }
  
  // 通知所有监听器
  tabBarListeners.forEach(listener => {
    try {
      listener(globalTabBarState, oldState)
    } catch (error) {
      // tabBar监听器执行失败
    }
  })
}

/**
 * 获取全局tabBar状态
 */
export function getGlobalTabBarState() {
  return { ...globalTabBarState }
}

/**
 * 添加tabBar状态监听器
 * @param {Function} listener 监听器函数
 * @returns {Function} 取消监听的函数
 */
export function addTabBarListener(listener) {
  tabBarListeners.push(listener)
  
  // 返回取消监听的函数
  return () => {
    const index = tabBarListeners.indexOf(listener)
    if (index > -1) {
      tabBarListeners.splice(index, 1)
    }
  }
}

/**
 * 根据当前页面路径更新选中状态
 */
export function updateSelectedByCurrentPage() {
  // 如果正在切换中，不更新状态
  if (globalTabBarState.isSwitching) {
    return
  }
  
  const pages = getCurrentPages()
  if (pages.length === 0) {
    return
  }
  
  const currentPage = pages[pages.length - 1]
  const route = currentPage.route
  
  // 调试日志已移除
  
  // 尝试多种路径匹配方式
  let index = -1
  
  // 方式1: 直接匹配
  index = globalTabBarState.list.findIndex(item => item.pagePath === route)
  
  // 方式2: 如果直接匹配失败，尝试去掉开头的斜杠
  if (index === -1) {
    const routeWithoutSlash = route.startsWith('/') ? route.substring(1) : route
    index = globalTabBarState.list.findIndex(item => item.pagePath === routeWithoutSlash)
  }
  
  // 方式3: 如果还是失败，尝试添加开头的斜杠
  if (index === -1) {
    const routeWithSlash = route.startsWith('/') ? route : '/' + route
    index = globalTabBarState.list.findIndex(item => item.pagePath === routeWithSlash)
  }
  
  // 匹配到的索引已移除
  
  if (index !== -1 && globalTabBarState.selected !== index) {
    // 更新tabbar选中状态
    updateGlobalTabBarState({ selected: index })
  }
}

/**
 * 切换tabBar选中状态
 * @param {number} index 要选中的索引
 */
export function switchTabBar(index) {
  // 切换tabbar到索引已移除
  
  // 立即设置切换状态，防止状态被意外更新
  updateGlobalTabBarState({ isSwitching: true })
  
  if (globalTabBarState.selected === index) {
    updateGlobalTabBarState({ isSwitching: false })
    return
  }
  
  const item = globalTabBarState.list[index]
  
  // 保存当前选中状态
  const previousSelected = globalTabBarState.selected
  
  // 先更新选中状态，确保UI立即响应
  updateGlobalTabBarState({ selected: index })
  
  // 执行跳转
  uni.switchTab({
    url: `/${item.pagePath}`,
      success: () => {
        // 页面跳转成功
      updateGlobalTabBarState({ isSwitching: false })
    },
      fail: (err) => {
        // 页面跳转失败
      // 恢复状态
      updateGlobalTabBarState({ 
        selected: previousSelected, 
        isSwitching: false 
      })
      
      // 尝试reLaunch
      uni.reLaunch({
        url: `/${item.pagePath}`,
        success: () => {
          // reLaunch成功
          updateGlobalTabBarState({ 
            selected: index, 
            isSwitching: false 
          })
        },
        fail: (err2) => {
          // reLaunch也失败
          updateGlobalTabBarState({ isSwitching: false })
          uni.showToast({
            title: '页面跳转失败',
            icon: 'none'
          })
        }
      })
    }
  })
}

/**
 * 初始化tabBar状态
 */
export function initTabBarState() {
  // 初始化tabbar状态
  // 延迟执行，确保页面已经加载完成
  setTimeout(() => {
    updateSelectedByCurrentPage()
  }, 100)
}
