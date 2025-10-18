<template>
  <view class="city-picker">
    <view class="picker-trigger" @click="showPicker">
      <text class="picker-text">{{ selectedCityName || placeholder }}</text>
      <text class="picker-arrow">▼</text>
    </view>
    
    <!-- 使用条件渲染的弹窗 -->
    <view v-if="showPopup" class="popup-mask" @click="hidePicker">
      <view class="city-picker-popup" @click.stop>
        <view class="popup-header">
          <text class="popup-title">选择城市</text>
          <text class="popup-close" @click="hidePicker">×</text>
        </view>
        
        <view class="popup-content">
          <!-- 热门城市 -->
          <view class="city-section" v-if="hotCities.length > 0">
            <view class="section-title">热门城市</view>
            <view class="city-grid">
              <view 
                v-for="city in hotCities" 
                :key="city.code"
                class="city-item hot"
                :class="{ active: selectedCityCode === city.code }"
                @click="selectCity(city)"
              >
                <text>{{ city.name }}</text>
              </view>
            </view>
          </view>
          
          <!-- 省份列表 -->
          <view class="province-section">
            <view class="section-title">按省份选择</view>
            <view class="province-list">
              <template v-for="province in provinces">
                <view 
                  :key="province"
                  class="province-item"
                  :class="{ active: selectedProvince === province }"
                  @click="selectProvince(province)"
                >
                  <text>{{ province }}</text>
                  <text class="province-arrow" v-if="selectedProvince === province">▼</text>
                </view>
                
                <!-- 城市二级列表 -->
                <view 
                  v-if="selectedProvince === province && provinceCities.length > 0" 
                  :key="`cities-${province}`"
                  class="city-sub-list"
                >
                  <view class="city-grid">
                    <view 
                      v-for="city in provinceCities" 
                      :key="city.code"
                      class="city-item"
                      :class="{ active: selectedCityCode === city.code }"
                      @click="selectCity(city)"
                    >
                      <text>{{ city.name }}</text>
                    </view>
                  </view>
                </view>
              </template>
            </view>
          </view>
        </view>
      </view>
    </view>
  </view>
</template>

<script>
import { getDictDataWithCache, getHotCities, getCitiesByProvince } from '@/utils/dict'
import { PROVINCES } from '@/utils/constants'

export default {
  name: 'CityPicker',
  props: {
    value: {
      type: String,
      default: ''
    },
    placeholder: {
      type: String,
      default: '请选择城市'
    },
    showHotCities: {
      type: Boolean,
      default: true
    }
  },
  
  data() {
    return {
      selectedCityCode: '',
      selectedCityName: '',
      selectedProvince: '',
      hotCities: [],
      provinces: PROVINCES,
      provinceCities: [],
      dictData: null,
      showPopup: false
    }
  },
  
  watch: {
    value: {
      immediate: true,
      handler(newVal) {
        this.selectedCityCode = newVal
        this.updateSelectedCityName()
      }
    }
  },
  
  async mounted() {
    await this.loadDictData()
  },
  
  methods: {
    async loadDictData() {
      try {
        this.dictData = await getDictDataWithCache()
        if (this.dictData) {
          this.hotCities = getHotCities(this.dictData)
          this.updateSelectedCityName()
        }
      } catch (error) {
        // 加载城市数据失败
      }
    },
    
    updateSelectedCityName() {
      if (this.selectedCityCode && this.dictData) {
        const city = this.dictData.cities.find(c => c.code === this.selectedCityCode)
        this.selectedCityName = city ? city.name : ''
      } else {
        this.selectedCityName = ''
      }
    },
    
    showPicker() {
      this.showPopup = true
    },
    
    hidePicker() {
      this.showPopup = false
    },
    
    selectProvince(province) {
      if (this.selectedProvince === province) {
        this.selectedProvince = ''
        this.provinceCities = []
      } else {
        this.selectedProvince = province
        this.provinceCities = getCitiesByProvince(province, this.dictData)
      }
    },
    
    selectCity(city) {
      this.selectedCityCode = city.code
      this.selectedCityName = city.name
      this.selectedProvince = ''
      this.provinceCities = []
      
      this.$emit('input', city.code)
      this.$emit('change', city)
      
      this.hidePicker()
    }
  }
}
</script>

