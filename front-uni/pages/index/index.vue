<template>
  <view class="index-page page-content">
    <!-- 头部筛选 -->
    <view class="header">
      <city-picker 
        :value="cityCode" 
        placeholder="选择城市"
        @change="onCityChange"
      />
      
      <view class="category-tabs">
        <view 
          v-for="cat in categories" 
          :key="cat.code"
          class="tab-item"
          :class="{ active: category === cat.code }"
          @click="selectCategory(cat.code)"
        >
          {{ cat.name }}
        </view>
      </view>
    </view>
    
    <!-- 任务列表 -->
    <view class="task-list">
      <view 
        v-for="task in taskList" 
        :key="task.id"
        class="task-card"
        @click="goToDetail(task.id)"
      >
        <view class="task-header">
          <text class="task-title">{{ task.title }}</text>
          <text class="task-status" :class="task.status">{{ task.status_display }}</text>
        </view>
        
        <view class="task-tags">
          <text v-for="(tag, index) in task.tags" :key="index" class="tag">{{ tag }}</text>
        </view>
        
        <view class="task-desc">{{ task.description }}</view>
        
        <view class="task-footer">
          <view class="budget" v-if="task.budget_min || task.budget_max">
            <text class="label">预算：</text>
            <text class="amount">
              ¥{{ task.budget_min || 0 }} - ¥{{ task.budget_max || 0 }}
            </text>
          </view>
          <text class="time">{{ formatTime(task.create_time) }}</text>
        </view>
      </view>
      
      <!-- 空状态 -->
      <view v-if="!loading && taskList.length === 0" class="empty-state">
        <text>暂无任务</text>
      </view>
      
      <!-- 加载更多 -->
      <view v-if="loading" class="loading">
        <text>加载中...</text>
      </view>
    </view>
    
    <!-- 浮动按钮 -->
    <view class="float-btn" @click="goToPublish">
      <u-icon name="plus" size="24" color="#fff"></u-icon>
      <text>发活找人</text>
    </view>
    
    <!-- 自定义tabBar -->
    <custom-tab-bar />
  </view>
</template>

<script>
import { getTaskList } from '@/api/task'
import { CATEGORIES } from '@/utils/constants'
import CustomTabBar from '@/custom-tab-bar/index.vue'
import CityPicker from '@/components/CityPicker.vue'

export default {
  components: {
    CustomTabBar,
    CityPicker
  },
  
  data() {
    return {
      categories: CATEGORIES,
      category: '',
      cityCode: '',
      taskList: [],
      loading: false,
      page: 1,
      hasMore: true
    }
  },
  
  computed: {
    currentCity() {
      return this.$store.getters['app/currentCity'].name
    }
  },
  
  onLoad() {
    this.loadTasks()
  },
  
  onShow() {
    // 确保tabbar状态正确
    const { updateSelectedByCurrentPage } = require('@/utils/tabBarState')
    updateSelectedByCurrentPage()
  },
  
  onPullDownRefresh() {
    this.page = 1
    this.hasMore = true
    this.loadTasks(true)
  },
  
  onReachBottom() {
    if (this.hasMore && !this.loading) {
      this.page++
      this.loadTasks()
    }
  },
  
  methods: {
    async loadTasks(refresh = false) {
      this.loading = true
      
      try {
        const params = {
          city: this.cityCode,
          category: this.category,
          page: this.page,
          size: 20
        }
        console.log('请求参数:', params)
        
        const res = await getTaskList(params)
        console.log('任务列表响应:', res)
        
        if (res.success) {
          if (refresh) {
            this.taskList = res.data.results || []
          } else {
            this.taskList = [...this.taskList, ...(res.data.results || [])]
          }
          
          this.hasMore = !!res.data.next
          console.log('任务列表更新:', this.taskList.length, '条任务')
        }
      } catch (error) {
        console.error('加载任务失败:', error)
      } finally {
        this.loading = false
        uni.stopPullDownRefresh()
      }
    },
    
    selectCategory(code) {
      this.category = code === this.category ? '' : code
      this.page = 1
      this.hasMore = true
      this.loadTasks(true)
    },
    
    onCityChange(city) {
      this.cityCode = city.code
      this.page = 1
      this.hasMore = true
      this.loadTasks(true)
    },
    
    goToDetail(id) {
      uni.navigateTo({
        url: `/pages/task/detail?id=${id}`
      })
    },
    
    goToPublish() {
      uni.navigateTo({
        url: '/pages/task/publish'
      })
    },
    
    formatTime(time) {
      const date = new Date(time)
      const now = new Date()
      const diff = now - date
      const minutes = Math.floor(diff / 60000)
      const hours = Math.floor(diff / 3600000)
      const days = Math.floor(diff / 86400000)
      
      if (minutes < 60) {
        return `${minutes}分钟前`
      } else if (hours < 24) {
        return `${hours}小时前`
      } else if (days < 7) {
        return `${days}天前`
      } else {
        return time.split('T')[0]
      }
    }
  }
}
</script>

<style lang="scss" scoped>
.index-page {
  min-height: 100vh;
  background: #f8f8f8;
  padding-bottom: 120rpx;
}

.header {
  background: #fff;
  padding: 20rpx;
}


.category-tabs {
  display: flex;
  justify-content: space-around;
  
  .tab-item {
    padding: 16rpx 24rpx;
    font-size: 28rpx;
    color: #666;
    
    &.active {
      color: #007aff;
      font-weight: bold;
    }
  }
}

.task-list {
  padding: 20rpx;
}

.task-card {
  background: #fff;
  border-radius: 8rpx;
  padding: 20rpx;
  margin-bottom: 20rpx;
  box-shadow: 0 2rpx 8rpx rgba(0, 0, 0, 0.1);
}

.task-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16rpx;
}

.task-title {
  font-size: 32rpx;
  font-weight: bold;
  color: #333;
  flex: 1;
}

.task-status {
  padding: 4rpx 12rpx;
  border-radius: 4rpx;
  font-size: 24rpx;
  
  &.open {
    background: #e6f7ff;
    color: #1890ff;
  }
  
  &.taken {
    background: #f6ffed;
    color: #52c41a;
  }
}

.task-tags {
  display: flex;
  flex-wrap: wrap;
  margin-bottom: 16rpx;
  
  .tag {
    padding: 6rpx 12rpx;
    background: #f5f5f5;
    border-radius: 4rpx;
    font-size: 24rpx;
    color: #666;
    margin-right: 12rpx;
    margin-bottom: 8rpx;
  }
}

.task-desc {
  font-size: 28rpx;
  color: #666;
  line-height: 1.5;
  margin-bottom: 16rpx;
}

.task-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 24rpx;
  color: #999;
}

.budget {
  .label {
    color: #999;
  }
  
  .amount {
    color: #ff6b35;
    font-weight: bold;
  }
}

.float-btn {
  position: fixed;
  right: 30rpx;
  bottom: 120rpx;
  width: 120rpx;
  height: 120rpx;
  border-radius: 50%;
  background: #007aff;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 4rpx 12rpx rgba(0, 0, 0, 0.15);
  z-index: 100;
  
  text {
    color: #fff;
    font-size: 24rpx;
  }
}

.empty-state {
  text-align: center;
  padding: 100rpx 0;
  color: #999;
}

.loading {
  text-align: center;
  padding: 50rpx 0;
  color: #999;
}
</style>

