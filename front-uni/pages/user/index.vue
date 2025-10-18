<template>
  <view class="user-page page-content">
    <!-- 用户信息 -->
    <view class="user-info">
      <image class="avatar" :src="userInfo.avatar || '/static/images/default-avatar.png'" mode="aspectFill"></image>
      <view class="info">
        <text class="nickname">{{ userInfo.nickname || '未登录' }}</text>
        <text class="mobile">{{ userInfo.mobile_display || '点击登录' }}</text>
        <text class="role" v-if="userInfo.role_display">{{ userInfo.role_display }}</text>
      </view>
      <view class="login-btn" v-if="!isLoggedIn" @click="goToLogin">
        <text>登录</text>
      </view>
    </view>
    
    <!-- 统计信息 -->
    <view class="stats-section" v-if="isLoggedIn">
      <view class="stats-item">
        <text class="number">{{ userStats.publishedCount || 0 }}</text>
        <text class="label">发布任务</text>
      </view>
      <view class="stats-item">
        <text class="number">{{ userStats.takenCount || 0 }}</text>
        <text class="label">接单任务</text>
      </view>
      <view class="stats-item">
        <text class="number">{{ userStats.callCount || 0 }}</text>
        <text class="label">拨打次数</text>
      </view>
    </view>
    
    <!-- 功能列表 -->
    <view class="menu-list">
      <view class="menu-group">
        <view class="group-title">我的任务</view>
        <view class="menu-item" @click="goTo('/pages/task/list?type=my_published')">
          <u-icon name="list" size="20" color="#667eea"></u-icon>
          <text class="title">我发布的任务</text>
          <u-icon name="arrow-right" size="16" color="#ccc"></u-icon>
        </view>
        <view class="menu-item" @click="goTo('/pages/task/list?type=my_taken')">
          <u-icon name="checkmark" size="20" color="#52c41a"></u-icon>
          <text class="title">我接的任务</text>
          <u-icon name="arrow-right" size="16" color="#ccc"></u-icon>
        </view>
      </view>
      
      <view class="menu-group">
        <view class="group-title">门店服务</view>
        <view class="menu-item" @click="goTo('/pages/store/certification')">
          <u-icon name="shop" size="20" color="#fa8c16"></u-icon>
          <text class="title">门店认证</text>
          <u-icon name="arrow-right" size="16" color="#ccc"></u-icon>
        </view>
        <view class="menu-item" @click="goTo('/pages/store/list')">
          <u-icon name="search" size="20" color="#1890ff"></u-icon>
          <text class="title">浏览门店</text>
          <u-icon name="arrow-right" size="16" color="#ccc"></u-icon>
        </view>
      </view>
      
      <view class="menu-group">
        <view class="group-title">其他功能</view>
        <view class="menu-item" @click="goTo('/pages/subscription/index')">
          <u-icon name="bell" size="20" color="#722ed1"></u-icon>
          <text class="title">来活提醒</text>
          <u-icon name="arrow-right" size="16" color="#ccc"></u-icon>
        </view>
        <view class="menu-item" @click="goTo('/pages/user/call-logs')">
          <u-icon name="phone" size="20" color="#13c2c2"></u-icon>
          <text class="title">拨打记录</text>
          <u-icon name="arrow-right" size="16" color="#ccc"></u-icon>
        </view>
        <view class="menu-item" @click="goTo('/pages/complaint/list')">
          <u-icon name="chat" size="20" color="#f5222d"></u-icon>
          <text class="title">投诉举报</text>
          <u-icon name="arrow-right" size="16" color="#ccc"></u-icon>
        </view>
        <view class="menu-item" @click="goTo('/pages/user/profile')">
          <u-icon name="setting" size="20" color="#666"></u-icon>
          <text class="title">个人信息</text>
          <u-icon name="arrow-right" size="16" color="#ccc"></u-icon>
        </view>
        <view class="menu-item" @click="contactService">
          <u-icon name="chat" size="20" color="#52c41a"></u-icon>
          <text class="title">联系客服</text>
          <u-icon name="arrow-right" size="16" color="#ccc"></u-icon>
        </view>
      </view>
    </view>
    
    <!-- 退出登录 -->
    <view v-if="isLoggedIn" class="logout-btn" @click="logout">
      <text>退出登录</text>
    </view>
    
    <!-- 自定义tabBar -->
    <custom-tab-bar />
  </view>
