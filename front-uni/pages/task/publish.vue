<template>
  <view class="task-publish-page">
    <view class="form-container">
      <view class="form-item">
        <text class="label">任务标题</text>
        <input 
          v-model="formData.title" 
          placeholder="请输入任务标题"
          maxlength="50"
        />
      </view>
      
      <view class="form-item">
        <text class="label">任务分类</text>
        <picker @change="onCategoryChange" :value="categoryIndex" :range="categories">
          <view class="picker">
            {{ categories[categoryIndex] }}
            <text class="arrow">▼</text>
          </view>
        </picker>
      </view>
      
      <view class="form-item">
        <text class="label">工种标签</text>
        <view class="skill-tags">
          <view 
            v-for="(tag, index) in availableTags" 
            :key="index"
            class="skill-tag"
            :class="{ active: formData.tags.includes(tag.code) }"
            @click="toggleTag(tag.code)"
          >
            {{ tag.name }}
          </view>
        </view>
      </view>
      
      <view class="form-item">
        <text class="label">所在城市</text>
        <picker @change="onCityChange" :value="cityIndex" :range="cities">
          <view class="picker">
            {{ cities[cityIndex] }}
            <text class="arrow">▼</text>
          </view>
        </picker>
      </view>
      
      <view class="form-item">
        <text class="label">详细地址</text>
        <input 
          v-model="formData.address" 
          placeholder="请输入详细地址"
        />
      </view>
      
      <view class="form-item">
        <text class="label">任务描述</text>
        <textarea 
          v-model="formData.description" 
          placeholder="请详细描述任务内容"
          maxlength="500"
        />
      </view>
      
      <view class="form-item">
        <text class="label">预算范围</text>
        <view class="budget-inputs">
          <input 
            v-model="formData.budgetMin" 
            placeholder="最低预算"
            type="number"
          />
          <text class="separator">-</text>
          <input 
            v-model="formData.budgetMax" 
            placeholder="最高预算"
            type="number"
          />
        </view>
      </view>
      
      <view class="form-item">
        <text class="label">联系方式</text>
        <input 
          v-model="formData.contactName" 
          placeholder="联系人姓名"
        />
        <input 
          v-model="formData.contactMobile" 
          placeholder="联系电话"
          type="number"
          style="margin-top: 20rpx;"
        />
      </view>
      
      <view class="form-item">
        <text class="label">任务图片</text>
        <view class="image-upload">
          <view 
            v-for="(image, index) in formData.images" 
            :key="index"
            class="image-item"
          >
            <image :src="image" mode="aspectFill" @click="previewImage(image)"></image>
            <text class="delete-btn" @click="deleteImage(index)">×</text>
          </view>
          <view class="add-btn" @click="chooseImage" v-if="formData.images.length < 9">
            <text>+</text>
          </view>
        </view>
      </view>
    </view>
    
    <view class="submit-btn" @click="publishTask">
      <text>发布任务</text>
    </view>
  </view>
</template>

<script>
import { publishTask } from '@/api/task'
import { chooseAndUploadImages, uploadImages } from '@/utils/upload'
import { getDictDataWithCache, getJobTagsByCategory } from '@/utils/dict'
import { checkLoginAndRedirect } from '@/utils/auth'

