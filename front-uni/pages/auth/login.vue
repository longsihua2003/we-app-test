<template>
  <view class="login-page">
    <view class="login-container">
      <view class="logo">
        <text class="logo-text">帮帮碰</text>
        <text class="slogan">零工兼职平台</text>
      </view>
      
      <view class="login-form">
        <button 
          class="login-btn"
          @click="wechatLogin"
          :loading="loading"
        >
          <text class="btn-text">微信登录</text>
        </button>
      </view>
      
      <view class="tips">
        <text class="tip-text">登录即表示同意</text>
        <text class="link-text" @click="showAgreement">《用户协议》</text>
        <text class="tip-text">和</text>
        <text class="link-text" @click="showPrivacy">《隐私政策》</text>
      </view>
    </view>
  </view>
</template>

<script>
import { wechatLogin as apiWechatLogin } from '@/api/user'
import { wechatLogin } from '@/utils/auth'

export default {
  data() {
    return {
      loading: false
    }
  },
  
  methods: {
    async wechatLogin() {
      this.loading = true
      
      try {
        // 获取微信登录code
        const code = await wechatLogin()
        
        // 调用后端登录接口
        const res = await apiWechatLogin({ code })
        
        if (res.success) {
          // 保存登录信息
          this.$store.dispatch('user/login', {
            access: res.data.access,
            user: res.data.user
          })
          
          uni.showToast({
            title: '登录成功',
            icon: 'success'
          })
          
          // 返回上一页或跳转到首页
          setTimeout(() => {
            uni.switchTab({
              url: '/pages/index/index'
            })
          }, 1500)
        }
      } catch (error) {
        uni.showToast({
          title: '登录失败，请重试',
          icon: 'none'
        })
      } finally {
        this.loading = false
      }
    },
    
    showAgreement() {
      uni.showToast({
        title: '用户协议功能开发中',
        icon: 'none'
      })
    },
    
    showPrivacy() {
      uni.showToast({
        title: '隐私政策功能开发中',
        icon: 'none'
      })
    }
  }
}
</script>

<style lang="scss" scoped>
.login-page {
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
  overflow: hidden;
  
  &::before {
    content: '';
    position: absolute;
    top: -50%;
    left: -50%;
    width: 200%;
    height: 200%;
    background: radial-gradient(circle, rgba(255, 255, 255, 0.1) 0%, transparent 70%);
    animation: rotate 20s linear infinite;
  }
  
  &::after {
    content: '';
    position: absolute;
    bottom: -50%;
    right: -50%;
    width: 200%;
    height: 200%;
    background: radial-gradient(circle, rgba(255, 255, 255, 0.05) 0%, transparent 70%);
    animation: rotate 15s linear infinite reverse;
  }
}

@keyframes rotate {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

.login-container {
  width: 600rpx;
  text-align: center;
  z-index: 1;
  position: relative;
}

.logo {
  margin-bottom: 96rpx;
  
  .logo-text {
    display: block;
    font-size: 64rpx;
    font-weight: 700;
    color: #ffffff;
    margin-bottom: 24rpx;
    text-shadow: 0 4rpx 8rpx rgba(0, 0, 0, 0.1);
    letter-spacing: 2rpx;
  }
  
  .slogan {
    font-size: 28rpx;
    color: rgba(255, 255, 255, 0.8);
    font-weight: 500;
    letter-spacing: 1rpx;
  }
}

.login-form {
  margin-bottom: 64rpx;
}

.login-btn {
  width: 100%;
  height: 88rpx;
  background: #ffffff;
  border-radius: 24rpx;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 8rpx 24rpx rgba(0, 0, 0, 0.12);
  transition: all 0.3s ease;
  
  &:active {
    transform: scale(0.98);
    box-shadow: 0 16rpx 32rpx rgba(0, 0, 0, 0.16);
  }
  
  &[loading] {
    opacity: 0.7;
  }
}

.btn-text {
  font-size: 36rpx;
  color: #667eea;
  font-weight: 600;
  letter-spacing: 1rpx;
}

.tips {
  font-size: 24rpx;
  color: rgba(255, 255, 255, 0.7);
  line-height: 1.6;
  padding: 0 32rpx;
}

.link-text {
  color: #ffffff;
  text-decoration: underline;
  font-weight: 500;
  transition: all 0.3s ease;
  
  &:active {
    opacity: 0.8;
  }
}

