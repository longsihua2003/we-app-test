<template>
  <view class="subscription-page">
    <view class="page-header">
      <text class="page-title">来活提醒</text>
      <text class="page-desc">设置您感兴趣的工种和地区，有新任务时会及时通知您</text>
    </view>
    
    <view class="subscription-form">
      <!-- 订阅设置 -->
      <view class="form-section">
        <view class="section-title">订阅设置</view>
        
        <view class="form-item">
          <view class="item-label">
            <text>开启提醒</text>
            <text class="item-desc">接收新任务推送通知</text>
          </view>
          <switch 
            :checked="subscriptionData.enabled" 
            @change="onEnabledChange"
            color="#1890ff"
          />
        </view>
        
        <view class="form-item">
          <view class="item-label">
            <text>提醒频率</text>
            <text class="item-desc">选择接收通知的频率</text>
          </view>
          <picker 
            @change="onFrequencyChange" 
            :value="frequencyIndex" 
            :range="frequencyOptions"
          >
            <view class="picker">
              {{ frequencyOptions[frequencyIndex] }}
              <text class="arrow">▼</text>
            </view>
          </picker>
        </view>
      </view>
      
      <!-- 工种订阅 -->
      <view class="form-section">
        <view class="section-title">订阅工种</view>
        <view class="section-desc">选择您感兴趣的工种，有新任务时会通知您</view>
        
        <view class="category-tabs">
          <view 
            v-for="category in categories" 
            :key="category.code"
            class="tab-item"
            :class="{ active: selectedCategory === category.code }"
            @click="selectCategory(category.code)"
          >
            <text>{{ category.name }}</text>
          </view>
        </view>
        
        <view class="tag-list" v-if="availableTags.length > 0">
          <view 
            v-for="tag in availableTags" 
            :key="tag.code"
            class="tag-item"
            :class="{ active: subscriptionData.tags.includes(tag.code) }"
            @click="toggleTag(tag.code)"
          >
            <text>{{ tag.name }}</text>
          </view>
        </view>
      </view>
      
      <!-- 地区订阅 -->
      <view class="form-section">
        <view class="section-title">订阅地区</view>
        <view class="section-desc">选择您希望接收任务通知的地区</view>
        
        <view class="city-list">
          <view 
            v-for="city in hotCities" 
            :key="city.code"
            class="city-item"
            :class="{ active: subscriptionData.cities.includes(city.code) }"
            @click="toggleCity(city.code)"
          >
            <text>{{ city.name }}</text>
          </view>
        </view>
      </view>
      
      <!-- 预算范围 -->
      <view class="form-section">
        <view class="section-title">预算范围</view>
        <view class="section-desc">只接收符合预算范围的任务通知</view>
        
        <view class="budget-list">
          <view 
            v-for="budget in budgetRanges" 
            :key="budget.value"
            class="budget-item"
            :class="{ active: subscriptionData.budget_range === budget.value }"
            @click="selectBudget(budget.value)"
          >
            <text>{{ budget.label }}</text>
          </view>
        </view>
      </view>
    </view>
    
    <view class="save-btn" @click="saveSubscription">
      <text>保存设置</text>
    </view>
  </view>
</template>

<script>
import { getDictDataWithCache, getJobTagsByCategory, getHotCities } from '@/utils/dict'
import { post, put, get } from '@/utils/request'

