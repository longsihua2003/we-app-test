<template>
  <view class="announcement-list-page page-content">
    <view class="announcement-list">
      <view 
        v-for="announcement in announcementList" 
        :key="announcement.id"
        class="announcement-card"
        @click="goToDetail(announcement.id)"
      >
        <view class="announcement-header">
          <text class="announcement-title">{{ announcement.title }}</text>
          <text class="announcement-time">{{ formatTime(announcement.published_at) }}</text>
        </view>
      </view>
      
      <view v-if="!loading && announcementList.length === 0" class="empty-state">
        <text>暂无公告</text>
      </view>
      
      <view v-if="loading" class="loading">
        <text>加载中...</text>
      </view>
    </view>
    
    <!-- 自定义tabBar -->
    <custom-tab-bar />
  </view>
</template>

<script>
import { getAnnouncementList } from '@/api/announcement'
import CustomTabBar from '@/custom-tab-bar/index.vue'

export default {
  components: {
    CustomTabBar
  },
  data() {
    return {
      announcementList: [],
      loading: false
    }
  },
  
  onLoad() {
    this.loadAnnouncements()
  },
  
  onShow() {
    // 确保tabbar状态正确
    const { updateSelectedByCurrentPage } = require('@/utils/tabBarState')
    updateSelectedByCurrentPage()
  },
  
  onPullDownRefresh() {
    this.loadAnnouncements(true)
  },
  
  methods: {
    async loadAnnouncements(refresh = false) {
      this.loading = true
      
      try {
        const res = await getAnnouncementList()
        if (res.success) {
          this.announcementList = res.data.results || []
        }
      } catch (error) {
        // 加载公告失败
      } finally {
        this.loading = false
        uni.stopPullDownRefresh()
      }
    },
    
    goToDetail(id) {
      uni.navigateTo({
        url: `/pages/announcement/detail?id=${id}`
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
.announcement-list-page {
  min-height: 100vh;
  background: #f8f8f8;
}

.announcement-list {
  padding: 20rpx;
}

.announcement-card {
  background: #fff;
  border-radius: 16rpx;
  padding: 24rpx;
  margin-bottom: 20rpx;
  box-shadow: 0 2rpx 12rpx rgba(0, 0, 0, 0.08);
}

.announcement-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.announcement-title {
  font-size: 32rpx;
  font-weight: bold;
  color: #333;
  flex: 1;
}

.announcement-time {
  font-size: 24rpx;
  color: #999;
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

