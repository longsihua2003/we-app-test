/**
 * 图片上传工具
 */
import { post } from '@/utils/request'
import { PAGE_CONFIG } from '@/utils/constants'
import { API_BASE_URL } from '@/utils/config'

/**
 * 上传单张图片
 */
export function uploadImage(filePath) {
  return new Promise((resolve, reject) => {
    // 检查文件大小 - 使用新的API
    const fileManager = uni.getFileSystemManager()
    fileManager.getFileInfo({
      filePath,
      success: (fileInfo) => {
        if (fileInfo.size > PAGE_CONFIG.MAX_UPLOAD_SIZE) {
          reject(new Error(`图片大小不能超过 ${PAGE_CONFIG.MAX_UPLOAD_SIZE / 1024 / 1024}MB`))
          return
        }
        
        // 上传文件
        uni.uploadFile({
          url: `${API_BASE_URL}/api/v1/common/upload/image/`,
          filePath,
          name: 'file',
          header: {
            'Authorization': `Bearer ${uni.getStorageSync('token')}`
          },
          success: (res) => {
            console.log('上传响应:', res)
            try {
              const data = JSON.parse(res.data)
              if (data.success) {
                resolve(data.data)
              } else {
                reject(new Error(data.message || '上传失败'))
              }
            } catch (error) {
              console.error('响应解析失败:', error, res.data)
              reject(new Error('上传响应解析失败'))
            }
          },
          fail: (error) => {
            console.error('上传失败:', error)
            reject(new Error(`上传失败: ${error.errMsg || '请检查网络连接'}`))
          }
        })
      },
      fail: (error) => {
        reject(new Error('获取文件信息失败'))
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
    
    if (filePaths.length > PAGE_CONFIG.MAX_IMAGE_COUNT) {
      reject(new Error(`最多只能上传 ${PAGE_CONFIG.MAX_IMAGE_COUNT} 张图片`))
      return
    }
    
    // 检查所有文件大小 - 使用新的API
    const checkPromises = filePaths.map(filePath => {
      return new Promise((resolveCheck, rejectCheck) => {
        const fileManager = uni.getFileSystemManager()
        fileManager.getFileInfo({
          filePath,
          success: (fileInfo) => {
            if (fileInfo.size > PAGE_CONFIG.MAX_UPLOAD_SIZE) {
              rejectCheck(new Error(`图片大小不能超过 ${PAGE_CONFIG.MAX_UPLOAD_SIZE / 1024 / 1024}MB`))
            } else {
              resolveCheck(filePath)
            }
          },
          fail: () => {
            rejectCheck(new Error('获取文件信息失败'))
          }
        })
      })
    })
    
    Promise.all(checkPromises)
      .then(() => {
        // 批量上传
        const uploadPromises = filePaths.map(filePath => uploadImage(filePath))
        Promise.all(uploadPromises)
          .then(results => {
            resolve(results)
          })
          .catch(error => {
            reject(error)
          })
      })
      .catch(error => {
        reject(error)
      })
  })
}

/**
 * 选择并上传单张图片
 */
export function chooseAndUploadImage(options = {}) {
  return new Promise((resolve, reject) => {
    const defaultOptions = {
      count: 1,
      sizeType: ['compressed'],
      sourceType: ['album', 'camera']
    }
    
    uni.chooseImage({
      ...defaultOptions,
      ...options,
      success: (res) => {
        const filePath = res.tempFilePaths[0]
        uploadImage(filePath)
          .then(result => {
            resolve(result)
          })
          .catch(error => {
            reject(error)
          })
      },
      fail: (error) => {
        reject(new Error('选择图片失败'))
      }
    })
  })
}

/**
 * 选择并批量上传图片
 */
export function chooseAndUploadImages(options = {}) {
  return new Promise((resolve, reject) => {
    const defaultOptions = {
      count: PAGE_CONFIG.MAX_IMAGE_COUNT,
      sizeType: ['compressed'],
      sourceType: ['album', 'camera']
    }
    
    uni.chooseImage({
      ...defaultOptions,
      ...options,
      success: (res) => {
        uploadImages(res.tempFilePaths)
          .then(results => {
            resolve(results)
          })
          .catch(error => {
            reject(error)
          })
      },
      fail: (error) => {
        reject(new Error('选择图片失败'))
      }
    })
  })
}

/**
 * 预览图片
 */
export function previewImage(urls, current = 0) {
  uni.previewImage({
    urls,
    current: typeof current === 'number' ? current : urls.indexOf(current)
  })
}

/**
 * 压缩图片
 */
export function compressImage(filePath, quality = 0.8) {
  return new Promise((resolve, reject) => {
    uni.compressImage({
      src: filePath,
      quality,
      success: (res) => {
        resolve(res.tempFilePath)
      },
      fail: (error) => {
        reject(new Error('图片压缩失败'))
      }
    })
  })
}

/**
 * 获取图片信息
 */
export function getImageInfo(filePath) {
  return new Promise((resolve, reject) => {
    uni.getImageInfo({
      src: filePath,
      success: (res) => {
        resolve(res)
      },
      fail: (error) => {
        reject(new Error('获取图片信息失败'))
      }
    })
  })
}

/**
 * 保存图片到相册
 */
export function saveImageToPhotosAlbum(filePath) {
  return new Promise((resolve, reject) => {
    uni.saveImageToPhotosAlbum({
      filePath,
      success: () => {
        resolve()
      },
      fail: (error) => {
        if (error.errMsg.includes('auth deny')) {
          uni.showModal({
            title: '提示',
            content: '需要授权保存图片到相册',
            success: (res) => {
              if (res.confirm) {
                uni.openSetting()
              }
            }
          })
        }
        reject(new Error('保存图片失败'))
      }
    })
  })
}
