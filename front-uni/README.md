# 「帮帮碰」小程序前端

基于 uni-app 开发的零工兼职平台小程序

## 技术栈

- uni-app
- Vue 2.6
- Vuex 3.6
- SCSS

## 项目结构

```
front-uni/
├── pages/                 # 页面
│   ├── index/            # 首页
│   ├── task/             # 任务相关
│   ├── store/            # 门店相关
│   ├── subscription/     # 订阅
│   ├── announcement/     # 公告
│   ├── complaint/        # 投诉
│   ├── user/             # 用户中心
│   └── auth/             # 认证
├── components/           # 组件
├── static/              # 静态资源
├── store/               # Vuex 状态管理
├── utils/               # 工具函数
├── api/                 # API 接口
├── App.vue             # 应用配置
├── main.js             # 入口文件
├── manifest.json       # 应用配置
├── pages.json          # 页面配置
└── uni.scss            # 全局样式变量
```

## 快速开始

### 1. 安装依赖

```bash
npm install
```

### 2. 运行开发环境

使用 HBuilderX 打开项目，或使用命令行：

```bash
# 微信小程序
npm run dev:mp-weixin

# H5
npm run dev:h5
```

### 3. 配置 API 地址

修改 `utils/config.js` 中的 `API_BASE_URL`：

```javascript
export const API_BASE_URL = 'http://localhost:8000'  // 开发环境
// export const API_BASE_URL = 'https://api.bangbangpeng.com'  // 生产环境
```

### 4. 微信小程序配置

1. 在微信公众平台申请小程序
2. 在 `manifest.json` 中配置 `appid`
3. 使用微信开发者工具打开项目

## 主要功能

- ✅ 微信登录
- ✅ 任务浏览与发布
- ✅ 门店认证
- ✅ 来活提醒（订阅）
- ✅ 平台公告
- ✅ 投诉举报
- ✅ 用户中心

## 开发规范

### 命名规范

- 文件命名：kebab-case
- 组件命名：PascalCase
- 变量/函数：camelCase
- 常量：UPPER_CASE

### 代码风格

- 使用 ESLint
- 使用 Prettier 格式化代码
- 遵循 Vue 官方风格指南

## 构建发布

### 微信小程序

```bash
npm run build:mp-weixin
```

然后使用微信开发者工具上传代码。

### H5

```bash
npm run build:h5
```

## 许可证

Copyright © 2025 帮帮碰团队

