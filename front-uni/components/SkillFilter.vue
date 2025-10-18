<template>
  <view class="skill-filter" @click.stop>
    <view class="filter-header">
      <text class="filter-title">技能筛选</text>
      <text class="filter-reset" @click="resetFilter" v-if="hasActiveFilter">重置</text>
    </view>
    
    <view class="filter-content">
      <!-- 技能分类筛选 -->
      <view class="filter-section" v-for="category in skillCategories" :key="category.code">
        <view class="section-title">{{ category.name }}</view>
        <view class="skill-list">
          <view 
            v-for="skill in category.skills" 
            :key="skill.code"
            class="skill-item"
            :class="{ active: selectedSkills.includes(skill.code) }"
            @click.stop="toggleSkill(skill.code)"
          >
            <text>{{ skill.name }}</text>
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
import { getDictDataWithCache } from '@/utils/dict'

export default {
  name: 'SkillFilter',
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
      skillCategories: [
        {
          code: 'decoration',
          name: '装修类',
          skills: [
            { code: 'painting', name: '油漆工' },
            { code: 'tiling', name: '瓦工' },
            { code: 'carpentry', name: '木工' },
            { code: 'plumbing', name: '水电工' },
            { code: 'flooring', name: '地板工' },
            { code: 'ceiling', name: '吊顶工' }
          ]
        },
        {
          code: 'advertising',
          name: '广告类',
          skills: [
            { code: 'lightsign', name: '发光字安装' },
            { code: 'lightbox', name: '灯箱安装' },
            { code: 'banner', name: '横幅安装' },
            { code: 'poster', name: '海报张贴' },
            { code: 'signboard', name: '招牌制作' },
            { code: 'neon', name: '霓虹灯安装' }
          ]
        },
        {
          code: 'household',
          name: '家居类',
          skills: [
            { code: 'cleaning', name: '保洁' },
            { code: 'moving', name: '搬家' },
            { code: 'repair', name: '维修' },
            { code: 'assembly', name: '组装' },
            { code: 'delivery', name: '配送' },
            { code: 'gardening', name: '园艺' }
          ]
        },
        {
          code: 'other',
          name: '其他类',
          skills: [
            { code: 'security', name: '安保' },
            { code: 'catering', name: '餐饮' },
            { code: 'logistics', name: '物流' },
            { code: 'sales', name: '销售' },
            { code: 'service', name: '服务' },
            { code: 'temporary', name: '临时工' }
          ]
        }
      ],
      selectedSkills: [],
      dictData: null
    }
  },
  
  computed: {
    hasActiveFilter() {
      return this.selectedSkills.length > 0
    }
  },
  
  watch: {
    value: {
      immediate: true,
      handler(newVal) {
        this.selectedSkills = newVal.skills || []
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
      } catch (error) {
        // 加载筛选数据失败
      }
    },
    
    toggleSkill(skillCode) {
      const index = this.selectedSkills.indexOf(skillCode)
      if (index > -1) {
        this.selectedSkills.splice(index, 1)
      } else {
        this.selectedSkills.push(skillCode)
      }
    },
    
    resetFilter() {
      this.selectedSkills = []
    },
    
    cancelFilter() {
      this.$emit('cancel')
    },
    
    confirmFilter() {
      const filterData = {
        skills: this.selectedSkills
      }
      
      this.$emit('input', filterData)
      this.$emit('confirm', filterData)
    }
  }
}
</script>

<style lang="scss" scoped>
.skill-filter {
  background: #fff;
  border-radius: 20rpx 20rpx 0 0;
  max-height: 80vh;
  box-shadow: 0 -4rpx 16rpx rgba(0, 0, 0, 0.1);
  
  .filter-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 30rpx 40rpx;
    border-bottom: 1rpx solid #f0f0f0;
    
    .filter-title {
      font-size: 32rpx;
      font-weight: bold;
      color: #333;
    }
    
    .filter-reset {
      font-size: 28rpx;
      color: #1890ff;
      font-weight: 500;
      transition: all 0.3s ease;
      
      &:active {
        opacity: 0.7;
        transform: scale(0.95);
      }
    }
  }
  
  .filter-content {
    padding: 30rpx 40rpx;
    max-height: 50vh;
    overflow-y: auto;
  }
  
  .filter-section {
    margin-bottom: 40rpx;
    
    .section-title {
      font-size: 28rpx;
      color: #666;
      margin-bottom: 20rpx;
      font-weight: bold;
    }
    
    .skill-list {
      display: flex;
      flex-wrap: wrap;
      gap: 20rpx;
    }
    
    .skill-item {
      padding: 20rpx 30rpx;
      background: #f8f8f8;
      border-radius: 8rpx;
      font-size: 28rpx;
      color: #333;
      transition: all 0.3s ease;
      
      &.active {
        background: #e6f7ff;
        color: #1890ff;
      }
      
      &:active {
        transform: scale(0.95);
      }
    }
  }
  
  .filter-footer {
    display: flex;
    justify-content: space-between;
    padding: 30rpx 40rpx;
    border-top: 1rpx solid #f0f0f0;
    gap: 20rpx;
    
    .filter-btn {
      flex: 1;
      height: 80rpx;
      border-radius: 40rpx;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 32rpx;
      font-weight: bold;
      transition: all 0.3s ease;
      
      &:active {
        transform: scale(0.98);
      }
      
      &.cancel {
        background: #f8f8f8;
        color: #666;
        border: 1rpx solid #e0e0e0;
        
        &:active {
          background: #f0f0f0;
        }
      }
      
      &.confirm {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: #fff;
      }
    }
  }
}
</style>
