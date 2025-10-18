/**
 * 门店相关 API
 */
import { get, post, put } from '@/utils/request'

/**
 * 获取门店列表
 */
export function getStoreList(params) {
  return get('/api/v1/stores/', params)
}

/**
 * 获取门店详情
 */
export function getStoreDetail(id) {
  return get(`/api/v1/stores/${id}/`)
}

/**
 * 提交门店认证
 */
export function submitStoreCertification(data) {
  return post('/api/v1/stores/', data)
}

/**
 * 更新门店信息
 */
export function updateStore(id, data) {
  return put(`/api/v1/stores/${id}/`, data)
}

/**
 * 获取我的门店信息
 */
export function getMyStore() {
  return get('/api/v1/stores/my/')
}