</template>

<script>
import { mapGetters } from 'vuex'
import CustomTabBar from '@/custom-tab-bar/index.vue'

export default {
  components: {
    CustomTabBar
  },
  data() {
    return {
      userStats: {
        publishedCount: 0,
        takenCount: 0,
        callCount: 0
      }
    }
  },
  
  computed: {
    ...mapGetters('user', ['isLoggedIn', 'userInfo'])
  },
  
  onShow() {
    // 确保tabbar状态正确
    const { updateSelectedByCurrentPage } = require('@/utils/tabBarState')
    updateSelectedByCurrentPage()
    
    if (this.isLoggedIn) {
      this.loadUserStats()
    }
  },
  
  methods: {
    goTo(url) {
      if (!this.isLoggedIn && url !== '/pages/auth/login') {
        uni.navigateTo({
          url: '/pages/auth/login'
        })
        return
      }
      
      uni.navigateTo({
        url
      })
    },
    
    goToLogin() {
      uni.navigateTo({
        url: '/pages/auth/login'
      })
    },
    
    async loadUserStats() {
      // TODO: 加载用户统计数据
      // 这里可以从API获取用户的统计数据
      this.userStats = {
        publishedCount: 0,
        takenCount: 0,
        callCount: 0
      }
    },
    
    contactService() {
      uni.showModal({
        title: '联系客服',
        content: '客服电话：400-123-4567\n工作时间：9:00-18:00',
        showCancel: false,
        confirmText: '知道了'
      })
    },
    
    logout() {
      uni.showModal({
        title: '提示',
        content: '确定要退出登录吗？',
        success: (res) => {
          if (res.confirm) {
            this.$store.dispatch('user/logout')
            uni.showToast({
              title: '已退出登录',
              icon: 'success'
            })
          }
        }
      })
    }
  }
}
</script>

<style lang="scss" scoped>
.user-page {
  min-height: 100vh;
  background: #f8f8f8;
}

.user-info {
  background: #007aff;
  padding: 40rpx;
  display: flex;
  align-items: center;
}

.avatar {
  width: 100rpx;
  height: 100rpx;
  border-radius: 50%;
  margin-right: 20rpx;
}

.info {
  display: flex;
  flex-direction: column;
  color: #fff;
  flex: 1;
}

.nickname {
  font-size: 36rpx;
  font-weight: bold;
  margin-bottom: 10rpx;
}

.mobile {
  font-size: 28rpx;
  opacity: 0.8;
}

.login-btn {
  background: rgba(255, 255, 255, 0.2);
  padding: 20rpx 30rpx;
  border-radius: 8rpx;
  color: #fff;
  font-size: 28rpx;
}

.stats-section {
  background: #fff;
  margin: 20rpx;
  border-radius: 8rpx;
  padding: 30rpx;
  display: flex;
  justify-content: space-around;
}

.stats-item {
  text-align: center;
  
  .number {
    display: block;
    font-size: 40rpx;
    font-weight: bold;
    color: #007aff;
    margin-bottom: 10rpx;
  }
  
  .label {
    font-size: 24rpx;
    color: #666;
  }
}

.menu-list {
  margin: 20rpx;
}

.menu-group {
  background: #fff;
  border-radius: 8rpx;
  margin-bottom: 20rpx;
}

.group-title {
  padding: 20rpx;
  font-size: 28rpx;
  color: #999;
  background: #f5f5f5;
}

.menu-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 30rpx 20rpx;
  border-bottom: 1rpx solid #f0f0f0;
  
  &:last-child {
    border-bottom: none;
  }
}

.title {
  flex: 1;
  font-size: 30rpx;
  color: #333;
}

.logout-btn {
  background: #fff;
  margin: 20rpx;
  padding: 30rpx;
  border-radius: 8rpx;
  text-align: center;
  color: #f56c6c;
  font-size: 32rpx;
  font-weight: bold;
}
</style>

