/**
 * 任务相关 API
 */
import { get, post } from '@/utils/request'

/**
 * 获取任务列表
 */
export function getTaskList(params) {
  return get('/api/v1/tasks/', params)
}

/**
 * 获取任务详情
 */
export function getTaskDetail(id) {
  return get(`/api/v1/tasks/${id}/`)
}

/**
 * 发布任务
 */
export function publishTask(data) {
  return post('/api/v1/tasks/', data)
}

/**
 * 接单
 */
export function takeTask(id) {
  return post(`/api/v1/tasks/${id}/take/`)
}

/**
 * 我发布的任务
 */
export function getMyPublishedTasks(params) {
  return get('/api/v1/tasks/my_published/', params)
}

/**
 * 我接的任务
 */
export function getMyTakenTasks(params) {
  return get('/api/v1/tasks/my_taken/', params)
}

