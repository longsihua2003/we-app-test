/**
 * 用户相关 API
 */
import { post, get, put } from '@/utils/request'

/**
 * 微信登录
 */
export function wechatLogin(data) {
  return post('/api/v1/auth/auth/wechat/login/', data)
}

/**
 * 绑定手机号
 */
export function bindMobile(data) {
  return post('/api/v1/auth/auth/bind-mobile/', data)
}

/**
 * 获取当前用户信息
 */
export function getUserInfo() {
  return get('/api/v1/auth/users/me/')
}

/**
 * 更新用户信息
 */
export function updateUserInfo(data) {
  return put('/api/v1/auth/users/update_me/', data)
}

/**
 * 切换用户角色
 */
export function changeUserRole(role) {
  return post('/api/v1/auth/users/change_role/', { role })
}

/**
 * 创建拨号记录
 */
export function createCallLog(data) {
  return post('/api/v1/auth/call-logs/create_log/', data)
}

/**
 * 获取我的拨号记录
 */
export function getMyCallLogs(params) {
  return get('/api/v1/auth/call-logs/my/', params)
}

