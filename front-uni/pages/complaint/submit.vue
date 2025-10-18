<template>
  <view class="complaint-submit-page">
    <view class="form-container">
      <view class="form-item">
        <text class="label">投诉对象类型</text>
        <picker @change="onTargetTypeChange" :value="targetTypeIndex" :range="targetTypes">
          <view class="picker">
            {{ targetTypes[targetTypeIndex] }}
            <text class="arrow">▼</text>
          </view>
        </picker>
      </view>
      
      <view class="form-item">
        <text class="label">投诉对象ID</text>
        <input 
          v-model="formData.targetId" 
          placeholder="请输入投诉对象的ID"
          type="number"
        />
      </view>
      
      <view class="form-item">
        <text class="label">投诉原因</text>
        <textarea 
          v-model="formData.reason" 
          placeholder="请详细描述投诉原因"
          maxlength="500"
        />
      </view>
      
      <view class="form-item">
        <text class="label">证据图片</text>
        <view class="image-upload">
          <view 
            v-for="(image, index) in formData.evidenceUrls" 
            :key="index"
            class="image-item"
          >
            <image :src="image" mode="aspectFill" @click="previewImage(image)"></image>
            <text class="delete-btn" @click="deleteImage(index)">×</text>
          </view>
          <view class="add-btn" @click="chooseImage" v-if="formData.evidenceUrls.length < 9">
            <text>+</text>
          </view>
        </view>
      </view>
    </view>
    
    <view class="submit-btn" @click="submitComplaint">
      <text>提交投诉</text>
    </view>
  </view>
</template>

<script>
import { submitComplaint } from '@/api/complaint'

export default {
  data() {
    return {
      targetTypes: ['任务', '门店', '用户'],
      targetTypeIndex: 0,
      formData: {
        target_type: 'task',
        target_id: '',
        reason: '',
        evidence_urls: []
      }
    }
  },
  
  methods: {
    onTargetTypeChange(e) {
      this.targetTypeIndex = e.detail.value
      const types = ['task', 'store', 'user']
      this.formData.target_type = types[e.detail.value]
    },
    
    chooseImage() {
      uni.chooseImage({
        count: 9 - this.formData.evidence_urls.length,
        success: (res) => {
          // TODO: 上传图片到服务器
          this.formData.evidence_urls = [...this.formData.evidence_urls, ...res.tempFilePaths]
        }
      })
    },
    
    deleteImage(index) {
      this.formData.evidence_urls.splice(index, 1)
    },
    
    previewImage(image) {
      uni.previewImage({
        urls: this.formData.evidence_urls,
        current: image
      })
    },
    
    async submitComplaint() {
      if (!this.formData.target_id) {
        uni.showToast({
          title: '请输入投诉对象ID',
          icon: 'none'
        })
        return
      }
      
      if (!this.formData.reason) {
        uni.showToast({
          title: '请输入投诉原因',
          icon: 'none'
        })
        return
      }
      
      try {
        const res = await submitComplaint(this.formData)
        if (res.success) {
          uni.showToast({
            title: '投诉提交成功',
            icon: 'success'
          })
          
          setTimeout(() => {
            uni.navigateBack()
          }, 1500)
        }
      } catch (error) {
        uni.showToast({
          title: '提交失败',
          icon: 'none'
        })
      }
    }
  }
}
</script>

<style lang="scss" scoped>
.complaint-submit-page {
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
}

.submit-btn {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  background: #fff;
  padding: 20rpx;
  box-shadow: 0 -2rpx 12rpx rgba(0, 0, 0, 0.08);
  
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
  }
}
</style>

