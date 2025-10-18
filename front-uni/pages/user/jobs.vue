<template>
  <view class="jobs-page">
    <view class="jobs-tabs">
      <view 
        class="tab-item"
        :class="{ active: activeTab === 'published' }"
        @click="switchTab('published')"
      >
        我发布的任务
      </view>
      <view 
        class="tab-item"
        :class="{ active: activeTab === 'taken' }"
        @click="switchTab('taken')"
      >
        我接的任务
      </view>
    </view>
    
    <view class="jobs-list">
      <view 
        v-for="task in currentTasks" 
        :key="task.id"
        class="job-card"
        @click="goToDetail(task.id)"
      >
        <view class="job-header">
          <text class="job-title">{{ task.title }}</text>
          <text class="job-status" :class="task.status">{{ task.status_display }}</text>
        </view>
        
        <view class="job-tags">
          <text v-for="(tag, index) in task.tags" :key="index" class="tag">{{ tag }}</text>
        </view>
        
        <view class="job-desc">{{ task.description }}</view>
        
        <view class="job-footer">
          <view class="budget" v-if="task.budget_min || task.budget_max">
            <text class="label">预算：</text>
            <text class="amount">
              ¥{{ task.budget_min || 0 }} - ¥{{ task.budget_max || 0 }}
            </text>
          </view>
          <text class="time">{{ formatTime(task.create_time) }}</text>
        </view>
      </view>
      
      <view v-if="!loading && currentTasks.length === 0" class="empty-state">
        <text>暂无{{ activeTab === 'published' ? '发布' : '接取' }}的任务</text>
      </view>
      
      <view v-if="loading" class="loading">
        <text>加载中...</text>
      </view>
    </view>
  </view>
</template>

<script>
import { getMyPublishedTasks, getMyTakenTasks } from '@/api/task'

export default {
  data() {
    return {
      activeTab: 'published',
      publishedTasks: [],
      takenTasks: [],
      loading: false
    }
  },
  
  computed: {
    currentTasks() {
      return this.activeTab === 'published' ? this.publishedTasks : this.takenTasks
    }
  },
  
  onLoad() {
    this.loadPublishedTasks()
  },
  
  onPullDownRefresh() {
    if (this.activeTab === 'published') {
      this.loadPublishedTasks(true)
    } else {
      this.loadTakenTasks(true)
    }
  },
  
  methods: {
    switchTab(tab) {
      this.activeTab = tab
      if (tab === 'published' && this.publishedTasks.length === 0) {
        this.loadPublishedTasks()
      } else if (tab === 'taken' && this.takenTasks.length === 0) {
        this.loadTakenTasks()
      }
    },
    
    async loadPublishedTasks(refresh = false) {
      this.loading = true
      
      try {
        const res = await getMyPublishedTasks()
        if (res.success) {
          this.publishedTasks = res.data.results || []
        }
      } catch (error) {
        // 加载发布任务失败
      } finally {
        this.loading = false
        uni.stopPullDownRefresh()
      }
    },
    
    async loadTakenTasks(refresh = false) {
      this.loading = true
      
      try {
        const res = await getMyTakenTasks()
        if (res.success) {
          this.takenTasks = res.data.results || []
        }
      } catch (error) {
        // 加载接取任务失败
      } finally {
        this.loading = false
        uni.stopPullDownRefresh()
      }
    },
    
    goToDetail(id) {
      uni.navigateTo({
        url: `/pages/task/detail?id=${id}`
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
.jobs-page {
  min-height: 100vh;
  background: #f8f8f8;
}

.jobs-tabs {
  background: #fff;
  display: flex;
  padding: 0 20rpx;
  position: sticky;
  top: 0;
  z-index: 10;
}

.tab-item {
  flex: 1;
  text-align: center;
  padding: 30rpx 0;
  font-size: 30rpx;
  color: #666;
  border-bottom: 4rpx solid transparent;
  transition: all 0.3s;
  
  &.active {
    color: #667eea;
    font-weight: bold;
    border-bottom-color: #667eea;
  }
}

.jobs-list {
  padding: 20rpx;
}

.job-card {
  background: #fff;
  border-radius: 16rpx;
  padding: 24rpx;
  margin-bottom: 20rpx;
  box-shadow: 0 2rpx 12rpx rgba(0, 0, 0, 0.08);
}

.job-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16rpx;
}

.job-title {
  font-size: 32rpx;
  font-weight: bold;
  color: #333;
  flex: 1;
}

.job-status {
  padding: 4rpx 12rpx;
  border-radius: 8rpx;
  font-size: 24rpx;
  
  &.open {
    background: #e6f7ff;
    color: #1890ff;
  }
  
  &.taken {
    background: #f6ffed;
    color: #52c41a;
  }
  
  &.done {
    background: #f0f0f0;
    color: #999;
  }
}

.job-tags {
  display: flex;
  flex-wrap: wrap;
  margin-bottom: 16rpx;
  
  .tag {
    padding: 6rpx 12rpx;
    background: #f5f5f5;
    border-radius: 6rpx;
    font-size: 24rpx;
    color: #666;
    margin-right: 12rpx;
    margin-bottom: 8rpx;
  }
}

.job-desc {
  font-size: 28rpx;
  color: #666;
  line-height: 1.6;
  margin-bottom: 16rpx;
  overflow: hidden;
  text-overflow: ellipsis;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
}

.job-footer {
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
    color: #f56c6c;
    font-weight: bold;
  }
}

.empty-state {
  text-align: center;
  padding: 100rpx 0;
  color: #999;
}

.loading {
  text-align: center;
  padding: 40rpx 0;
  color: #999;
}
</style>

