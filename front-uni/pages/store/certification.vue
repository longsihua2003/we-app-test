<template>
  <view class="store-certification-page">
    <view class="form-container">
      <view class="form-item">
        <text class="label">门店/师傅名称 <text class="required">*</text></text>
        <input 
          v-model="formData.name" 
          placeholder="请输入门店或师傅名称"
          maxlength="50"
        />
      </view>
      
      <view class="form-item">
        <text class="label">所在城市 <text class="required">*</text></text>
        <city-picker 
          :value="formData.city_code" 
          placeholder="请选择城市"
          @change="onCityChange"
        />
      </view>
      
      <view class="form-item">
        <text class="label">技能标签 <text class="required">*</text></text>
        <view class="skill-categories">
          <view 
            v-for="category in skillCategories" 
            :key="category.code"
            class="skill-category"
          >
            <view class="category-title">{{ category.name }}</view>
            <view class="skill-tags">
              <view 
                v-for="skill in category.skills" 
                :key="skill.code"
                class="skill-tag"
                :class="{ active: formData.skills.includes(skill.code) }"
                @click="toggleSkill(skill.code)"
              >
                {{ skill.name }}
              </view>
            </view>
          </view>
        </view>
        <text class="tip">请至少选择一个技能</text>
      </view>
      
      <view class="form-item">
        <text class="label">简介</text>
        <textarea 
          v-model="formData.intro" 
          placeholder="请简单介绍一下您的服务（可选）"
          maxlength="200"
        />
        <text class="char-count">{{ formData.intro.length }}/200</text>
      </view>
      
      <view class="form-item">
        <text class="label">联系电话 <text class="required">*</text></text>
        <input 
          v-model="formData.contact_mobile" 
          placeholder="请输入11位手机号码"
          type="number"
          maxlength="11"
        />
      </view>
      
      <view class="form-item">
        <text class="label">微信号</text>
        <input 
          v-model="formData.contact_wechat" 
          placeholder="请输入微信号（可选）"
          maxlength="30"
        />
      </view>
      
      <view class="form-item">
        <text class="label">认证图片 <text class="required">*</text></text>
        <view class="image-upload">
          <view 
            v-for="(image, index) in formData.cert_images" 
            :key="index"
            class="image-item"
          >
            <image :src="image.url || image" mode="aspectFill" @click="previewImage(image.url || image)"></image>
            <text class="delete-btn" @click="deleteImage(index)">×</text>
            <view v-if="image.uploading" class="uploading-overlay">
              <text class="uploading-text">上传中...</text>
            </view>
          </view>
          <view class="add-btn" @click="chooseImage" v-if="formData.cert_images.length < 6 && !uploading">
            <text>+</text>
          </view>
          <view v-if="uploading" class="uploading-btn">
            <text>上传中...</text>
          </view>
        </view>
        <text class="tip">请上传营业执照、身份证等认证材料（最多6张）</text>
      </view>
    </view>
    
    <view class="submit-btn" @click="submitCertification" :class="{ disabled: submitting }">
      <text v-if="!submitting">提交认证</text>
      <text v-else>提交中...</text>
    </view>
  </view>
</template>

<script>
import { submitStoreCertification } from '@/api/store'
import { uploadImages } from '@/utils/upload'
import { getDictDataWithCache } from '@/utils/dict'
import CityPicker from '@/components/CityPicker.vue'

