<script>
import { initPushNotification, handlePushMessage, checkLocalNotification } from '@/utils/push'
import { initTabBarState } from '@/utils/tabBarState'

export default {
  onLaunch: function() {
    // 初始化应用
    this.initApp()
    // 延迟初始化tabBar状态，确保页面已经加载
    setTimeout(() => {
      initTabBarState()
    }, 200)
  },
  onShow: function() {
    // 检查本地通知
    checkLocalNotification()
  },
  onHide: function() {
  },
  methods: {
    async initApp() {
      // 检查登录状态
      const token = uni.getStorageSync('token')
      if (token) {
        this.$store.commit('user/SET_TOKEN', token)
        // 获取用户信息
        try {
          await this.$store.dispatch('user/getUserInfo')
          // 初始化推送通知
          await initPushNotification()
        } catch (error) {
          // 初始化用户信息失败
        }
      }
      
      // 监听推送消息
      this.setupPushListener()
    },
    
    setupPushListener() {
      // 监听推送消息
      uni.onPushMessage((message) => {
        handlePushMessage(message)
      })
      
      // 监听应用从后台进入前台
      uni.onAppShow(() => {
        checkLocalNotification()
      })
    }
  }
}
</script>

<style lang="scss">
@import './uni.scss';
@import 'uview-ui/index.scss';

/* 全局样式重置和基础样式 */
page {
  background-color: #f8f8f8;
  font-size: 28rpx;
  color: #333;
  line-height: 1.5;
}

