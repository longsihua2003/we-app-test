/**
 * 本地存储工具
 */

/**
 * 设置存储
 */
export function setStorage(key, value) {
  try {
    uni.setStorageSync(key, JSON.stringify(value))
    return true
  } catch (e) {
    // 设置存储失败
    return false
  }
}

/**
 * 获取存储
 */
export function getStorage(key, defaultValue = null) {
  try {
    const value = uni.getStorageSync(key)
    return value ? JSON.parse(value) : defaultValue
  } catch (e) {
    // 获取存储失败
    return defaultValue
  }
}

/**
 * 移除存储
 */
export function removeStorage(key) {
  try {
    uni.removeStorageSync(key)
    return true
  } catch (e) {
    // 移除存储失败
    return false
  }
}

/**
 * 清空存储
 */
export function clearStorage() {
  try {
    uni.clearStorageSync()
    return true
  } catch (e) {
    // 清空存储失败
    return false
  }
}

