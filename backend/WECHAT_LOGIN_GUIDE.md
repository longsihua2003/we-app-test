# 微信登录接口使用指南

## 概述
微信登录接口用于通过微信小程序的授权码获取用户信息并生成JWT token。

## 接口信息
- **URL**: `POST /api/v1/auth/wechat/login/`
- **Content-Type**: `application/json`
- **认证**: 无需认证

## 微信小程序端获取code

### 1. 在小程序中调用wx.login()
```javascript
// 在小程序页面中
wx.login({
  success: function(res) {
    if (res.code) {
      // 发送 res.code 到后台换取 openId, sessionKey, unionId
      console.log('获取到code:', res.code);
      
      // 调用后端登录接口
      wx.request({
        url: 'http://localhost:8000/api/v1/auth/wechat/login/',
        method: 'POST',
        data: {
          code: res.code
        },
        success: function(response) {
          console.log('登录成功:', response.data);
          // 保存token到本地存储
          if (response.data.success) {
            wx.setStorageSync('access_token', response.data.data.tokens.access);
            wx.setStorageSync('refresh_token', response.data.data.tokens.refresh);
            wx.setStorageSync('user_info', response.data.data.user);
          }
        },
        fail: function(error) {
          console.error('登录失败:', error);
        }
      });
    } else {
      console.log('登录失败！' + res.errMsg);
    }
  }
});
```

### 2. 使用Promise方式
```javascript
// 封装登录函数
function wechatLogin() {
  return new Promise((resolve, reject) => {
    wx.login({
      success: (res) => {
        if (res.code) {
          wx.request({
            url: 'http://localhost:8000/api/v1/auth/wechat/login/',
            method: 'POST',
            data: { code: res.code },
            success: (response) => {
              if (response.data.success) {
                resolve(response.data);
              } else {
                reject(response.data.message);
              }
            },
            fail: reject
          });
        } else {
          reject('获取code失败');
        }
      },
      fail: reject
    });
  });
}

// 使用
wechatLogin()
  .then(data => {
    console.log('登录成功:', data);
    // 保存用户信息和token
  })
  .catch(error => {
    console.error('登录失败:', error);
  });
```

## 后端接口测试

### 1. 使用curl测试
```bash
curl -X POST http://localhost:8000/api/v1/auth/wechat/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "code": "test_code_123456"
  }'
```

### 2. 使用Postman测试
1. 创建新请求
2. 方法选择 `POST`
3. URL: `http://localhost:8000/api/v1/auth/wechat/login/`
4. Headers: `Content-Type: application/json`
5. Body选择raw，JSON格式：
```json
{
    "code": "test_code_123456"
}
```

### 3. 使用Python requests测试
```python
import requests
import json

url = "http://localhost:8000/api/v1/auth/wechat/login/"
data = {
    "code": "test_code_123456"
}

response = requests.post(url, json=data)
print(response.json())
```

## 响应格式

### 成功响应
```json
{
    "success": true,
    "message": "登录成功",
    "data": {
        "user": {
            "id": 1,
            "openid": "wx_openid_123456",
            "nickname": "用户123456",
            "avatar": "",
            "mobile": null,
            "role": "employer",
            "city_code": "",
            "is_verified": false,
            "is_active": true,
            "create_time": "2024-01-01T10:00:00Z",
            "update_time": "2024-01-01T10:00:00Z"
        },
        "tokens": {
            "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
            "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
        }
    }
}
```

### 失败响应
```json
{
    "success": false,
    "message": "微信登录失败",
    "data": null
}
```

## 配置要求

### 1. 环境变量配置
在 `.env` 文件中配置微信小程序信息：
```env
WECHAT_APPID=your_wechat_appid
WECHAT_SECRET=your_wechat_secret
```

### 2. 微信小程序配置
1. 在微信公众平台配置服务器域名
2. 确保AppID和AppSecret正确
3. 确保服务器域名已添加到request合法域名

## 测试步骤

### 1. 开发环境测试
由于开发环境可能无法获取真实的微信code，可以：

1. **模拟测试**：
```bash
# 使用测试code
curl -X POST http://localhost:8000/api/v1/auth/wechat/login/ \
  -H "Content-Type: application/json" \
  -d '{"code": "test_code"}'
```

2. **修改代码进行测试**：
在 `apps/common/utils.py` 的 `get_wechat_openid` 函数中添加测试逻辑：
```python
def get_wechat_openid(code):
    # 开发环境测试
    if code == "test_code":
        return {
            'openid': 'test_openid_123456',
            'session_key': 'test_session_key',
            'unionid': 'test_unionid'
        }
    
    # 正常微信API调用
    # ... 原有代码
```

### 2. 生产环境测试
1. 确保微信小程序配置正确
2. 在真实小程序中调用wx.login()
3. 将获取的code发送到后端接口

## 常见问题

### 1. code无效
- 检查微信AppID和AppSecret是否正确
- 确保code没有过期（code有效期5分钟）
- 检查服务器域名是否在微信白名单中

### 2. 网络请求失败
- 检查服务器是否正常运行
- 检查网络连接
- 检查防火墙设置

### 3. 用户创建失败
- 检查数据库连接
- 检查用户模型配置
- 查看Django日志

## 后续操作

登录成功后，你需要：

1. **保存token**：将access_token保存到本地存储
2. **设置请求头**：后续API请求需要携带token
3. **刷新token**：当access_token过期时使用refresh_token刷新

### 设置请求头示例
```javascript
// 在后续API请求中
wx.request({
  url: 'http://localhost:8000/api/v1/users/users/me/',
  method: 'GET',
  header: {
    'Authorization': 'Bearer ' + wx.getStorageSync('access_token')
  },
  success: function(response) {
    console.log('用户信息:', response.data);
  }
});
```
