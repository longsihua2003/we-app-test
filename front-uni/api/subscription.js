/**
 * 订阅相关 API
 */
import { get, post, put, del } from '@/utils/request'

/**
 * 获取我的订阅设置
 */
export function getMySubscription() {
  return get('/api/v1/subscriptions/my/')
}

/**
 * 更新我的订阅设置
 */
export function updateMySubscription(data) {
  return put('/api/v1/subscriptions/my/', data)
}

/**
 * 创建订阅
 */
export function createSubscription(data) {
  return post('/api/v1/subscriptions/', data)
}

/**
 * 获取订阅列表
 */
export function getSubscriptions(params) {
  return get('/api/v1/subscriptions/', params)
}

/**
 * 删除订阅
 */
export function deleteSubscription(id) {
  return del(`/api/v1/subscriptions/${id}/`)
}

/**
 * 测试推送
 */
export function testPush(data) {
  return post('/api/v1/subscriptions/test-push/', data)
}