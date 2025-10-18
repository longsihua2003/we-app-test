<template>
  <view class="announcement-detail-page">
    <view class="announcement-card">
      <view class="announcement-header">
        <text class="announcement-title">{{ announcement.title }}</text>
        <text class="announcement-time">{{ formatTime(announcement.published_at) }}</text>
      </view>
      
      <view class="announcement-content">
        <text>{{ announcement.content }}</text>
      </view>
    </view>
  </view>
</template>

<script>
import { getAnnouncementDetail } from '@/api/announcement'

export default {
  data() {
    return {
      announcement: {}
    }
  },
  
  onLoad(options) {
    if (options.id) {
      this.loadAnnouncementDetail(options.id)
    }
  },
  
  methods: {
    async loadAnnouncementDetail(id) {
      try {
        const res = await getAnnouncementDetail(id)
        if (res.success) {
          this.announcement = res.data
        }
      } catch (error) {
        uni.showToast({
          title: '加载失败',
          icon: 'none'
        })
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
.announcement-detail-page {
  min-height: 100vh;
  background: #f8f8f8;
}

.announcement-card {
  background: #fff;
  margin: 20rpx;
  border-radius: 16rpx;
  padding: 30rpx;
  box-shadow: 0 2rpx 12rpx rgba(0, 0, 0, 0.08);
}

.announcement-header {
  margin-bottom: 30rpx;
}

.announcement-title {
  font-size: 36rpx;
  font-weight: bold;
  color: #333;
  display: block;
  margin-bottom: 16rpx;
}

.announcement-time {
  font-size: 24rpx;
  color: #999;
}

.announcement-content {
  font-size: 30rpx;
  color: #666;
  line-height: 1.8;
}
</style>