export default {
  data() {
    return {
      categories: [],
      hotCities: [],
      availableTags: [],
      selectedCategory: '',
      frequencyIndex: 0,
      frequencyOptions: ['实时通知', '每小时', '每天'],
      budgetRanges: [
        { value: '', label: '不限' },
        { value: '0-100', label: '100元以下' },
        { value: '100-500', label: '100-500元' },
        { value: '500-1000', label: '500-1000元' },
        { value: '1000-5000', label: '1000-5000元' },
        { value: '5000+', label: '5000元以上' }
      ],
      subscriptionData: {
        enabled: true,
        frequency: 'realtime',
        tags: [],
        cities: [],
        budget_range: ''
      },
      dictData: null,
      loading: false
    }
  },
  
  async onLoad() {
    await this.loadDictData()
    await this.loadSubscription()
  },
  
  methods: {
    async loadDictData() {
      try {
        this.dictData = await getDictDataWithCache()
        if (this.dictData) {
          this.categories = this.dictData.categories
          this.hotCities = getHotCities(this.dictData)
          
          if (this.categories.length > 0) {
            this.selectedCategory = this.categories[0].code
            this.updateAvailableTags()
          }
        }
      } catch (error) {
        // 加载字典数据失败
      }
    },
    
    async loadSubscription() {
      try {
        const res = await get('/api/v1/subscriptions/my/')
        if (res.success && res.data) {
          this.subscriptionData = {
            enabled: res.data.enabled,
            frequency: res.data.frequency || 'realtime',
            tags: res.data.tags || [],
            cities: res.data.cities || [],
            budget_range: res.data.budget_range || ''
          }
          
          // 设置频率索引
          const frequencyMap = { 'realtime': 0, 'hourly': 1, 'daily': 2 }
          this.frequencyIndex = frequencyMap[this.subscriptionData.frequency] || 0
        }
      } catch (error) {
        // 加载订阅设置失败
      }
    },
    
    updateAvailableTags() {
      if (this.selectedCategory && this.dictData) {
        this.availableTags = getJobTagsByCategory(this.selectedCategory, this.dictData)
      } else {
        this.availableTags = []
      }
    },
    
    selectCategory(categoryCode) {
      this.selectedCategory = categoryCode
      this.updateAvailableTags()
    },
    
    toggleTag(tagCode) {
      const index = this.subscriptionData.tags.indexOf(tagCode)
      if (index > -1) {
        this.subscriptionData.tags.splice(index, 1)
      } else {
        this.subscriptionData.tags.push(tagCode)
      }
    },
    
    toggleCity(cityCode) {
      const index = this.subscriptionData.cities.indexOf(cityCode)
      if (index > -1) {
        this.subscriptionData.cities.splice(index, 1)
      } else {
        this.subscriptionData.cities.push(cityCode)
      }
    },
    
    selectBudget(budgetValue) {
      this.subscriptionData.budget_range = this.subscriptionData.budget_range === budgetValue ? '' : budgetValue
    },
    
    onEnabledChange(e) {
      this.subscriptionData.enabled = e.detail.value
    },
    
    onFrequencyChange(e) {
      this.frequencyIndex = e.detail.value
      const frequencyMap = ['realtime', 'hourly', 'daily']
      this.subscriptionData.frequency = frequencyMap[e.detail.value]
    },
    
    async saveSubscription() {
      if (this.loading) return
      
      this.loading = true
      try {
        const res = await put('/api/v1/subscriptions/my/', this.subscriptionData)
        if (res.success) {
          uni.showToast({
            title: '保存成功',
            icon: 'success'
          })
          
          // 如果开启了订阅，请求通知权限
          if (this.subscriptionData.enabled) {
            this.requestNotificationPermission()
          }
        }
      } catch (error) {
        uni.showToast({
          title: '保存失败',
          icon: 'none'
        })
      } finally {
        this.loading = false
      }
    },
    
    requestNotificationPermission() {
      // 请求通知权限
      uni.requestSubscribeMessage({
        tmplIds: ['订阅消息模板ID'],
        success: (res) => {
          // 订阅消息成功
        },
        fail: (error) => {
          // 订阅消息失败
        }
      })
    }
  }
}
</script>

<style lang="scss" scoped>
.subscription-page {
  min-height: 100vh;
  background: #f8f8f8;
  padding-bottom: 120rpx;
}

.page-header {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 60rpx 40rpx 40rpx;
  color: #fff;
  
  .page-title {
    font-size: 40rpx;
    font-weight: bold;
    margin-bottom: 20rpx;
    display: block;
  }
  
  .page-desc {
    font-size: 28rpx;
    opacity: 0.9;
    line-height: 1.5;
  }
}

.subscription-form {
  padding: 20rpx;
}

.form-section {
  background: #fff;
  border-radius: 16rpx;
  padding: 30rpx;
  margin-bottom: 20rpx;
  box-shadow: 0 2rpx 12rpx rgba(0, 0, 0, 0.08);
  
  .section-title {
    font-size: 32rpx;
    font-weight: bold;
    color: #333;
    margin-bottom: 10rpx;
  }
  
  .section-desc {
    font-size: 26rpx;
    color: #666;
    margin-bottom: 30rpx;
    line-height: 1.5;
  }
}

.form-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 30rpx 0;
  border-bottom: 1rpx solid #f0f0f0;
  
  &:last-child {
    border-bottom: none;
  }
  
  .item-label {
    flex: 1;
    
    text:first-child {
      font-size: 30rpx;
      color: #333;
      font-weight: bold;
      display: block;
      margin-bottom: 10rpx;
    }
    
    .item-desc {
      font-size: 26rpx;
      color: #666;
    }
  }
  
  .picker {
    display: flex;
    align-items: center;
    font-size: 28rpx;
    color: #333;
    
    .arrow {
      margin-left: 20rpx;
      color: #999;
      font-size: 24rpx;
    }
  }
}

.category-tabs {
  display: flex;
  flex-wrap: wrap;
  gap: 20rpx;
  margin-bottom: 30rpx;
  
  .tab-item {
    padding: 20rpx 30rpx;
    background: #f8f8f8;
    border-radius: 8rpx;
    font-size: 28rpx;
    color: #333;
    transition: all 0.3s;
    
    &.active {
      background: #e6f7ff;
      color: #1890ff;
    }
  }
}

.tag-list,
.city-list,
.budget-list {
  display: flex;
  flex-wrap: wrap;
  gap: 20rpx;
}

.tag-item,
.city-item,
.budget-item {
  padding: 20rpx 30rpx;
  background: #f8f8f8;
  border-radius: 8rpx;
  font-size: 28rpx;
  color: #333;
  transition: all 0.3s;
  
  &.active {
    background: #e6f7ff;
    color: #1890ff;
  }
}

.save-btn {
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