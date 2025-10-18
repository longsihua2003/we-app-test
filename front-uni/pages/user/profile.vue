<template>
  <view class="profile-page">
    <view class="profile-card">
      <view class="avatar-section">
        <image class="avatar" :src="userInfo.avatar || '/static/images/default-avatar.png'" mode="aspectFill"></image>
        <view class="avatar-btn" @click="changeAvatar">
          <text>更换头像</text>
        </view>
      </view>
      
      <view class="form-section">
        <view class="form-item">
          <text class="label">昵称</text>
          <input 
            v-model="formData.nickname" 
            placeholder="请输入昵称"
            maxlength="20"
          />
        </view>
        
        <view class="form-item">
          <text class="label">手机号</text>
          <view class="mobile-display">
            <text>{{ userInfo.mobile_display || '未绑定' }}</text>
            <text class="bind-btn" @click="bindMobile" v-if="!userInfo.mobile">绑定</text>
          </view>
        </view>
        
        <view class="form-item">
          <text class="label">角色</text>
          <picker @change="onRoleChange" :value="roleIndex" :range="roles">
            <view class="picker">
              {{ roles[roleIndex] }}
              <text class="arrow">▼</text>
            </view>
          </picker>
        </view>
        
        <view class="form-item">
          <text class="label">所在城市</text>
          <picker @change="onCityChange" :value="cityIndex" :range="cities">
            <view class="picker">
              {{ cities[cityIndex] }}
              <text class="arrow">▼</text>
            </view>
          </picker>
        </view>
      </view>
    </view>
    
    <view class="save-btn" @click="saveProfile">
      <text>保存修改</text>
    </view>
  </view>
</template>

<script>
import { updateUserInfo, changeUserRole } from '@/api/user'
import { chooseAvatar } from '@/utils/auth'

export default {
  data() {
    return {
      formData: {
        nickname: '',
        city_code: '110100'
      },
      roles: ['雇主', '工人', '双重角色'],
      roleIndex: 0,
      cities: ['北京市', '上海市', '广州市', '深圳市', '杭州市', '南京市'],
      cityIndex: 0,
      loading: false
    }
  },
  
  computed: {
    userInfo() {
      return this.$store.getters['user/userInfo'] || {}
    },
    isLoading() {
      return this.$store.getters['user/loading']
    }
  },
  
  onLoad() {
    this.initFormData()
  },
  
  methods: {
    initFormData() {
      this.formData.nickname = this.userInfo.nickname || ''
      this.formData.city_code = this.userInfo.city_code || '110100'
      
      // 设置角色索引
      const roleMap = { 'employer': 0, 'worker': 1, 'both': 2 }
      this.roleIndex = roleMap[this.userInfo.role] || 0
      
      // 设置城市索引
      const cityMap = { '110100': 0, '310100': 1, '440100': 2, '440300': 3, '330100': 4, '320100': 5 }
      this.cityIndex = cityMap[this.formData.city_code] || 0
    },
    
    async changeAvatar() {
      try {
        const avatarPath = await chooseAvatar()
        // TODO: 上传头像到服务器
        uni.showToast({
          title: '头像上传功能开发中',
          icon: 'none'
        })
      } catch (error) {
        // 选择头像失败
      }
    },
    
    bindMobile() {
      uni.navigateTo({
        url: '/pages/auth/bind-mobile'
      })
    },
    
    onRoleChange(e) {
      this.roleIndex = e.detail.value
      const codes = ['employer', 'worker', 'both']
      const newRole = codes[e.detail.value]
      
      // 如果角色发生变化，调用切换角色API
      if (newRole !== this.userInfo.role) {
        this.changeRole(newRole)
      }
    },
    
    async changeRole(role) {
      try {
        await this.$store.dispatch('user/changeUserRole', role)
        uni.showToast({
          title: '角色切换成功',
          icon: 'success'
        })
      } catch (error) {
        uni.showToast({
          title: '切换角色失败',
          icon: 'none'
        })
        // 恢复原来的角色索引
        const roleMap = { 'employer': 0, 'worker': 1, 'both': 2 }
        this.roleIndex = roleMap[this.userInfo.role] || 0
      }
    },
    
    onCityChange(e) {
      this.cityIndex = e.detail.value
      const codes = ['110100', '310100', '440100', '440300', '330100', '320100']
      this.formData.city_code = codes[e.detail.value]
    },
    
    async saveProfile() {
      if (!this.formData.nickname.trim()) {
        uni.showToast({
          title: '请输入昵称',
          icon: 'none'
        })
        return
      }
      
      this.loading = true
      try {
        await this.$store.dispatch('user/updateUserInfo', this.formData)
        
        uni.showToast({
          title: '保存成功',
          icon: 'success'
        })
        
        setTimeout(() => {
          uni.navigateBack()
        }, 1500)
      } catch (error) {
        uni.showToast({
          title: '保存失败',
          icon: 'none'
        })
      } finally {
        this.loading = false
      }
    }
  }
}
</script>

<style lang="scss" scoped>
.profile-page {
  min-height: 100vh;
  background: #f8f8f8;
  padding-bottom: 120rpx;
}

.profile-card {
  background: #fff;
  margin: 20rpx;
  border-radius: 16rpx;
  padding: 30rpx;
  box-shadow: 0 2rpx 12rpx rgba(0, 0, 0, 0.08);
}

.avatar-section {
  text-align: center;
  margin-bottom: 40rpx;
}

.avatar {
  width: 160rpx;
  height: 160rpx;
  border-radius: 50%;
  margin-bottom: 20rpx;
}

.avatar-btn {
  padding: 12rpx 24rpx;
  background: #f5f5f5;
  border-radius: 8rpx;
  font-size: 28rpx;
  color: #666;
  display: inline-block;
}

.form-section {
  .form-item {
    margin-bottom: 30rpx;
  }
}

.label {
  font-size: 30rpx;
  color: #333;
  font-weight: bold;
  display: block;
  margin-bottom: 20rpx;
}

input {
  width: 100%;
  font-size: 28rpx;
  color: #333;
  padding: 20rpx 0;
  border: none;
  outline: none;
  border-bottom: 1rpx solid #f0f0f0;
}

.mobile-display {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20rpx 0;
  font-size: 28rpx;
  color: #333;
  border-bottom: 1rpx solid #f0f0f0;
  
  .bind-btn {
    color: #1890ff;
    font-size: 28rpx;
  }
}

.picker {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20rpx 0;
  font-size: 28rpx;
  color: #333;
  border-bottom: 1rpx solid #f0f0f0;
  
  .arrow {
    color: #999;
    font-size: 24rpx;
  }
}

.save-btn {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  background: #fff;
  padding: 20rpx;
  box-shadow: 0 -2rpx 12rpx rgba(0, 0, 0, 0.08);
  
  text {
    display: block;
    width: 100%;
    height: 80rpx;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: #fff;
    font-size: 32rpx;
    font-weight: bold;
    text-align: center;
    line-height: 80rpx;
    border-radius: 40rpx;
  }
}
</style>

