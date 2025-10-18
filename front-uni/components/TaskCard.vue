<template>
  <view class="task-card" @click="goToDetail">
    <view class="card-header">
      <view class="task-title">{{ task.title }}</view>
      <view class="task-status" :class="statusClass">{{ statusText }}</view>
    </view>
    
    <view class="card-content">
      <view class="task-info">
        <view class="info-item">
          <text class="info-label">分类：</text>
          <text class="info-value">{{ categoryName }}</text>
        </view>
        
        <view class="info-item" v-if="task.tags && task.tags.length > 0">
          <text class="info-label">标签：</text>
          <text class="info-value">{{ tagNames }}</text>
        </view>
        
        <view class="info-item">
          <text class="info-label">地址：</text>
          <text class="info-value">{{ task.address }}</text>
        </view>
        
        <view class="info-item" v-if="task.budget_min || task.budget_max">
          <text class="info-label">预算：</text>
          <text class="info-value budget">{{ budgetText }}</text>
        </view>
      </view>
      
      <view class="task-description" v-if="task.description">
        <text>{{ task.description }}</text>
      </view>
      
      <view class="task-images" v-if="task.images && task.images.length > 0">
        <image 
          v-for="(image, index) in displayImages" 
          :key="index"
          :src="image" 
          mode="aspectFill"
          @click.stop="previewImage(index)"
        />
        <view 
          v-if="task.images.length > 3" 
          class="more-images"
          @click.stop="previewImage(0)"
        >
          <text>+{{ task.images.length - 3 }}</text>
        </view>
      </view>
    </view>
    
    <view class="card-footer">
      <view class="task-meta">
        <text class="publisher">{{ task.publisher_name || '匿名用户' }}</text>
        <text class="publish-time">{{ formatTime(task.create_time) }}</text>
      </view>
      
      <view class="task-actions">
        <view class="action-btn call" @click.stop="makeCall" v-if="canCall">
          <u-icon name="phone" size="16" color="#1890ff"></u-icon>
          <text>拨号</text>
        </view>
        <view class="action-btn take" @click.stop="takeTask" v-if="canTake">
          <text>接单</text>
        </view>
      </view>
    </view>
  </view>
</template>

<script>
import { TASK_STATUS_TEXT } from '@/utils/constants'
import { getDictDataWithCache } from '@/utils/dict'
import { createCallLog } from '@/api/user'
import { takeTask } from '@/api/task'

export default {
  name: 'TaskCard',
  props: {
    task: {
      type: Object,
      required: true
    },
    showActions: {
      type: Boolean,
      default: true
    }
  },
  
  data() {
    return {
      dictData: null
    }
  },
  
  computed: {
    statusText() {
      return TASK_STATUS_TEXT[this.task.status] || '未知状态'
    },
    
    statusClass() {
      const statusMap = {
        'open': 'status-open',
        'taken': 'status-taken',
        'done': 'status-done',
        'cancelled': 'status-cancelled'
      }
      return statusMap[this.task.status] || 'status-unknown'
    },
    
    categoryName() {
      if (!this.dictData) return this.task.category || '未知分类'
      
      const category = this.dictData.categories.find(cat => cat.code === this.task.category)
      return category ? category.name : this.task.category || '未知分类'
    },
    
    tagNames() {
      if (!this.task.tags || !this.dictData) return ''
      
      const tagNames = this.task.tags.map(tagCode => {
        const category = this.dictData.categories.find(cat => cat.code === this.task.category)
        if (category) {
          const tag = category.tags.find(t => t.code === tagCode)
          return tag ? tag.name : tagCode
        }
        return tagCode
      })
      
      return tagNames.join('、')
    },
    
    budgetText() {
      if (this.task.budget_min && this.task.budget_max) {
        return `¥${this.task.budget_min} - ¥${this.task.budget_max}`
      } else if (this.task.budget_min) {
        return `¥${this.task.budget_min}起`
      } else if (this.task.budget_max) {
        return `¥${this.task.budget_max}以内`
      }
      return '面议'
    },
    
    displayImages() {
      return this.task.images ? this.task.images.slice(0, 3) : []
    },
    
    canCall() {
      return this.showActions && this.task.status === 'open' && this.task.contact_mobile
    },
    
    canTake() {
      return this.showActions && this.task.status === 'open' && this.$store.getters['user/isWorker']
    }
  },
  
  async mounted() {
    await this.loadDictData()
  },
  
  methods: {
    async loadDictData() {
      try {
        this.dictData = await getDictDataWithCache()
      } catch (error) {
        // 加载字典数据失败
      }
    },
    
    formatTime(timeStr) {
      if (!timeStr) return ''
      
      const time = new Date(timeStr)
      const now = new Date()
      const diff = now - time
      
      const minute = 60 * 1000
      const hour = 60 * minute
      const day = 24 * hour
      
      if (diff < minute) {
        return '刚刚'
      } else if (diff < hour) {
        return `${Math.floor(diff / minute)}分钟前`
      } else if (diff < day) {
        return `${Math.floor(diff / hour)}小时前`
      } else if (diff < 7 * day) {
        return `${Math.floor(diff / day)}天前`
      } else {
        return time.toLocaleDateString()
      }
    },
    
    goToDetail() {
      uni.navigateTo({
        url: `/pages/task/detail?id=${this.task.id}`
      })
    },
    
    previewImage(index) {
      if (!this.task.images) return
      
      uni.previewImage({
        urls: this.task.images,
        current: index
      })
    },
    
    async makeCall() {
      if (!this.task.contact_mobile) {
        uni.showToast({
          title: '联系方式不可用',
          icon: 'none'
        })
        return
      }
      
      try {
        // 记录拨号
        await createCallLog({
          mobile: this.task.contact_mobile,
          source_type: 'task',
          source_id: this.task.id
        })
        
        // 拨打电话
        uni.makePhoneCall({
          phoneNumber: this.task.contact_mobile,
          success: () => {
            // 拨号成功
          },
          fail: (error) => {
            uni.showToast({
              title: '拨号失败',
              icon: 'none'
            })
          }
        })
      } catch (error) {
        // 记录拨号失败
        // 即使记录失败也允许拨号
        uni.makePhoneCall({
          phoneNumber: this.task.contact_mobile
        })
      }
    },
    
    async takeTask() {
      if (!this.$store.getters['user/isLoggedIn']) {
        uni.navigateTo({
          url: '/pages/auth/login'
        })
        return
      }
      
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
                
                // 更新任务状态
                this.$emit('task-updated', {
                  ...this.task,
                  status: 'taken',
                  taker: this.$store.getters['user/userId']
                })
              }
            } catch (error) {
              uni.showToast({
                title: error.message || '接单失败',
                icon: 'none'
              })
            }
          }
        }
      })
    }
  }
}
</script>

