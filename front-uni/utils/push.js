/**
 * 推送通知工具
 */
import { getMySubscription } from '@/api/subscription'

/**
 * 请求通知权限
 */
export function requestNotificationPermission() {
  return new Promise((resolve, reject) => {
    uni.requestSubscribeMessage({
      tmplIds: ['订阅消息模板ID'],
      success: (res) => {
        // 订阅消息成功
        resolve(res)
      },
      fail: (error) => {
        // 订阅消息失败
        reject(error)
      }
    })
  })
}

/**
 * 检查通知权限
 */
export function checkNotificationPermission() {
  return new Promise((resolve, reject) => {
    uni.getSetting({
      success: (res) => {
        const authSetting = res.authSetting
        if (authSetting['scope.notify'] === true) {
          resolve(true)
        } else if (authSetting['scope.notify'] === false) {
          resolve(false)
        } else {
          // 未询问过权限
          resolve(null)
        }
      },
      fail: (error) => {
        reject(error)
      }
    })
  })
}

/**
 * 打开设置页面
 */
export function openSetting() {
  return new Promise((resolve, reject) => {
    uni.openSetting({
      success: (res) => {
        resolve(res)
      },
      fail: (error) => {
        reject(error)
      }
    })
  })
}

/**
 * 显示通知权限引导
 */
export function showNotificationGuide() {
  return new Promise((resolve, reject) => {
    uni.showModal({
      title: '开启通知权限',
      content: '为了及时接收新任务通知，请允许我们发送通知消息',
      confirmText: '去设置',
      cancelText: '暂不开启',
      success: (res) => {
        if (res.confirm) {
          openSetting().then(resolve).catch(reject)
        } else {
          reject(new Error('用户拒绝开启通知'))
        }
      },
      fail: reject
    })
  })
}

/**
 * 初始化推送通知
 */
export async function initPushNotification() {
  try {
    // 检查通知权限
    const hasPermission = await checkNotificationPermission()
    
    if (hasPermission === null) {
      // 未询问过权限，请求权限
      await requestNotificationPermission()
    } else if (hasPermission === false) {
      // 权限被拒绝，显示引导
      await showNotificationGuide()
    }
    
    // 获取订阅设置
    const subscription = await getMySubscription()
    if (subscription.success && subscription.data && subscription.data.enabled) {
      // 推送通知已启用
    }
    
    return true
  } catch (error) {
    // 初始化推送通知失败
    return false
  }
}

/**
 * 处理推送消息
 */
export function handlePushMessage(message) {
  try {
    const data = JSON.parse(message.data || '{}')
    
    switch (data.type) {
      case 'new_task':
        // 新任务通知
        uni.showToast({
          title: `新任务：${data.title}`,
          icon: 'none',
          duration: 3000
        })
        break
        
      case 'task_taken':
        // 任务被接单通知
        uni.showToast({
          title: `您的任务已被接单`,
          icon: 'none',
          duration: 3000
        })
        break
        
      case 'task_completed':
        // 任务完成通知
        uni.showToast({
          title: `任务已完成`,
          icon: 'none',
          duration: 3000
        })
        break
        
      default:
        // 未知推送消息类型
    }
  } catch (error) {
    // 处理推送消息失败
  }
}

/**
 * 设置本地通知
 */
export function setLocalNotification(options) {
  return new Promise((resolve, reject) => {
    uni.setStorageSync('local_notification', {
      title: options.title,
      content: options.content,
      time: Date.now() + (options.delay || 0)
    })
    
    resolve()
  })
}

/**
 * 清除本地通知
 */
export function clearLocalNotification() {
  uni.removeStorageSync('local_notification')
}

/**
 * 检查本地通知
 */
export function checkLocalNotification() {
  const notification = uni.getStorageSync('local_notification')
  if (notification && notification.time <= Date.now()) {
    uni.showToast({
      title: notification.title,
      content: notification.content,
      icon: 'none',
      duration: 3000
    })
    
    clearLocalNotification()
    return true
  }
  return false
}
