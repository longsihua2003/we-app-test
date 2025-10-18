<template>
  <view class="task-detail-page">
    <view class="task-card">
      <view class="task-header">
        <text class="task-title">{{ task.title }}</text>
        <text class="task-status" :class="task.status">{{ task.status_display }}</text>
      </view>
      
      <view class="task-tags">
        <text v-for="(tag, index) in task.tags" :key="index" class="tag">{{ tag }}</text>
      </view>
      
      <view class="task-desc">{{ task.description }}</view>
      
      <view class="task-info">
        <view class="info-item">
          <text class="label">预算：</text>
          <text class="value">¥{{ task.budget_min || 0 }} - ¥{{ task.budget_max || 0 }}</text>
        </view>
        <view class="info-item">
          <text class="label">地址：</text>
          <text class="value">{{ task.address }}</text>
        </view>
        <view class="info-item">
          <text class="label">发布时间：</text>
          <text class="value">{{ formatTime(task.create_time) }}</text>
        </view>
      </view>
      
      <view class="contact-info" v-if="task.can_contact">
        <view class="info-item">
          <text class="label">联系人：</text>
          <text class="value">{{ task.contact_name }}</text>
        </view>
        <view class="info-item">
          <text class="label">联系电话：</text>
          <text class="value">{{ task.contact_mobile }}</text>
        </view>
      </view>
    </view>
    
    <view class="action-bar" v-if="task.can_take">
      <button class="take-btn" @click="takeTask">立即接单</button>
    </view>
    
    <view class="action-bar" v-else-if="task.can_contact">
      <button class="contact-btn" @click="makeCall">拨打电话</button>
    </view>
  </view>
</template>

<script>
import { getTaskDetail, takeTask } from '@/api/task'
import { createCallLog } from '@/api/user'

export default {
  data() {
    return {
      task: {},
      loading: false
    }
  },
  
  onLoad(options) {
    if (options.id) {
      this.loadTaskDetail(options.id)
    }
  },
  
  methods: {
    async loadTaskDetail(id) {
      this.loading = true
      
      try {
        const res = await getTaskDetail(id)
        if (res.success) {
          this.task = res.data
        }
      } catch (error) {
        uni.showToast({
          title: '加载失败',
          icon: 'none'
        })
      } finally {
        this.loading = false
      }
    },
    
    async takeTask() {
      uni.showModal({
        title: '确认接单',
        content: '确定要接这个任务吗？',
        success: async (res) => {
          if (res.confirm) {
            try {
              const result = await takeTask(this.task.id)
              if (result.success) {
                uni.showToast({
                  title: '接单成功',
                  icon: 'success'
                })
                this.task = result.data
              }
            } catch (error) {
              uni.showToast({
                title: '接单失败',
                icon: 'none'
              })
            }
          }
        }
      })
    },
    
    makeCall() {
      uni.makePhoneCall({
        phoneNumber: this.task.contact_mobile,
        success: () => {
          // 记录拨号
          this.recordCall()
        }
      })
    },
    
    async recordCall() {
      try {
        await createCallLog({
          mobile: this.task.contact_mobile,
          source_type: 'task',
          source_id: this.task.id
        })
      } catch (error) {
        // 记录拨号失败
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
.task-detail-page {
  min-height: 100vh;
  background: #f8f8f8;
  padding-bottom: 120rpx;
}

.task-card {
  background: #fff;
  margin: 20rpx;
  border-radius: 16rpx;
  padding: 30rpx;
  box-shadow: 0 2rpx 12rpx rgba(0, 0, 0, 0.08);
}

.task-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20rpx;
}

.task-title {
  font-size: 36rpx;
  font-weight: bold;
  color: #333;
  flex: 1;
}

.task-status {
  padding: 6rpx 16rpx;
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
}

.task-tags {
  display: flex;
  flex-wrap: wrap;
  margin-bottom: 20rpx;
  
  .tag {
    padding: 8rpx 16rpx;
    background: #f5f5f5;
    border-radius: 8rpx;
    font-size: 24rpx;
    color: #666;
    margin-right: 12rpx;
    margin-bottom: 8rpx;
  }
}

.task-desc {
  font-size: 30rpx;
  color: #666;
  line-height: 1.6;
  margin-bottom: 30rpx;
}

.task-info, .contact-info {
  border-top: 1rpx solid #f0f0f0;
  padding-top: 20rpx;
  margin-top: 20rpx;
}

.info-item {
  display: flex;
  margin-bottom: 16rpx;
  
  .label {
    width: 120rpx;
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

.take-btn, .contact-btn {
  width: 100%;
  height: 80rpx;
  border-radius: 40rpx;
  font-size: 32rpx;
  font-weight: bold;
}

.take-btn {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
}

.contact-btn {
  background: #52c41a;
  color: #fff;
}
</style>