<style lang="scss" scoped>
.task-card {
  background: #fff;
  border-radius: 8rpx;
  padding: 20rpx;
  margin-bottom: 20rpx;
  box-shadow: 0 2rpx 8rpx rgba(0, 0, 0, 0.1);
  
  .card-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    margin-bottom: 16rpx;
    
    .task-title {
      flex: 1;
      font-size: 32rpx;
      font-weight: bold;
      color: #333;
      margin-right: 20rpx;
    }
    
    .task-status {
      padding: 4rpx 12rpx;
      border-radius: 4rpx;
      font-size: 24rpx;
      
      &.status-open {
        background: #e6f7ff;
        color: #1890ff;
      }
      
      &.status-taken {
        background: #f6ffed;
        color: #52c41a;
      }
      
      &.status-done {
        background: #f6ffed;
        color: #52c41a;
      }
      
      &.status-cancelled {
        background: #fff2f0;
        color: #f5222d;
      }
    }
  }
  
  .card-content {
    margin-bottom: 20rpx;
    
    .task-info {
      margin-bottom: 16rpx;
      
      .info-item {
        display: flex;
        align-items: center;
        margin-bottom: 12rpx;
        font-size: 28rpx;
        
        .info-label {
          color: #999;
          min-width: 100rpx;
        }
        
        .info-value {
          color: #333;
          flex: 1;
          
          &.budget {
            color: #ff6b35;
            font-weight: bold;
          }
        }
      }
    }
    
    .task-description {
      margin-bottom: 16rpx;
      font-size: 28rpx;
      color: #666;
      line-height: 1.5;
    }
    
    .task-images {
      display: flex;
      gap: 12rpx;
      margin-bottom: 16rpx;
      
      image {
        width: 100rpx;
        height: 100rpx;
        border-radius: 4rpx;
        object-fit: cover;
      }
      
      .more-images {
        width: 100rpx;
        height: 100rpx;
        background: #f5f5f5;
        border-radius: 4rpx;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 24rpx;
        color: #999;
      }
    }
  }
  
  .card-footer {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding-top: 20rpx;
    border-top: 1rpx solid #f0f0f0;
    
    .task-meta {
      flex: 1;
      
      .publisher {
        font-size: 28rpx;
        color: #333;
        margin-bottom: 8rpx;
      }
      
      .publish-time {
        font-size: 24rpx;
        color: #999;
      }
    }
    
    .task-actions {
      display: flex;
      gap: 20rpx;
      
      .action-btn {
        display: flex;
        align-items: center;
        justify-content: center;
        padding: 12rpx 20rpx;
        border-radius: 4rpx;
        font-size: 28rpx;
        
        &.call {
          background: #e6f7ff;
          color: #1890ff;
          border: 1rpx solid #91d5ff;
        }
        
        &.take {
          background: #007aff;
          color: #fff;
        }
      }
    }
  }
}
</style>