export default {
  components: {
    CityPicker
  },
  data() {
    return {
      skillCategories: [],
      dictData: null,
      formData: {
        name: '',
        city_code: '',
        skills: [],
        intro: '',
        contact_mobile: '',
        contact_wechat: '',
        cert_images: []
      },
      uploading: false,
      submitting: false
    }
  },
  
  async mounted() {
    await this.loadDictData()
  },
  
  methods: {
    async loadDictData() {
      try {
        this.dictData = await getDictDataWithCache()
        if (this.dictData && this.dictData.categories) {
          // 转换数据格式以匹配组件需求
          this.skillCategories = this.dictData.categories.map(category => ({
            code: category.code,
            name: category.name,
            skills: category.tags || []
          }))
        }
      } catch (error) {
        // 使用默认数据作为备用
        this.skillCategories = [
          {
            code: 'decoration',
            name: '装修类',
            skills: [
              { code: 'painting', name: '油漆工' },
              { code: 'tiling', name: '瓦工' },
              { code: 'carpentry', name: '木工' },
              { code: 'plumbing', name: '水电工' },
              { code: 'flooring', name: '地板工' },
              { code: 'ceiling', name: '吊顶工' }
            ]
          },
          {
            code: 'advertising',
            name: '广告类',
            skills: [
              { code: 'lightsign', name: '发光字安装' },
              { code: 'lightbox', name: '灯箱安装' },
              { code: 'banner', name: '横幅安装' },
              { code: 'poster', name: '海报张贴' },
              { code: 'signboard', name: '招牌制作' },
              { code: 'neon', name: '霓虹灯安装' }
            ]
          },
          {
            code: 'household',
            name: '家居类',
            skills: [
              { code: 'cleaning', name: '保洁' },
              { code: 'moving', name: '搬家' },
              { code: 'repair', name: '维修' },
              { code: 'assembly', name: '组装' },
              { code: 'delivery', name: '配送' },
              { code: 'gardening', name: '园艺' }
            ]
          },
          {
            code: 'other',
            name: '其他类',
            skills: [
              { code: 'security', name: '安保' },
              { code: 'catering', name: '餐饮' },
              { code: 'logistics', name: '物流' },
              { code: 'sales', name: '销售' },
              { code: 'service', name: '服务' },
              { code: 'temporary', name: '临时工' }
            ]
          }
        ]
      }
    },
    
    onCityChange(city) {
      this.formData.city_code = city.code
    },
    
    toggleSkill(code) {
      const index = this.formData.skills.indexOf(code)
      if (index > -1) {
        this.formData.skills.splice(index, 1)
      } else {
        this.formData.skills.push(code)
      }
    },
    
    async chooseImage() {
      if (this.uploading) return
      
      const remainingCount = 6 - this.formData.cert_images.length
      if (remainingCount <= 0) {
        uni.showToast({
          title: '最多只能上传6张图片',
          icon: 'none'
        })
        return
      }
      
      try {
        uni.chooseImage({
          count: remainingCount,
          sizeType: ['compressed'],
          sourceType: ['album', 'camera'],
          success: async (res) => {
            this.uploading = true
            
            // 添加占位符
            const placeholders = res.tempFilePaths.map(path => ({
              url: path,
              uploading: true
            }))
            this.formData.cert_images = [...this.formData.cert_images, ...placeholders]
            
            try {
              // 上传图片
              const uploadResults = await uploadImages(res.tempFilePaths)
              
              // 更新图片数据
              const startIndex = this.formData.cert_images.length - placeholders.length
              uploadResults.forEach((result, index) => {
                this.formData.cert_images[startIndex + index] = {
                  url: result.url,
                  uploading: false
                }
              })
              
              uni.showToast({
                title: `成功上传${uploadResults.length}张图片`,
                icon: 'success'
              })
            } catch (error) {
              uni.showToast({
                title: error.message || '图片上传失败',
                icon: 'none'
              })
              
              // 移除失败的占位符
              this.formData.cert_images = this.formData.cert_images.filter(img => !img.uploading)
            } finally {
              this.uploading = false
            }
          },
          fail: (error) => {
            uni.showToast({
              title: '选择图片失败',
              icon: 'none'
            })
          }
        })
      } catch (error) {
        uni.showToast({
          title: '选择图片失败',
          icon: 'none'
        })
      }
    },
    
    deleteImage(index) {
      this.formData.cert_images.splice(index, 1)
    },
    
    previewImage(imageUrl) {
      const urls = this.formData.cert_images
        .filter(img => !img.uploading)
        .map(img => img.url || img)
      
      uni.previewImage({
        urls,
        current: imageUrl
      })
    },
    
    // 验证手机号格式
    validateMobile(mobile) {
      const mobileRegex = /^1[3-9]\d{9}$/
      return mobileRegex.test(mobile)
    },
    
    // 验证微信号格式
    validateWechat(wechat) {
      if (!wechat) return true // 微信号是可选的
      const wechatRegex = /^[a-zA-Z0-9_-]{6,20}$/
      return wechatRegex.test(wechat)
    },
    
    // 表单验证
    validateForm() {
      if (!this.formData.name.trim()) {
        uni.showToast({
          title: '请输入门店/师傅名称',
          icon: 'none'
        })
        return false
      }
      
      if (this.formData.name.trim().length < 2) {
        uni.showToast({
          title: '门店/师傅名称至少2个字符',
          icon: 'none'
        })
        return false
      }
      
      if (this.formData.skills.length === 0) {
        uni.showToast({
          title: '请至少选择一个技能标签',
          icon: 'none'
        })
        return false
      }
      
      if (!this.formData.contact_mobile.trim()) {
        uni.showToast({
          title: '请输入联系电话',
          icon: 'none'
        })
        return false
      }
      
      if (!this.validateMobile(this.formData.contact_mobile)) {
        uni.showToast({
          title: '请输入正确的手机号码',
          icon: 'none'
        })
        return false
      }
      
      if (this.formData.contact_wechat && !this.validateWechat(this.formData.contact_wechat)) {
        uni.showToast({
          title: '微信号格式不正确（6-20位字母数字下划线）',
          icon: 'none'
        })
        return false
      }
      
      const uploadedImages = this.formData.cert_images.filter(img => !img.uploading)
      if (uploadedImages.length === 0) {
        uni.showToast({
          title: '请至少上传一张认证图片',
          icon: 'none'
        })
        return false
      }
      
      return true
    },
    
    async submitCertification() {
      if (this.submitting) return
      
      // 表单验证
      if (!this.validateForm()) {
        return
      }
      
      // 检查是否有正在上传的图片
      const uploadingImages = this.formData.cert_images.filter(img => img.uploading)
      if (uploadingImages.length > 0) {
        uni.showToast({
          title: '请等待图片上传完成',
          icon: 'none'
        })
        return
      }
      
      this.submitting = true
      
      try {
        // 准备提交数据
        const submitData = {
          ...this.formData,
          cert_images: this.formData.cert_images
            .filter(img => !img.uploading)
            .map(img => img.url || img)
        }
        
        const res = await submitStoreCertification(submitData)
        if (res.success) {
          uni.showToast({
            title: '认证申请已提交，请等待审核',
            icon: 'success'
          })
          
          setTimeout(() => {
            uni.navigateBack()
          }, 1500)
        } else {
          uni.showToast({
            title: res.message || '提交失败',
            icon: 'none'
          })
        }
      } catch (error) {
        uni.showToast({
          title: error.message || '提交失败，请重试',
          icon: 'none'
        })
      } finally {
        this.submitting = false
      }
    }
  }
}
</script>

