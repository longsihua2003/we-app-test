<template>
  <view class="complaint-list-page">
    <view class="complaint-list">
      <view 
        v-for="complaint in complaintList" 
        :key="complaint.id"
        class="complaint-card"
      >
        <view class="complaint-header">
          <text class="complaint-type">{{ complaint.target_type_display }}</text>
          <text class="complaint-status" :class="complaint.status">{{ complaint.status_display }}</text>
        </view>
        
        <view class="complaint-reason">{{ complaint.reason }}</view>
        
        <view class="complaint-footer">
          <text class="complaint-time">{{ formatTime(complaint.create_time) }}</text>
          <text class="complaint-result" v-if="complaint.result">{{ complaint.result }}</text>
        </view>
      </view>
      
      <view v-if="!loading && complaintList.length === 0" class="empty-state">
        <text>暂无投诉记录</text>
      </view>
      
      <view v-if="loading" class="loading">
        <text>加载中...</text>
      </view>
    </view>
    
    <view class="float-btn" @click="goToSubmit">
      <text>提交投诉</text>
    </view>
  </view>
</template>

<script>
import { getMyComplaints } from '@/api/complaint'

export default {
  data() {
    return {
      complaintList: [],
      loading: false
    }
  },
  
  onLoad() {
    this.loadComplaints()
  },
  
  onPullDownRefresh() {
    this.loadComplaints(true)
  },
  
  methods: {
    async loadComplaints(refresh = false) {
      this.loading = true
      
      try {
        const res = await getMyComplaints()
        if (res.success) {
          this.complaintList = res.data.results || []
        }
      } catch (error) {
        // 加载投诉失败
      } finally {
        this.loading = false
        uni.stopPullDownRefresh()
      }
    },
    
    goToSubmit() {
      uni.navigateTo({
        url: '/pages/complaint/submit'
      })
    },
    
    formatTime(time) {
      const date = new Date(time)
      return date.toLocaleString('zh-CN')
    }
  }
}
</script>

<style lang="scss" scoped>
.complaint-list-page {
  min-height: 100vh;
  background: #f8f8f8;
  padding-bottom: 120rpx;
}

.complaint-list {
  padding: 20rpx;
}

.complaint-card {
  background: #fff;
  border-radius: 16rpx;
  padding: 24rpx;
  margin-bottom: 20rpx;
  box-shadow: 0 2rpx 12rpx rgba(0, 0, 0, 0.08);
}

.complaint-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16rpx;
}

.complaint-type {
  font-size: 28rpx;
  color: #666;
}

.complaint-status {
  padding: 4rpx 12rpx;
  border-radius: 8rpx;
  font-size: 24rpx;
  
  &.pending {
    background: #fff7e6;
    color: #fa8c16;
  }
  
  &.processing {
    background: #e6f7ff;
    color: #1890ff;
  }
  
  &.resolved {
    background: #f6ffed;
    color: #52c41a;
  }
  
  &.rejected {
    background: #fff2f0;
    color: #f5222d;
  }
}

.complaint-reason {
  font-size: 28rpx;
  color: #333;
  line-height: 1.6;
  margin-bottom: 16rpx;
}

.complaint-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 24rpx;
  color: #999;
}

.complaint-result {
  color: #1890ff;
}

.float-btn {
  position: fixed;
  right: 40rpx;
  bottom: 100rpx;
  width: 140rpx;
  height: 140rpx;
  border-radius: 50%;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 8rpx 20rpx rgba(102, 126, 234, 0.4);
  
  text {
    color: #fff;
    font-size: 28rpx;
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

