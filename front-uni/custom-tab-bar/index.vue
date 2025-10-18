<template>
  <view class="custom-tab-bar">
    <view 
      v-for="(item, index) in list" 
      :key="index"
      class="tab-item"
      :class="{ active: selected === index }"
      @click="switchTab(index)"
    >
      <text 
        class="tab-icon"
        :style="{ color: selected === index ? selectedColor : color }"
      >
        {{ getIconUnicode(index) }}
      </text>
      <text 
        class="tab-text"
        :style="{ color: selected === index ? selectedColor : color }"
      >
        {{ item.text }}
      </text>
    </view>
  </view>
</template>

<script>
import { 
  getGlobalTabBarState, 
  updateGlobalTabBarState, 
  addTabBarListener, 
  switchTabBar,
  updateSelectedByCurrentPage 
} from '@/utils/tabBarState'

export default {
  name: 'CustomTabBar',
  data() {
    return {
      // 从全局状态初始化
      ...getGlobalTabBarState()
    }
  },
  
  methods: {
    getIconUnicode(index) {
      const iconMap = {
        0: '🏠',      // 首页 - 房子
        1: '🏪',      // 门店 - 商店
        2: '📢',      // 公告 - 喇叭
        3: '👤'       // 我的 - 用户
      }
      return iconMap[index] || '🏠'
    },
    
    switchTab(index) {
      switchTabBar(index)
    }
  },
  
  onLoad() {
    // 添加全局状态监听器
    this.unsubscribe = addTabBarListener((newState, oldState) => {
      // 更新本地状态
      this.selected = newState.selected
      this.isSwitching = newState.isSwitching
    })
    
    // 初始化状态
    updateSelectedByCurrentPage()
  },
  
  onShow() {
    // 确保状态正确
    updateSelectedByCurrentPage()
  },
  
  onUnload() {
    // 移除监听器
    if (this.unsubscribe) {
      this.unsubscribe()
    }
  }
}
</script>

<style lang="scss" scoped>
.custom-tab-bar {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  height: 100rpx;
  background-color: #ffffff;
  border-top: 1rpx solid #e8e8e8;
  display: flex;
  z-index: 999;
  box-shadow: 0 -2rpx 8rpx rgba(0, 0, 0, 0.1);
  
  .tab-item {
    flex: 1;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 4px 0;
    
    &.active {
      .tab-text {
        color: #007aff;
        font-weight: bold;
      }
    }
    
    .tab-icon {
      font-size: 20px;
      margin-bottom: 2px;
    }
    
    .tab-text {
      font-size: 10px;
    }
  }
}

/* 为页面内容添加底部间距，避免被tabBar遮挡 */
.page-content {
  padding-bottom: 100rpx;
}
</style>