export default {
  data() {
    return {
      categories: ['装修类用工', '广告类用工', '家居类用工', '其他类用工'],
      categoryIndex: 0,
      cities: ['北京市', '上海市', '广州市', '深圳市', '杭州市', '南京市'],
      cityIndex: 0,
      availableTags: [],
      formData: {
        title: '',
        category: 'decoration',
        tags: [],
        city_code: '110100',
        address: '',
        description: '',
        budgetMin: '',
        budgetMax: '',
        contactName: '',
        contactMobile: '',
        images: []
      },
      uploading: false
    }
  },
  
  async onLoad() {
    // 检查登录状态
    if (!checkLoginAndRedirect()) {
      return
    }
    
    await this.loadDictData()
  },
  
  methods: {
    async loadDictData() {
      try {
        const dictData = await getDictDataWithCache()
        if (dictData) {
          // 更新城市列表
          this.cities = dictData.cities.map(city => city.name)
          
          // 更新可用标签
          this.updateAvailableTags()
        }
      } catch (error) {
        // 加载字典数据失败
      }
    },
    
    updateAvailableTags() {
      this.availableTags = getJobTagsByCategory(this.formData.category)
    },
    
    onCategoryChange(e) {
      this.categoryIndex = e.detail.value
      const codes = ['decoration', 'advertising', 'household', 'other']
      this.formData.category = codes[e.detail.value]
      
      // 更新可用标签
      this.updateAvailableTags()
      
      // 清空已选择的标签
      this.formData.tags = []
    },
    
    onCityChange(e) {
      this.cityIndex = e.detail.value
      const codes = ['110100', '310100', '440100', '440300', '330100', '320100']
      this.formData.city_code = codes[e.detail.value]
    },
    
    toggleTag(code) {
      const index = this.formData.tags.indexOf(code)
      if (index > -1) {
        this.formData.tags.splice(index, 1)
      } else {
        this.formData.tags.push(code)
      }
    },
    
    async chooseImage() {
      if (this.uploading) {
        uni.showToast({
          title: '正在上传中...',
          icon: 'none'
        })
        return
      }
      
      try {
        this.uploading = true
        const remainingCount = 9 - this.formData.images.length
        const uploadedImages = await chooseAndUploadImages({
          count: remainingCount
        })
        
        // 添加上传成功的图片URL
        this.formData.images = [...this.formData.images, ...uploadedImages.map(img => img.url)]
        
        uni.showToast({
          title: `成功上传 ${uploadedImages.length} 张图片`,
          icon: 'success'
        })
      } catch (error) {
        uni.showToast({
          title: error.message || '上传失败',
          icon: 'none'
        })
      } finally {
        this.uploading = false
      }
    },
    
    deleteImage(index) {
      this.formData.images.splice(index, 1)
    },
    
    previewImage(image) {
      uni.previewImage({
        urls: this.formData.images,
        current: image
      })
    },
    
    async publishTask() {
      if (!this.formData.title.trim()) {
        uni.showToast({
          title: '请输入任务标题',
          icon: 'none'
        })
        return
      }
      
      if (this.formData.tags.length === 0) {
        uni.showToast({
          title: '请选择工种标签',
          icon: 'none'
        })
        return
      }
      
      if (!this.formData.description.trim()) {
        uni.showToast({
          title: '请输入任务描述',
          icon: 'none'
        })
        return
      }
      
      if (!this.formData.contactName.trim()) {
        uni.showToast({
          title: '请输入联系人姓名',
          icon: 'none'
        })
        return
      }
      
      if (!this.formData.contactMobile.trim()) {
        uni.showToast({
          title: '请输入联系电话',
          icon: 'none'
        })
        return
      }
      
      // 验证手机号格式
      const mobileRegex = /^1[3-9]\d{9}$/
      if (!mobileRegex.test(this.formData.contactMobile)) {
        uni.showToast({
          title: '请输入正确的手机号',
          icon: 'none'
        })
        return
      }
      
      try {
        // 准备提交数据
        const submitData = {
          title: this.formData.title.trim(),
          category: this.formData.category,
          tags: this.formData.tags,
          city_code: this.formData.city_code,
          address: this.formData.address.trim(),
          description: this.formData.description.trim(),
          budget_min: this.formData.budgetMin ? parseInt(this.formData.budgetMin) : null,
          budget_max: this.formData.budgetMax ? parseInt(this.formData.budgetMax) : null,
          contact_name: this.formData.contactName.trim(),
          contact_mobile: this.formData.contactMobile.trim(),
          images: this.formData.images
        }
        
        console.log('提交数据:', submitData)
        const res = await publishTask(submitData)
        console.log('发布响应:', res)
        if (res.success) {
          uni.showToast({
            title: '任务发布成功',
            icon: 'success'
          })
          
          setTimeout(() => {
            uni.navigateBack()
          }, 1500)
        }
      } catch (error) {
        console.error('发布失败:', error)
        uni.showToast({
          title: error.message || '发布失败',
          icon: 'none'
        })
      }
    }
  }
}
</script>

<style lang="scss" scoped>
.task-publish-page {
  min-height: 100vh;
  background: #f8f8f8;
  padding-bottom: 120rpx;
}

.form-container {
  padding: 20rpx;
}

.form-item {
  background: #fff;
  border-radius: 8rpx;
  padding: 30rpx;
  margin-bottom: 20rpx;
  box-shadow: 0 2rpx 8rpx rgba(0, 0, 0, 0.1);
}

.label {
  font-size: 32rpx;
  color: #333;
  font-weight: bold;
  display: block;
  margin-bottom: 20rpx;
}

.picker {
  display: flex;
  align-items: center;
  justify-content: space-between;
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
  padding: 20rpx 0;
  border: none;
  border-bottom: 1rpx solid #f0f0f0;
  border-radius: 0;
  background: transparent;
  font-size: 28rpx;
  color: #333;
  
  &:focus {
    border-bottom-color: #007aff;
  }
}

textarea {
  min-height: 200rpx;
  line-height: 1.5;
  resize: none;
}

.skill-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 16rpx;
}

.skill-tag {
  display: inline-flex;
  align-items: center;
  padding: 16rpx 20rpx;
  border-radius: 8rpx;
  font-size: 24rpx;
  font-weight: 500;
  background: #f5f5f5;
  color: #666;
  margin-bottom: 16rpx;
  
  &.active {
    background: rgba(0, 122, 255, 0.1);
    color: #007aff;
  }
}

.budget-inputs {
  display: flex;
  align-items: center;
  justify-content: space-between;
  
  input {
    flex: 1;
    margin-right: 20rpx;
    text-align: center;
  }
  
  .separator {
    font-size: 28rpx;
    color: #999;
    margin: 0 20rpx;
    font-weight: 500;
  }
}

.image-upload {
  display: flex;
  flex-wrap: wrap;
  gap: 16rpx;
}

.image-item {
  position: relative;
  width: 160rpx;
  height: 160rpx;
  
  image {
    width: 100%;
    height: 100%;
    border-radius: 8rpx;
    object-fit: cover;
  }
  
  .delete-btn {
    position: absolute;
    top: -8rpx;
    right: -8rpx;
    width: 40rpx;
    height: 40rpx;
    background: #f56c6c;
    color: #fff;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 24rpx;
    font-weight: 600;
    box-shadow: 0 2rpx 8rpx rgba(0, 0, 0, 0.1);
  }
}

.add-btn {
  width: 160rpx;
  height: 160rpx;
  border: 2rpx dashed #d9d9d9;
  border-radius: 8rpx;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 60rpx;
  color: #999;
  
  &:active {
    border-color: #007aff;
    color: #007aff;
  }
}

.submit-btn {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  background: #fff;
  padding: 20rpx;
  box-shadow: 0 -2rpx 8rpx rgba(0, 0, 0, 0.1);
  
  text {
    display: block;
    width: 100%;
    height: 80rpx;
    background: #007aff;
    color: #fff;
    font-size: 36rpx;
    font-weight: 600;
    text-align: center;
    line-height: 80rpx;
    border-radius: 24rpx;
  }
}
</style>
