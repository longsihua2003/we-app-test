<template>
  <view class="task-list-page">
    <view class="filter-bar">
      <view class="filter-item" @click="showCityPicker">
        <text>{{ getCityDisplayText() }}</text>
        <text class="arrow">▼</text>
      </view>
      
      <view class="filter-item" @click="showCategoryFilter">
        <text>{{ getCategoryDisplayText() }}</text>
        <text class="arrow">▼</text>
      </view>
    </view>
    
    <view class="task-list">
      <TaskCard 
        v-for="task in taskList" 
        :key="task.id"
        :task="task"
        @task-updated="onTaskUpdated"
      />
      
      <view v-if="!loading && taskList.length === 0" class="empty-state">
        <text>暂无任务</text>
      </view>
      
      <view v-if="loading" class="loading">
        <text>加载中...</text>
      </view>
    </view>
    
    <!-- 城市选择器 -->
    <CityPicker 
      ref="cityPicker"
      v-model="currentCity"
      @change="onCityChange"
    />
    
    <!-- 分类筛选器 -->
    <view v-if="showCategoryFilterPopup" class="popup-mask" @click="hideCategoryFilter">
      <CategoryFilter 
        v-model="filterData"
        @confirm="onFilterConfirm"
        @cancel="hideCategoryFilter"
      />
    </view>
  </view>
</template>

<script>
import { getTaskList } from '@/api/task'
import TaskCard from '@/components/TaskCard.vue'
import CityPicker from '@/components/CityPicker.vue'
import CategoryFilter from '@/components/CategoryFilter.vue'
import { getDictDataWithCache, getCityByCode } from '@/utils/dict'

export default {
  components: {
    TaskCard,
    CityPicker,
    CategoryFilter
  },
  
  data() {
    return {
      taskList: [],
      loading: false,
      currentCity: '',
      currentCityName: '',
      currentCategory: '',
      currentCategoryName: '',
      filterData: {},
      showCategoryFilterPopup: false,
      page: 1,
      hasMore: true,
      dictData: null
    }
  },
  
  async onLoad(options) {
    // 处理页面参数
    if (options.type) {
      this.handlePageType(options.type)
    }
    
    await this.loadDictData()
    this.loadTasks()
  },
  
  onPullDownRefresh() {
    this.page = 1
    this.hasMore = true
    this.loadTasks(true)
  },
  
  onReachBottom() {
    if (this.hasMore && !this.loading) {
      this.page++
      this.loadTasks()
    }
  },
  
  methods: {
    async loadDictData() {
      try {
        this.dictData = await getDictDataWithCache()
        this.updateCurrentNames()
      } catch (error) {
        // 加载字典数据失败
      }
    },
    
    updateCurrentNames() {
      if (this.dictData) {
        // 更新城市名称
        if (this.currentCity) {
          const city = getCityByCode(this.currentCity, this.dictData)
          this.currentCityName = city ? city.name : ''
        }
        
        // 更新分类名称
        if (this.currentCategory) {
          const category = this.dictData.categories.find(cat => cat.code === this.currentCategory)
          this.currentCategoryName = category ? category.name : ''
        }
      }
    },
    
    handlePageType(type) {
      // 根据页面类型设置不同的筛选条件
      switch (type) {
        case 'my_published':
          // 我发布的任务
          break
        case 'my_taken':
          // 我接的任务
          break
        default:
          break
      }
    },
    
    async loadTasks(refresh = false) {
      this.loading = true
      
      try {
        const params = {
          page: this.page,
          size: 20
        }
        
        // 添加筛选条件
        if (this.currentCity) {
          params.city_code = this.currentCity
        }
        if (this.currentCategory) {
          params.category = this.currentCategory
        }
        if (this.filterData.tags && this.filterData.tags.length > 0) {
          params.tags = this.filterData.tags.join(',')
        }
        if (this.filterData.budget) {
          params.budget = this.filterData.budget
        }
        
        const res = await getTaskList(params)
        
        if (res.success) {
          if (refresh) {
            this.taskList = res.data.results || []
          } else {
            this.taskList = [...this.taskList, ...(res.data.results || [])]
          }
          
          this.hasMore = !!res.data.next
        }
      } catch (error) {
        uni.showToast({
          title: '加载失败',
          icon: 'none'
        })
      } finally {
        this.loading = false
        uni.stopPullDownRefresh()
      }
    },
    
    showCityPicker() {
      this.$refs.cityPicker.showPicker()
    },
    
    onCityChange(city) {
      this.currentCity = city.code
      this.currentCityName = city.name
      this.page = 1
      this.hasMore = true
      this.loadTasks(true)
    },
    
    showCategoryFilter() {
      this.showCategoryFilterPopup = true
    },
    
    hideCategoryFilter() {
      this.showCategoryFilterPopup = false
    },
    
    onFilterConfirm(filterData) {
      this.filterData = filterData
      this.currentCategory = filterData.category
      this.updateCurrentNames()
      this.page = 1
      this.hasMore = true
      this.loadTasks(true)
      this.hideCategoryFilter()
    },
    
    onTaskUpdated(updatedTask) {
      // 更新任务列表中的任务
      const index = this.taskList.findIndex(task => task.id === updatedTask.id)
      if (index > -1) {
        this.taskList.splice(index, 1, updatedTask)
      }
    },
    
    getCityDisplayText() {
      return this.currentCityName || '选择城市'
    },
    
    getCategoryDisplayText() {
      if (this.currentCategoryName) {
        return this.currentCategoryName
      }
      if (this.filterData.tags && this.filterData.tags.length > 0) {
        return `已选${this.filterData.tags.length}个标签`
      }
      if (this.filterData.budget) {
        return '已选预算'
      }
      return '选择分类'
    }
  }
}
</script>

<style lang="scss" scoped>
.task-list-page {
  min-height: 100vh;
  background: #f8f8f8;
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
  padding: 10rpx 20rpx;
  background: #f5f5f5;
  border-radius: 8rpx;
  
  .arrow {
    margin-left: 10rpx;
    font-size: 24rpx;
    color: #999;
  }
}

.task-list {
  padding: 20rpx;
}

.task-card {
  background: #fff;
  border-radius: 16rpx;
  padding: 24rpx;
  margin-bottom: 20rpx;
  box-shadow: 0 2rpx 12rpx rgba(0, 0, 0, 0.08);
}

.task-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16rpx;
}

.task-title {
  font-size: 32rpx;
  font-weight: bold;
  color: #333;
  flex: 1;
}

.task-status {
  padding: 4rpx 12rpx;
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
  margin-bottom: 16rpx;
  
  .tag {
    padding: 6rpx 12rpx;
    background: #f5f5f5;
    border-radius: 6rpx;
    font-size: 24rpx;
    color: #666;
    margin-right: 12rpx;
    margin-bottom: 8rpx;
  }
}

.task-desc {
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

.task-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 24rpx;
  color: #999;
}

.budget {
  .label {
    color: #999;
  }
  
  .amount {
    color: #f56c6c;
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