<style lang="scss" scoped>
.store-certification-page {
  min-height: 100vh;
  background: #f8f8f8;
  padding-bottom: 120rpx;
}

.form-container {
  padding: 20rpx;
}

.form-item {
  background: #fff;
  border-radius: 16rpx;
  padding: 30rpx;
  margin-bottom: 20rpx;
  box-shadow: 0 2rpx 12rpx rgba(0, 0, 0, 0.08);
}

.label {
  font-size: 30rpx;
  color: #333;
  font-weight: bold;
  display: block;
  margin-bottom: 20rpx;
  
  .required {
    color: #f56c6c;
    margin-left: 4rpx;
  }
}

.picker {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20rpx 0;
  font-size: 28rpx;
  color: #333;
  
  .arrow {
    color: #999;
    font-size: 24rpx;
  }
}

input, textarea {
  width: 100%;
  font-size: 28rpx;
  color: #333;
  padding: 20rpx 0;
  border: none;
  outline: none;
}

textarea {
  min-height: 200rpx;
  line-height: 1.6;
}

.char-count {
  font-size: 24rpx;
  color: #999;
  text-align: right;
  margin-top: 10rpx;
}

.skill-categories {
  display: flex;
  flex-direction: column;
  gap: 30rpx;
}

.skill-category {
  .category-title {
    font-size: 28rpx;
    color: #666;
    font-weight: bold;
    margin-bottom: 20rpx;
    padding-bottom: 10rpx;
    border-bottom: 1rpx solid #f0f0f0;
  }
  
  .skill-tags {
    display: flex;
    flex-wrap: wrap;
    gap: 15rpx;
  }
}

.skill-tag {
  padding: 12rpx 24rpx;
  background: #f5f5f5;
  border-radius: 8rpx;
  font-size: 28rpx;
  color: #666;
  transition: all 0.3s;
  
  &.active {
    background: #e6f7ff;
    color: #1890ff;
    border: 1rpx solid #1890ff;
  }
  
  &:active {
    transform: scale(0.95);
  }
}

.image-upload {
  display: flex;
  flex-wrap: wrap;
}

.image-item {
  position: relative;
  width: 160rpx;
  height: 160rpx;
  margin-right: 20rpx;
  margin-bottom: 20rpx;
  
  image {
    width: 100%;
    height: 100%;
    border-radius: 8rpx;
  }
  
  .delete-btn {
    position: absolute;
    top: -10rpx;
    right: -10rpx;
    width: 40rpx;
    height: 40rpx;
    background: #f56c6c;
    color: #fff;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 24rpx;
  }
  
  .uploading-overlay {
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: rgba(0, 0, 0, 0.6);
    border-radius: 8rpx;
    display: flex;
    align-items: center;
    justify-content: center;
    
    .uploading-text {
      color: #fff;
      font-size: 24rpx;
    }
  }
}

.add-btn {
  width: 160rpx;
  height: 160rpx;
  border: 2rpx dashed #ccc;
  border-radius: 8rpx;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 60rpx;
  color: #ccc;
  transition: all 0.3s;
  
  &:active {
    border-color: #1890ff;
    color: #1890ff;
  }
}

.uploading-btn {
  width: 160rpx;
  height: 160rpx;
  border: 2rpx dashed #1890ff;
  border-radius: 8rpx;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24rpx;
  color: #1890ff;
  background: rgba(24, 144, 255, 0.1);
}

.tip {
  font-size: 24rpx;
  color: #999;
  margin-top: 20rpx;
}

.submit-btn {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  background: #fff;
  padding: 20rpx;
  box-shadow: 0 -2rpx 12rpx rgba(0, 0, 0, 0.08);
  
  &.disabled {
    opacity: 0.6;
  }
  
  text {
    display: block;
    width: 100%;
    height: 80rpx;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: #fff;
    font-size: 32rpx;
    font-weight: bold;
    text-align: center;
    line-height: 80rpx;
    border-radius: 40rpx;
    transition: all 0.3s;
  }
  
  &:not(.disabled):active text {
    transform: scale(0.98);
  }
}
</style>

