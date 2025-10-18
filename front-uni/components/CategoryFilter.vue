<template>
  <view class="category-filter">
    <view class="filter-header">
      <text class="filter-title">筛选条件</text>
      <text class="filter-reset" @click="resetFilter" v-if="hasActiveFilter">重置</text>
    </view>
    
    <view class="filter-content">
      <!-- 分类筛选 -->
      <view class="filter-section">
        <view class="section-title">任务分类</view>
        <view class="category-list">
          <view 
            v-for="category in categories" 
            :key="category.code"
            class="category-item"
            :class="{ active: selectedCategory === category.code }"
            @click="selectCategory(category.code)"
          >
            <text>{{ category.name }}</text>
          </view>
        </view>
      </view>
      
      <!-- 工种标签筛选 -->
      <view class="filter-section" v-if="selectedCategory && availableTags.length > 0">
        <view class="section-title">工种标签</view>
        <view class="tag-list">
          <view 
            v-for="tag in availableTags" 
            :key="tag.code"
            class="tag-item"
            :class="{ active: selectedTags.includes(tag.code) }"
            @click="toggleTag(tag.code)"
          >
            <text>{{ tag.name }}</text>
          </view>
        </view>
      </view>
      
      <!-- 城市筛选 -->
      <view class="filter-section">
        <view class="section-title">所在城市</view>
        <view class="city-list">
          <view 
            v-for="city in hotCities" 
            :key="city.code"
            class="city-item"
            :class="{ active: selectedCity === city.code }"
            @click="selectCity(city.code)"
          >
            <text>{{ city.name }}</text>
          </view>
        </view>
      </view>
      
      <!-- 预算范围 -->
      <view class="filter-section">
        <view class="section-title">预算范围</view>
        <view class="budget-list">
          <view 
            v-for="budget in budgetRanges" 
            :key="budget.value"
            class="budget-item"
            :class="{ active: selectedBudget === budget.value }"
            @click="selectBudget(budget.value)"
          >
            <text>{{ budget.label }}</text>
          </view>
        </view>
      </view>
    </view>
    
    <view class="filter-footer">
      <view class="filter-btn cancel" @click="cancelFilter">
        <text>取消</text>
      </view>
      <view class="filter-btn confirm" @click="confirmFilter">
        <text>确定</text>
      </view>
    </view>
  </view>
</template>

<script>
import { getDictDataWithCache, getJobTagsByCategory, getHotCities } from '@/utils/dict'

export default {
  name: 'CategoryFilter',
  props: {
    value: {
      type: Object,
      default: () => ({})
    },
    visible: {
      type: Boolean,
      default: false
    }
  },
  
  data() {
    return {
      categories: [],
      hotCities: [],
      availableTags: [],
      selectedCategory: '',
      selectedTags: [],
      selectedCity: '',
      selectedBudget: '',
      budgetRanges: [
        { value: '', label: '不限' },
        { value: '0-100', label: '100元以下' },
        { value: '100-500', label: '100-500元' },
        { value: '500-1000', label: '500-1000元' },
        { value: '1000-5000', label: '1000-5000元' },
        { value: '5000+', label: '5000元以上' }
      ],
      dictData: null
    }
  },
  
  computed: {
    hasActiveFilter() {
      return this.selectedCategory || 
             this.selectedTags.length > 0 || 
             this.selectedCity || 
             this.selectedBudget
    }
  },
  
  watch: {
    value: {
      immediate: true,
      handler(newVal) {
        this.selectedCategory = newVal.category || ''
        this.selectedTags = newVal.tags || []
        this.selectedCity = newVal.city || ''
        this.selectedBudget = newVal.budget || ''
        this.updateAvailableTags()
      }
    },
    
    selectedCategory() {
      this.updateAvailableTags()
      this.selectedTags = []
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
          this.categories = this.dictData.categories
          this.hotCities = getHotCities(this.dictData)
          this.updateAvailableTags()
        }
      } catch (error) {
        // 加载筛选数据失败
      }
    },
    
    updateAvailableTags() {
      if (this.selectedCategory && this.dictData) {
        this.availableTags = getJobTagsByCategory(this.selectedCategory, this.dictData)
      } else {
        this.availableTags = []
      }
    },
    
    selectCategory(categoryCode) {
      this.selectedCategory = this.selectedCategory === categoryCode ? '' : categoryCode
    },
    
    toggleTag(tagCode) {
      const index = this.selectedTags.indexOf(tagCode)
      if (index > -1) {
        this.selectedTags.splice(index, 1)
      } else {
        this.selectedTags.push(tagCode)
      }
    },
    
    selectCity(cityCode) {
      this.selectedCity = this.selectedCity === cityCode ? '' : cityCode
    },
    
    selectBudget(budgetValue) {
      this.selectedBudget = this.selectedBudget === budgetValue ? '' : budgetValue
    },
    
    resetFilter() {
      this.selectedCategory = ''
      this.selectedTags = []
      this.selectedCity = ''
      this.selectedBudget = ''
    },
    
    cancelFilter() {
      this.$emit('cancel')
    },
    
    confirmFilter() {
      const filterData = {
        category: this.selectedCategory,
        tags: this.selectedTags,
        city: this.selectedCity,
        budget: this.selectedBudget
      }
      
      this.$emit('input', filterData)
      this.$emit('confirm', filterData)
    }
  }
}
</script>

