# 「帮帮碰」零工兼职平台

一个基于 Django + uni-app 的本地零工/灵活用工撮合平台小程序。

## 项目简介

「帮帮碰」是一个连接雇主与师傅的平台，支持：
- 🔨 雇主发布用工任务
- 👷 师傅接单揽活
- 🏪 门店/师傅认证展示
- 🔔 智能订阅提醒
- 📢 投诉举报管理

## 技术架构

### 后端
- **框架**: Django 4.2 + Django REST Framework
- **数据库**: MySQL 8.0
- **缓存**: Redis 7.0
- **异步任务**: Celery
- **认证**: JWT

### 前端
- **框架**: uni-app (Vue 2)
- **状态管理**: Vuex
- **UI**: 自定义组件
- **平台**: 微信小程序

## 项目结构

```
零工兼职平台小程序-all/
├── backend/              # Django 后端
├── front-uni/            # uni-app 小程序前端
├── front-web/            # Web 管理后台（待开发）
├── doc/                  # 设计文档
│   ├── 帮帮碰_精简设计文档_v1.0.md
│   └── 项目开发文档_Django_Uniapp.md
└── role.md              # 开发规范
```

## 快速开始

**📖 详细启动指南请查看：[STARTUP_GUIDE.md](./STARTUP_GUIDE.md)**

### 后端启动

```bash
cd backend

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装依赖
pip install -r requirements/dev.txt

# 配置环境变量
cp .env.example .env
# 编辑 .env 文件配置数据库等信息

# 数据库迁移
python manage.py makemigrations
python manage.py migrate

# 初始化基础数据
python manage.py init_data

# 创建超级用户
python manage.py createsuperuser

# 启动服务
python manage.py runserver
```

### 前端启动

```bash
cd front-uni

# 安装依赖
npm install

# 配置 API 地址（utils/config.js）

# 使用 HBuilderX 打开项目
# 或使用命令行运行
npm run dev:mp-weixin
```

## 核心功能模块

### 1. 任务管理
- 发布任务
- 浏览任务列表
- 按城市/分类/工种筛选
- 接单管理

### 2. 门店认证
- 提交认证资料
- 展示认证门店
- 技能标签管理

### 3. 订阅提醒
- 设置订阅偏好（城市、分类、工种）
- 新任务智能推送

### 4. 平台公告
- 公告发布与浏览

### 5. 投诉管理
- 提交投诉
- 查看处理进度

## API 文档

### 认证接口
- `POST /api/v1/auth/wechat/login/` - 微信登录
- `POST /api/v1/auth/bind-mobile/` - 绑定手机号

### 任务接口
- `GET /api/v1/tasks/` - 任务列表
- `POST /api/v1/tasks/` - 发布任务
- `GET /api/v1/tasks/{id}/` - 任务详情
- `POST /api/v1/tasks/{id}/take/` - 接单

### 门店接口
- `GET /api/v1/stores/` - 门店列表
- `POST /api/v1/stores/` - 提交认证
- `GET /api/v1/stores/{id}/` - 门店详情

### 订阅接口
- `GET /api/v1/subscriptions/me/` - 我的订阅
- `PUT /api/v1/subscriptions/me/` - 更新订阅

更多接口详见 [项目开发文档](./doc/项目开发文档_Django_Uniapp.md)

## 数据库设计

主要数据表：
- `users_user` - 用户表
- `tasks_jobtask` - 任务表
- `stores_storeprofile` - 门店资料表
- `subscriptions_subscription` - 订阅表
- `announcements_announcement` - 公告表
- `complaints_complaint` - 投诉表
- `common_category` - 分类字典
- `common_jobtag` - 工种标签字典
- `common_city` - 城市字典

详细设计见 [项目开发文档](./doc/项目开发文档_Django_Uniapp.md)

## 开发规范

- 后端遵循 PEP 8 规范
- 前端遵循 Vue 官方风格指南
- Git 提交遵循 Conventional Commits
- 详见 [role.md](./role.md)

## 部署

### 后端部署
使用 Docker + Nginx：

```bash
cd backend
docker-compose up -d
```

### 小程序发布
1. HBuilderX -> 发行 -> 小程序-微信
2. 微信开发者工具上传代码
3. 微信公众平台提交审核

详细部署方案见 [项目开发文档](./doc/项目开发文档_Django_Uniapp.md) 第8章

## 开发进度

- [x] 后端框架搭建
- [x] 数据库模型设计
- [x] 核心 API 实现
- [x] 前端项目初始化
- [x] 状态管理配置
- [x] API 请求封装
- [x] 核心页面开发
- [x] 基础组件开发
- [x] 项目启动文档
- [ ] 功能测试
- [ ] 小程序发布

## 许可证

Copyright © 2025 帮帮碰团队

## 联系方式

如有问题，请提交 Issue 或联系开发团队。

