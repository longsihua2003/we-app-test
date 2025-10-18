/**
 * 公告相关 API
 */
import { get } from '@/utils/request'

/**
 * 获取公告列表
 */
export function getAnnouncementList(params) {
  return get('/api/v1/announcements/', params)
}

/**
 * 获取公告详情
 */
export function getAnnouncementDetail(id) {
  return get(`/api/v1/announcements/${id}/`)
}