<style lang="scss" scoped>
.category-filter {
  background: $bg-color-primary;
  border-radius: $border-radius-xl $border-radius-xl 0 0;
  max-height: 80vh;
  box-shadow: 0 -4rpx 16rpx rgba(0, 0, 0, 0.1);
  
  .filter-header {
    @include flex-between;
    padding: $spacing-lg $spacing-xl;
    border-bottom: 1rpx solid $border-color-tertiary;
    
    .filter-title {
      font-size: $font-size-xl;
      font-weight: 600;
      color: $text-color-primary;
    }
    
    .filter-reset {
      font-size: $font-size-md;
      color: $info-color;
      font-weight: 500;
      transition: all 0.3s ease;
      
      &:active {
        opacity: 0.7;
        transform: scale(0.95);
      }
    }
  }
  
  .filter-content {
    padding: $spacing-lg $spacing-xl;
    max-height: 50vh;
    overflow-y: auto;
  }
  
  .filter-section {
    margin-bottom: $spacing-xl;
    
    .section-title {
      font-size: $font-size-md;
      color: $text-color-secondary;
      margin-bottom: $spacing-md;
      font-weight: 600;
    }
    
    .category-list,
    .tag-list,
    .city-list,
    .budget-list {
      display: flex;
      flex-wrap: wrap;
      gap: $spacing-sm;
    }
    
    .category-item,
    .tag-item,
    .city-item,
    .budget-item {
      @include tag;
      padding: $spacing-sm $spacing-md;
      background: $bg-color-tertiary;
      color: $text-color-primary;
      transition: all 0.3s ease;
      
      &.active {
        @include tag-primary;
      }
      
      &:active {
        transform: scale(0.95);
      }
    }
  }
  
  .filter-footer {
    @include flex-between;
    padding: $spacing-lg $spacing-xl;
    border-top: 1rpx solid $border-color-tertiary;
    gap: $spacing-md;
    
    .filter-btn {
      flex: 1;
      height: 80rpx;
      border-radius: $border-radius-xl;
      @include flex-center;
      font-size: $font-size-xl;
      font-weight: 600;
      transition: all 0.3s ease;
      
      &:active {
        transform: scale(0.98);
      }
      
      &.cancel {
        background: $bg-color-tertiary;
        color: $text-color-secondary;
        border: 1rpx solid $border-color-primary;
        
        &:active {
          background: $bg-color-quaternary;
        }
      }
      
      &.confirm {
        @include btn-primary;
      }
    }
  }
}
