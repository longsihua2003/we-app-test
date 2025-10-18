/**
 * 投诉相关 API
 */
import { get, post } from '@/utils/request'

/**
 * 提交投诉
 */
export function submitComplaint(data) {
  return post('/api/v1/complaints/', data)
}

/**
 * 获取我的投诉列表
 */
export function getMyComplaints(params) {
  return get('/api/v1/complaints/my/', params)
}

