/**
 * 公共数据字典 API
 */
import { get } from '@/utils/request'

/**
 * 获取数据字典
 */
export function getDictData() {
  return get('/api/v1/common/dict/')
}

/**
 * 获取城市列表
 */
export function getCities(params) {
  return get('/api/v1/common/cities/', params)
}

/**
 * 获取分类列表
 */
export function getCategories() {
  return get('/api/v1/common/categories/')
}

/**
 * 获取工种标签列表
 */
export function getJobTags(params) {
  return get('/api/v1/common/job-tags/', params)
}

/**
 * 上传单张图片
 */
export function uploadImage(filePath) {
  return new Promise((resolve, reject) => {
    uni.uploadFile({
      url: '/api/v1/common/upload/image/',
      filePath,
      name: 'file',
      header: {
        'Authorization': `Bearer ${uni.getStorageSync('token')}`
      },
      success: (res) => {
        try {
          const data = JSON.parse(res.data)
          if (data.success) {
            resolve(data.data)
          } else {
            reject(new Error(data.message || '上传失败'))
          }
        } catch (error) {
          reject(new Error('上传响应解析失败'))
        }
      },
      fail: (error) => {
        reject(new Error('上传失败，请检查网络连接'))
      }
    })
  })
}

/**
 * 批量上传图片
 */
export function uploadImages(filePaths) {
  return new Promise((resolve, reject) => {
    if (!filePaths || filePaths.length === 0) {
      reject(new Error('请选择要上传的图片'))
      return
    }
    
    const uploadPromises = filePaths.map(filePath => uploadImage(filePath))
    Promise.all(uploadPromises)
      .then(results => {
        resolve(results)
      })
      .catch(error => {
        reject(error)
      })
  })
}