<style lang="scss" scoped>
.city-picker {
  .picker-trigger {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 20rpx 0;
    font-size: 28rpx;
    color: #333;
    border-bottom: 1rpx solid #f0f0f0;
    
    .picker-text {
      flex: 1;
      color: #333;
      
      &:empty::before {
        content: attr(data-placeholder);
        color: #999;
      }
    }
    
    .picker-arrow {
      color: #999;
      font-size: 24rpx;
      margin-left: 20rpx;
    }
  }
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

.city-picker-popup {
  background: #fff;
  border-radius: 20rpx 20rpx 0 0;
  max-height: 80vh;
  
  .popup-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 30rpx 40rpx;
    border-bottom: 1rpx solid #f0f0f0;
    
    .popup-title {
      font-size: 32rpx;
      font-weight: bold;
      color: #333;
    }
    
    .popup-close {
      font-size: 40rpx;
      color: #999;
      width: 60rpx;
      height: 60rpx;
      display: flex;
      align-items: center;
      justify-content: center;
    }
  }
  
  .popup-content {
    padding: 30rpx 40rpx;
    max-height: 60vh;
    overflow-y: auto;
  }
}

.city-section {
  margin-bottom: 40rpx;
  
  .section-title {
    font-size: 28rpx;
    color: #666;
    margin-bottom: 20rpx;
    font-weight: bold;
  }
  
  .section-tip {
    font-size: 24rpx;
    color: #999;
    margin-bottom: 20rpx;
    font-style: italic;
  }
  
  .city-grid {
    display: flex;
    flex-wrap: wrap;
    gap: 20rpx;
    
    .city-item {
      padding: 20rpx 30rpx;
      background: #f8f8f8;
      border-radius: 8rpx;
      font-size: 28rpx;
      color: #333;
      transition: all 0.3s;
      
      &.hot {
        background: #fff2e8;
        color: #fa8c16;
      }
      
      &.active {
        background: #e6f7ff;
        color: #1890ff;
      }
    }
  }
  
  .city-list {
    display: flex;
    flex-direction: column;
    gap: 10rpx;
    
    .city-item {
      padding: 25rpx 30rpx;
      background: #f8f8f8;
      border-radius: 8rpx;
      font-size: 28rpx;
      color: #333;
      transition: all 0.3s;
      
      &.active {
        background: #e6f7ff;
        color: #1890ff;
      }
    }
  }
}

.province-section {
  margin-bottom: 40rpx;
  
  .section-title {
    font-size: 28rpx;
    color: #666;
    margin-bottom: 20rpx;
    font-weight: bold;
  }
  
  .section-tip {
    font-size: 24rpx;
    color: #999;
    margin-bottom: 20rpx;
    font-style: italic;
  }
  
  .province-list {
    display: flex;
    flex-direction: column;
    gap: 10rpx;
    
    .province-item {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 25rpx 30rpx;
      background: #f8f8f8;
      border-radius: 8rpx;
      font-size: 28rpx;
      color: #333;
      transition: all 0.3s;
      
      &.active {
        background: #e6f7ff;
        color: #1890ff;
      }
      
      .province-arrow {
        font-size: 24rpx;
        color: #1890ff;
      }
    }
    
    .city-sub-list {
      margin-left: 40rpx;
      margin-top: 20rpx;
      margin-bottom: 20rpx;
      
      .city-grid {
        display: flex;
        flex-wrap: wrap;
        gap: 15rpx;
        
        .city-item {
          padding: 15rpx 25rpx;
          background: #f0f8ff;
          border-radius: 6rpx;
          font-size: 26rpx;
          color: #333;
          transition: all 0.3s;
          border: 1rpx solid #e6f7ff;
          
          &.active {
            background: #e6f7ff;
            color: #1890ff;
            border-color: #1890ff;
          }
          
          &:active {
            transform: scale(0.95);
          }
        }
      }
    }
  }
}
</style>
