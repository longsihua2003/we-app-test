/**
 * 认证工具
 */
import { STORAGE_KEYS } from './config'

/**
 * 获取 Token
 */
export function getToken() {
  return uni.getStorageSync(STORAGE_KEYS.TOKEN) || ''
}

/**
 * 设置 Token
 */
export function setToken(token) {
  uni.setStorageSync(STORAGE_KEYS.TOKEN, token)
}

/**
 * 清除 Token
 */
export function clearToken() {
  uni.removeStorageSync(STORAGE_KEYS.TOKEN)
}

/**
 * 获取用户信息
 */
export function getUserInfo() {
  const userInfo = uni.getStorageSync(STORAGE_KEYS.USER_INFO)
  return userInfo ? JSON.parse(userInfo) : null
}

/**
 * 设置用户信息
 */
export function setUserInfo(userInfo) {
  uni.setStorageSync(STORAGE_KEYS.USER_INFO, JSON.stringify(userInfo))
}

/**
 * 清除用户信息
 */
export function clearUserInfo() {
  uni.removeStorageSync(STORAGE_KEYS.USER_INFO)
}

/**
 * 检查是否登录
 */
export function isLoggedIn() {
  return !!getToken()
}

/**
 * 微信登录
 */
export function wechatLogin() {
  return new Promise((resolve, reject) => {
    uni.login({
      provider: 'weixin',
      success: (loginRes) => {
        resolve(loginRes.code)
      },
      fail: (err) => {
        // 微信登录失败
        uni.showToast({
          title: '登录失败',
          icon: 'none'
        })
        reject(err)
      }
    })
  })
}

/**
 * 获取用户头像
 */
export function chooseAvatar() {
  return new Promise((resolve, reject) => {
    uni.chooseImage({
      count: 1,
      sizeType: ['compressed'],
      sourceType: ['album', 'camera'],
      success: (res) => {
        resolve(res.tempFilePaths[0])
      },
      fail: (err) => {
        // 选择头像失败
        reject(err)
      }
    })
  })
}

/**
 * 获取用户位置
 */
export function getLocation() {
  return new Promise((resolve, reject) => {
    uni.getLocation({
      type: 'gcj02',
      success: (res) => {
        resolve({
          latitude: res.latitude,
          longitude: res.longitude
        })
      },
      fail: (err) => {
        // 获取位置失败
        reject(err)
      }
    })
  })
}

/**
 * 检查登录状态并跳转
 */
export function checkLoginAndRedirect(redirectUrl = '/pages/auth/login') {
  if (!isLoggedIn()) {
    uni.navigateTo({
      url: redirectUrl
    })
    return false
  }
  return true
}

/**
 * 格式化用户角色显示
 */
export function formatUserRole(role) {
  const roleMap = {
    'employer': '雇主',
    'worker': '工人',
    'both': '双重角色'
  }
  return roleMap[role] || '未知'
}

