<template>
  <view class="call-logs-page">
    <view class="call-logs-list">
      <view 
        v-for="log in callLogs" 
        :key="log.id"
        class="call-log-card"
      >
        <view class="log-header">
          <text class="mobile">{{ log.mobile_display }}</text>
          <text class="time">{{ formatTime(log.create_time) }}</text>
        </view>
        
        <view class="log-info">
          <text class="source">{{ log.source_title }}</text>
          <text class="type">{{ log.source_type_display }}</text>
        </view>
      </view>
      
      <view v-if="!loading && callLogs.length === 0" class="empty-state">
        <text>暂无拨打记录</text>
      </view>
      
      <view v-if="loading" class="loading">
        <text>加载中...</text>
      </view>
    </view>
  </view>
</template>

<script>
import { getCallLogs } from '@/api/user'

export default {
  data() {
    return {
      callLogs: [],
      loading: false
    }
  },
  
  onLoad() {
    this.loadCallLogs()
  },
  
  onPullDownRefresh() {
    this.loadCallLogs(true)
  },
  
  methods: {
    async loadCallLogs(refresh = false) {
      this.loading = true
      
      try {
        const res = await getCallLogs()
        if (res.success) {
          this.callLogs = res.data.results || []
        }
      } catch (error) {
        // 加载拨打记录失败
      } finally {
        this.loading = false
        uni.stopPullDownRefresh()
      }
    },
    
    formatTime(time) {
      const date = new Date(time)
      return date.toLocaleString('zh-CN')
    }
  }
}
</script>

<style lang="scss" scoped>
.call-logs-page {
  min-height: 100vh;
  background: #f8f8f8;
}

.call-logs-list {
  padding: 20rpx;
}

.call-log-card {
  background: #fff;
  border-radius: 16rpx;
  padding: 24rpx;
  margin-bottom: 20rpx;
  box-shadow: 0 2rpx 12rpx rgba(0, 0, 0, 0.08);
}

.log-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16rpx;
}

.mobile {
  font-size: 32rpx;
  font-weight: bold;
  color: #333;
}

.time {
  font-size: 24rpx;
  color: #999;
}

.log-info {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 28rpx;
  color: #666;
}

.source {
  flex: 1;
}

.type {
  color: #1890ff;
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

