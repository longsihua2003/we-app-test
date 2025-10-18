<template>
  <view class="store-list-page page-content">
    <view class="filter-bar">
      <city-picker 
        :value="currentCity" 
        placeholder="选择城市"
        @change="onCityChange"
      />
      
      <view class="filter-item" @click="showSkillFilter">
        <u-icon name="setting" size="16" color="#667eea"></u-icon>
        <text>{{ getSkillDisplayText() }}</text>
        <u-icon name="arrow-down" size="14" color="#999"></u-icon>
      </view>
    </view>
    
    <view class="store-list">
      <view 
        v-for="store in storeList" 
        :key="store.id"
        class="store-card"
        @click="goToDetail(store.id)"
      >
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
        
        <view class="store-footer">
          <text class="location">{{ store.city_name }}</text>
          <text class="complaint-count">投诉 {{ store.complaint_count }} 次</text>
        </view>
      </view>
      
      <view v-if="!loading && storeList.length === 0" class="empty-state">
        <text>暂无认证门店</text>
      </view>
      
      <view v-if="loading" class="loading">
        <text>加载中...</text>
      </view>
    </view>
    
    <view class="float-btn" @click="goToCertification">
      <u-icon name="plus" size="20" color="#fff"></u-icon>
      <text>申请认证</text>
    </view>
    
    <!-- 技能筛选弹窗 -->
    <view v-if="showSkillFilterPopup" class="popup-mask" @click="hideSkillFilter">
      <skill-filter 
        :value="filterData"
        @confirm="onFilterConfirm"
        @cancel="hideSkillFilter"
        @click.stop
      />
    </view>
    
    <!-- 自定义tabBar -->
    <custom-tab-bar />
  </view>
</template>

<script>
import { getStoreList } from '@/api/store'
import CustomTabBar from '@/custom-tab-bar/index.vue'
import CityPicker from '@/components/CityPicker.vue'
import SkillFilter from '@/components/SkillFilter.vue'

export default {
  components: {
    CustomTabBar,
    CityPicker,
    SkillFilter
  },
  data() {
    return {
      storeList: [],
      loading: false,
      currentCity: '',
      currentSkill: '',
      filterData: {
        skills: []
      },
      showSkillFilterPopup: false,
      page: 1,
      hasMore: true
    }
  },
  
  onLoad() {
    this.loadStores()
  },
  
  onShow() {
    // 确保tabbar状态正确
    const { updateSelectedByCurrentPage } = require('@/utils/tabBarState')
    updateSelectedByCurrentPage()
  },
  
  onPullDownRefresh() {
    this.page = 1
    this.hasMore = true
    this.loadStores(true)
  },
  
  onReachBottom() {
    if (this.hasMore && !this.loading) {
      this.page++
      this.loadStores()
    }
  },
  
  methods: {
    async loadStores(refresh = false) {
      this.loading = true
      
      try {
        const params = {
          page: this.page,
          size: 20
        }
        
        // 添加筛选条件
        if (this.currentCity) {
          params.city = this.currentCity
        }
        if (this.filterData.skills && this.filterData.skills.length > 0) {
          params.skills = this.filterData.skills.join(',')
        }
        
        const res = await getStoreList(params)
        
        if (res.success) {
          if (refresh) {
            this.storeList = res.data.results || []
          } else {
            this.storeList = [...this.storeList, ...(res.data.results || [])]
          }
          
          this.hasMore = !!res.data.next
        }
      } catch (error) {
        // 加载门店失败
      } finally {
        this.loading = false
        uni.stopPullDownRefresh()
      }
    },
    
    onCityChange(city) {
      this.currentCity = city.code
      this.page = 1
      this.hasMore = true
      this.loadStores(true)
    },
    
    showSkillFilter() {
      this.showSkillFilterPopup = true
    },
    
    hideSkillFilter() {
      this.showSkillFilterPopup = false
    },
    
    onFilterConfirm(filterData) {
      this.filterData = filterData
      this.page = 1
      this.hasMore = true
      this.loadStores(true)
      this.hideSkillFilter()
    },
    
    getSkillDisplayText() {
      if (this.filterData.skills && this.filterData.skills.length > 0) {
        return `已选${this.filterData.skills.length}项技能`
      }
      return '选择技能'
    },
    
    goToDetail(id) {
      uni.navigateTo({
        url: `/pages/store/detail?id=${id}`
      })
    },
    
    goToCertification() {
      uni.navigateTo({
        url: '/pages/store/certification'
      })
    }
  }
}
</script>

<style lang="scss" scoped>
.store-list-page {
  min-height: 100vh;
  background: #f8f8f8;
  padding-bottom: 120rpx;
}

.filter-bar {
  background: #fff;
  padding: 20rpx;
  display: flex;
  justify-content: space-around;
  position: sticky;
  top: 0;
  z-index: 10;
}

.filter-item {
  display: flex;
  align-items: center;
  padding: 15rpx 25rpx;
  background: #f8f9fa;
  border-radius: 25rpx;
  gap: 10rpx;
  flex: 1;
  margin: 0 10rpx;
  
  text {
    font-size: 28rpx;
    color: #333;
  }
}

.store-list {
  padding: 20rpx;
}

.store-card {
  background: #fff;
  border-radius: 16rpx;
  padding: 24rpx;
  margin-bottom: 20rpx;
  box-shadow: 0 2rpx 12rpx rgba(0, 0, 0, 0.08);
}

.store-header {
  display: flex;
  align-items: center;
  margin-bottom: 16rpx;
}

.store-avatar {
  width: 80rpx;
  height: 80rpx;
  border-radius: 50%;
  margin-right: 20rpx;
}

.store-info {
  flex: 1;
}

.store-name {
  font-size: 32rpx;
  font-weight: bold;
  color: #333;
  display: block;
  margin-bottom: 8rpx;
}

.store-status {
  padding: 4rpx 12rpx;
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
  margin-bottom: 16rpx;
  
  .skill-tag {
    padding: 6rpx 12rpx;
    background: #e6f7ff;
    border-radius: 6rpx;
    font-size: 24rpx;
    color: #1890ff;
    margin-right: 12rpx;
    margin-bottom: 8rpx;
  }
}

.store-desc {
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

.store-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 24rpx;
  color: #999;
}

.location {
  color: #1890ff;
}

.complaint-count {
  color: #f56c6c;
}

.float-btn {
  position: fixed;
  right: 40rpx;
  bottom: 120rpx;
  padding: 20rpx 30rpx;
  border-radius: 50rpx;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10rpx;
  box-shadow: 0 8rpx 20rpx rgba(102, 126, 234, 0.4);
  z-index: 100;
  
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

/* 弹窗遮罩 */
.popup-mask {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  z-index: 10000;
  display: flex;
  align-items: flex-end;
  padding-bottom: 100rpx; /* 为底部导航栏留出空间 */
}
</style>

