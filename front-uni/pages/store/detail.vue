<template>
  <view class="store-detail-page">
    <view class="store-card">
      <view class="store-header">
        <image class="store-avatar" :src="store.avatar || '/static/images/default-store.png'" mode="aspectFill"></image>
        <view class="store-info">
          <text class="store-name">{{ store.name }}</text>
          <text class="store-status" :class="store.cert_status">{{ store.cert_status_display }}</text>
        </view>
      </view>
      
      <view class="store-skills">
        <text v-for="(skill, index) in store.skills" :key="index" class="skill-tag">{{ skill }}</text>
      </view>
      
      <view class="store-desc">{{ store.intro }}</view>
      
      <view class="store-info-list">
        <view class="info-item">
          <text class="label">所在城市：</text>
          <text class="value">{{ store.city_name }}</text>
        </view>
        <view class="info-item">
          <text class="label">投诉次数：</text>
          <text class="value">{{ store.complaint_count }} 次</text>
        </view>
        <view class="info-item" v-if="store.can_contact">
          <text class="label">联系电话：</text>
          <text class="value">{{ store.contact_mobile }}</text>
        </view>
        <view class="info-item" v-if="store.can_contact && store.contact_wechat">
          <text class="label">微信号：</text>
          <text class="value">{{ store.contact_wechat }}</text>
        </view>
      </view>
    </view>
    
    <view class="action-bar" v-if="store.can_contact">
      <button class="contact-btn" @click="makeCall">拨打电话</button>
    </view>
  </view>
</template>

<script>
import { getStoreDetail } from '@/api/store'
import { createCallLog } from '@/api/user'

export default {
  data() {
    return {
      store: {}
    }
  },
  
  onLoad(options) {
    if (options.id) {
      this.loadStoreDetail(options.id)
    }
  },
  
  methods: {
    async loadStoreDetail(id) {
      try {
        const res = await getStoreDetail(id)
        if (res.success) {
          this.store = res.data
        }
      } catch (error) {
        uni.showToast({
          title: '加载失败',
          icon: 'none'
        })
      }
    },
    
    makeCall() {
      uni.makePhoneCall({
        phoneNumber: this.store.contact_mobile,
        success: () => {
          // 记录拨号
          this.recordCall()
        }
      })
    },
    
    async recordCall() {
      try {
        await createCallLog({
          mobile: this.store.contact_mobile,
          source_type: 'store',
          source_id: this.store.id
        })
      } catch (error) {
        // 记录拨号失败
      }
    }
  }
}
</script>

<style lang="scss" scoped>
.store-detail-page {
  min-height: 100vh;
  background: #f8f8f8;
  padding-bottom: 120rpx;
}

.store-card {
  background: #fff;
  margin: 20rpx;
  border-radius: 16rpx;
  padding: 30rpx;
  box-shadow: 0 2rpx 12rpx rgba(0, 0, 0, 0.08);
}

.store-header {
  display: flex;
  align-items: center;
  margin-bottom: 30rpx;
}

.store-avatar {
  width: 120rpx;
  height: 120rpx;
  border-radius: 50%;
  margin-right: 30rpx;
}

.store-info {
  flex: 1;
}

.store-name {
  font-size: 36rpx;
  font-weight: bold;
  color: #333;
  display: block;
  margin-bottom: 16rpx;
}

.store-status {
  padding: 6rpx 16rpx;
  border-radius: 8rpx;
  font-size: 24rpx;
  
  &.approved {
    background: #f6ffed;
    color: #52c41a;
  }
  
  &.pending {
    background: #fff7e6;
    color: #fa8c16;
  }
  
  &.rejected {
    background: #fff2f0;
    color: #f5222d;
  }
}

.store-skills {
  display: flex;
  flex-wrap: wrap;
  margin-bottom: 30rpx;
  
  .skill-tag {
    padding: 8rpx 16rpx;
    background: #e6f7ff;
    border-radius: 8rpx;
    font-size: 24rpx;
    color: #1890ff;
    margin-right: 12rpx;
    margin-bottom: 8rpx;
  }
}

.store-desc {
  font-size: 30rpx;
  color: #666;
  line-height: 1.6;
  margin-bottom: 30rpx;
}

.store-info-list {
  border-top: 1rpx solid #f0f0f0;
  padding-top: 30rpx;
}

.info-item {
  display: flex;
  margin-bottom: 20rpx;
  
  .label {
    width: 160rpx;
    font-size: 28rpx;
    color: #999;
  }
  
  .value {
    flex: 1;
    font-size: 28rpx;
    color: #333;
  }
}

.action-bar {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  background: #fff;
  padding: 20rpx;
  box-shadow: 0 -2rpx 12rpx rgba(0, 0, 0, 0.08);
}

.contact-btn {
  width: 100%;
  height: 80rpx;
  background: #52c41a;
  color: #fff;
  font-size: 32rpx;
  font-weight: bold;
  border-radius: 40rpx;
}
</style>

