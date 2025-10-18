/**
 * 配置文件
 */

// API 基础地址
export const API_BASE_URL = process.env.NODE_ENV === 'development'
  ? 'http://localhost:8000'  // 开发环境使用HTTP
  : 'https://api.bangbangpeng.com'

// 超时时间
export const TIMEOUT = 30000

// 存储键名
export const STORAGE_KEYS = {
  TOKEN: 'token',
  USER_INFO: 'userInfo',
  CITY_CODE: 'cityCode'
}

