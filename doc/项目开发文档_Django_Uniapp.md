# 「帮帮碰」小程序项目开发文档
**技术栈：Django + uniapp**  
**版本：1.0**  
**日期：2025-10-14**

---

## 1. 技术架构概览

### 1.1 技术栈选择

#### 后端 - Django
- **框架版本**：Django 4.2 LTS
- **API框架**：Django REST Framework (DRF) 3.14+
- **数据库**：MySQL 8.0 / PostgreSQL 14+
- **缓存**：Redis 7.0+
- **异步任务**：Celery 5.3+ + Redis
- **文件存储**：阿里云OSS / 腾讯云COS
- **认证**：JWT (djangorestframework-simplejwt)

#### 前端 - uniapp
- **开发工具**：HBuilderX
- **UI框架**：uView UI 2.0
- **状态管理**：Vuex
- **HTTP请求**：uniapp自带 + axios封装
- **地图服务**：腾讯位置服务
- **目标平台**：微信小程序（可扩展到支付宝、H5等）

### 1.2 系统架构图

```
┌─────────────────────────────────────────────────────────┐
│                    微信小程序端 (uniapp)                   │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐ │
│  │   首页   │  │门店认证  │  │平台公告  │  │   我的   │ │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘ │
└─────────────────────────────────────────────────────────┘
                        │ HTTPS/RESTful API
                        ▼
┌─────────────────────────────────────────────────────────┐
│                      Nginx 反向代理                       │
└─────────────────────────────────────────────────────────┘
                        │
        ┌───────────────┼───────────────┐
        ▼               ▼               ▼
┌──────────────┐ ┌──────────────┐ ┌──────────────┐
│Django应用服务 │ │    Redis     │ │   MySQL/PG   │
│  (uWSGI/     │ │  (缓存/队列) │ │   (主数据库)  │
│   Gunicorn)  │ └──────────────┘ └──────────────┘
└──────────────┘         │
        │                ▼
        │         ┌──────────────┐
        │         │    Celery    │
        │         │  (异步任务)   │
        │         └──────────────┘
        ▼
┌──────────────┐
│   OSS/COS    │
│  (文件存储)   │
└──────────────┘
```

---

## 2. 项目结构

### 2.1 后端项目结构（Django）

```
bangbangpeng-backend/
├── config/                      # 项目配置目录
│   ├── settings/
│   │   ├── __init__.py
│   │   ├── base.py             # 基础配置
│   │   ├── dev.py              # 开发环境配置
│   │   ├── prod.py             # 生产环境配置
│   │   └── test.py             # 测试环境配置
│   ├── urls.py                 # 主路由
│   ├── wsgi.py
│   └── celery.py               # Celery配置
├── apps/                        # 应用目录
│   ├── users/                  # 用户模块
│   │   ├── models.py           # 用户模型
│   │   ├── serializers.py      # 序列化器
│   │   ├── views.py            # 视图
│   │   ├── urls.py             # 路由
│   │   └── services.py         # 业务逻辑
│   ├── tasks/                  # 任务模块
│   │   ├── models.py           # 任务模型
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   └── services.py
│   ├── stores/                 # 门店模块
│   │   ├── models.py           # 门店模型
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   └── services.py
│   ├── subscriptions/          # 订阅模块
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   └── tasks.py            # Celery任务
│   ├── announcements/          # 公告模块
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   └── urls.py
│   ├── complaints/             # 投诉模块
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   └── urls.py
│   └── common/                 # 公共模块
│       ├── models.py           # 基础模型
│       ├── permissions.py      # 权限类
│       ├── pagination.py       # 分页器
│       ├── utils.py            # 工具函数
│       └── constants.py        # 常量定义
├── media/                      # 媒体文件（开发环境）
├── static/                     # 静态文件
├── logs/                       # 日志文件
├── requirements/
│   ├── base.txt               # 基础依赖
│   ├── dev.txt                # 开发依赖
│   └── prod.txt               # 生产依赖
├── manage.py
├── README.md
└── .env.example               # 环境变量示例
```

### 2.2 前端项目结构（uniapp）

```
bangbangpeng-miniapp/
├── pages/                      # 页面目录
│   ├── index/                 # 首页
│   │   └── index.vue
│   ├── task/                  # 任务相关
│   │   ├── list.vue           # 任务列表
│   │   ├── detail.vue         # 任务详情
│   │   └── publish.vue        # 发布任务
│   ├── store/                 # 门店相关
│   │   ├── list.vue           # 门店列表
│   │   ├── detail.vue         # 门店详情
│   │   └── certification.vue  # 门店认证
│   ├── subscription/          # 订阅
│   │   └── index.vue          # 来活提醒
│   ├── announcement/          # 公告
│   │   ├── list.vue
│   │   └── detail.vue
│   ├── complaint/             # 投诉
│   │   ├── list.vue
│   │   └── submit.vue
│   ├── user/                  # 用户中心
│   │   ├── index.vue          # 我的
│   │   ├── profile.vue        # 个人信息
│   │   ├── jobs.vue           # 用工信息
│   │   └── call-logs.vue      # 拨打记录
│   └── auth/                  # 认证
│       └── login.vue          # 登录
├── components/                # 组件目录
│   ├── TaskCard/              # 任务卡片
│   │   └── index.vue
│   ├── StoreCard/             # 门店卡片
│   │   └── index.vue
│   ├── CategoryFilter/        # 分类筛选
│   │   └── index.vue
│   └── CityPicker/            # 城市选择器
│       └── index.vue
├── static/                    # 静态资源
│   ├── images/
│   └── icons/
├── store/                     # Vuex状态管理
│   ├── index.js
│   ├── modules/
│   │   ├── user.js
│   │   ├── task.js
│   │   └── app.js
├── utils/                     # 工具类
│   ├── request.js            # 网络请求封装
│   ├── auth.js               # 认证工具
│   ├── storage.js            # 本地存储
│   └── constants.js          # 常量定义
├── api/                       # API接口
│   ├── user.js
│   ├── task.js
│   ├── store.js
│   ├── subscription.js
│   ├── announcement.js
│   └── complaint.js
├── uni_modules/               # uni模块
├── unpackage/                 # 打包目录
├── App.vue                    # 应用配置
├── main.js                    # 入口文件
├── manifest.json              # 应用配置
├── pages.json                 # 页面配置
└── uni.scss                   # 全局样式
```

---

## 3. 数据库设计

### 3.1 核心表结构

#### 用户表 (users_user)
```sql
CREATE TABLE `users_user` (
  `id` BIGINT AUTO_INCREMENT PRIMARY KEY,
  `openid` VARCHAR(64) UNIQUE NOT NULL COMMENT '微信openid',
  `unionid` VARCHAR(64) NULL COMMENT '微信unionid',
  `mobile` VARCHAR(11) UNIQUE NULL COMMENT '手机号',
  `nickname` VARCHAR(50) NOT NULL COMMENT '昵称',
  `avatar` VARCHAR(500) NULL COMMENT '头像URL',
  `role` ENUM('employer', 'worker', 'both') DEFAULT 'employer' COMMENT '角色',
  `city_code` VARCHAR(20) NULL COMMENT '城市编码',
  `is_verified` BOOLEAN DEFAULT FALSE COMMENT '是否认证',
  `is_active` BOOLEAN DEFAULT TRUE COMMENT '是否激活',
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  INDEX `idx_mobile` (`mobile`),
  INDEX `idx_openid` (`openid`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户表';
```

#### 任务表 (tasks_jobtask)
```sql
CREATE TABLE `tasks_jobtask` (
  `id` BIGINT AUTO_INCREMENT PRIMARY KEY,
  `title` VARCHAR(200) NOT NULL COMMENT '任务标题',
  `category` VARCHAR(50) NOT NULL COMMENT '分类：装修类/广告类/家居类/其他类',
  `tags` JSON NOT NULL COMMENT '工种标签数组',
  `city_code` VARCHAR(20) NOT NULL COMMENT '城市编码',
  `address` VARCHAR(500) NULL COMMENT '详细地址',
  `latitude` DECIMAL(10, 7) NULL COMMENT '纬度',
  `longitude` DECIMAL(10, 7) NULL COMMENT '经度',
  `description` TEXT NOT NULL COMMENT '任务描述',
  `budget_min` DECIMAL(10, 2) NULL COMMENT '预算下限',
  `budget_max` DECIMAL(10, 2) NULL COMMENT '预算上限',
  `images` JSON NULL COMMENT '图片URL数组',
  `contact_name` VARCHAR(50) NOT NULL COMMENT '联系人',
  `contact_mobile` VARCHAR(11) NOT NULL COMMENT '联系电话',
  `status` ENUM('open', 'taken', 'done', 'cancelled') DEFAULT 'open' COMMENT '状态',
  `publisher_id` BIGINT NOT NULL COMMENT '发布者ID',
  `taker_id` BIGINT NULL COMMENT '接单者ID',
  `taken_at` DATETIME NULL COMMENT '接单时间',
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  INDEX `idx_city_category` (`city_code`, `category`),
  INDEX `idx_status` (`status`),
  INDEX `idx_publisher` (`publisher_id`),
  INDEX `idx_taker` (`taker_id`),
  INDEX `idx_created` (`created_at`),
  FOREIGN KEY (`publisher_id`) REFERENCES `users_user` (`id`) ON DELETE CASCADE,
  FOREIGN KEY (`taker_id`) REFERENCES `users_user` (`id`) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='任务表';
```

#### 门店表 (stores_storeprofile)
```sql
CREATE TABLE `stores_storeprofile` (
  `id` BIGINT AUTO_INCREMENT PRIMARY KEY,
  `owner_user_id` BIGINT NOT NULL UNIQUE COMMENT '所有者用户ID',
  `name` VARCHAR(100) NOT NULL COMMENT '门店/师傅名称',
  `city_code` VARCHAR(20) NOT NULL COMMENT '城市编码',
  `intro` TEXT NULL COMMENT '简介',
  `skills` JSON NOT NULL COMMENT '技能标签数组',
  `cert_status` ENUM('pending', 'approved', 'rejected') DEFAULT 'pending' COMMENT '认证状态',
  `cert_images` JSON NULL COMMENT '认证图片',
  `contact_mobile` VARCHAR(11) NOT NULL COMMENT '联系电话',
  `contact_wechat` VARCHAR(50) NULL COMMENT '微信号',
  `avatar` VARCHAR(500) NULL COMMENT '头像',
  `complaint_count` INT DEFAULT 0 COMMENT '投诉次数',
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  INDEX `idx_city` (`city_code`),
  INDEX `idx_cert_status` (`cert_status`),
  FOREIGN KEY (`owner_user_id`) REFERENCES `users_user` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='门店表';
```

#### 订阅表 (subscriptions_subscription)
```sql
CREATE TABLE `subscriptions_subscription` (
  `id` BIGINT AUTO_INCREMENT PRIMARY KEY,
  `user_id` BIGINT NOT NULL UNIQUE COMMENT '用户ID',
  `city_codes` JSON NOT NULL COMMENT '城市编码数组',
  `categories` JSON NOT NULL COMMENT '分类数组',
  `tags` JSON NOT NULL COMMENT '工种标签数组',
  `is_active` BOOLEAN DEFAULT TRUE COMMENT '是否激活',
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  INDEX `idx_user` (`user_id`),
  FOREIGN KEY (`user_id`) REFERENCES `users_user` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='订阅表';
```

#### 公告表 (announcements_announcement)
```sql
CREATE TABLE `announcements_announcement` (
  `id` BIGINT AUTO_INCREMENT PRIMARY KEY,
  `title` VARCHAR(200) NOT NULL COMMENT '标题',
  `content` TEXT NOT NULL COMMENT '内容',
  `is_published` BOOLEAN DEFAULT FALSE COMMENT '是否发布',
  `published_at` DATETIME NULL COMMENT '发布时间',
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  INDEX `idx_published` (`is_published`, `published_at`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='公告表';
```

#### 投诉表 (complaints_complaint)
```sql
CREATE TABLE `complaints_complaint` (
  `id` BIGINT AUTO_INCREMENT PRIMARY KEY,
  `user_id` BIGINT NOT NULL COMMENT '投诉人ID',
  `target_type` ENUM('task', 'store', 'user') NOT NULL COMMENT '投诉对象类型',
  `target_id` BIGINT NOT NULL COMMENT '投诉对象ID',
  `reason` TEXT NOT NULL COMMENT '投诉原因',
  `evidence_urls` JSON NULL COMMENT '证据图片数组',
  `status` ENUM('pending', 'processing', 'resolved', 'rejected') DEFAULT 'pending' COMMENT '状态',
  `result` TEXT NULL COMMENT '处理结果',
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  INDEX `idx_user` (`user_id`),
  INDEX `idx_target` (`target_type`, `target_id`),
  INDEX `idx_status` (`status`),
  FOREIGN KEY (`user_id`) REFERENCES `users_user` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='投诉表';
```

#### 拨号记录表 (users_calllog)
```sql
CREATE TABLE `users_calllog` (
  `id` BIGINT AUTO_INCREMENT PRIMARY KEY,
  `user_id` BIGINT NOT NULL COMMENT '拨打人ID',
  `callee_id` BIGINT NULL COMMENT '被叫人ID',
  `mobile` VARCHAR(11) NOT NULL COMMENT '拨打号码',
  `source_type` ENUM('task', 'store') NOT NULL COMMENT '来源类型',
  `source_id` BIGINT NOT NULL COMMENT '来源ID',
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  INDEX `idx_user` (`user_id`),
  INDEX `idx_created` (`created_at`),
  FOREIGN KEY (`user_id`) REFERENCES `users_user` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='拨号记录表';
```

### 3.2 数据字典表

#### 分类字典 (common_category)
```sql
CREATE TABLE `common_category` (
  `id` INT AUTO_INCREMENT PRIMARY KEY,
  `code` VARCHAR(50) UNIQUE NOT NULL COMMENT '分类编码',
  `name` VARCHAR(100) NOT NULL COMMENT '分类名称',
  `sort_order` INT DEFAULT 0 COMMENT '排序',
  `is_active` BOOLEAN DEFAULT TRUE,
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='分类字典';

-- 初始数据
INSERT INTO `common_category` (`code`, `name`, `sort_order`) VALUES
('decoration', '装修类用工', 1),
('advertising', '广告类用工', 2),
('household', '家居类用工', 3),
('other', '其他类用工', 4);
```

#### 工种标签字典 (common_jobtag)
```sql
CREATE TABLE `common_jobtag` (
  `id` INT AUTO_INCREMENT PRIMARY KEY,
  `category_code` VARCHAR(50) NOT NULL COMMENT '所属分类',
  `code` VARCHAR(50) UNIQUE NOT NULL COMMENT '标签编码',
  `name` VARCHAR(100) NOT NULL COMMENT '标签名称',
  `sort_order` INT DEFAULT 0,
  `is_active` BOOLEAN DEFAULT TRUE,
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  INDEX `idx_category` (`category_code`),
  FOREIGN KEY (`category_code`) REFERENCES `common_category` (`code`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='工种标签字典';
```

#### 城市字典 (common_city)
```sql
CREATE TABLE `common_city` (
  `id` INT AUTO_INCREMENT PRIMARY KEY,
  `code` VARCHAR(20) UNIQUE NOT NULL COMMENT '城市编码',
  `name` VARCHAR(50) NOT NULL COMMENT '城市名称',
  `province` VARCHAR(50) NOT NULL COMMENT '省份',
  `is_hot` BOOLEAN DEFAULT FALSE COMMENT '是否热门',
  `sort_order` INT DEFAULT 0,
  `is_active` BOOLEAN DEFAULT TRUE,
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  INDEX `idx_province` (`province`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='城市字典';
```

---

## 4. API接口设计

### 4.1 认证接口

#### 微信登录
```
POST /api/v1/auth/wechat/login/
Request:
{
  "code": "微信登录code",
  "encrypted_data": "加密数据（可选）",
  "iv": "加密向量（可选）"
}

Response:
{
  "access": "JWT访问令牌",
  "refresh": "JWT刷新令牌",
  "user": {
    "id": 1,
    "nickname": "用户昵称",
    "avatar": "头像URL",
    "mobile": "138****1234",
    "role": "employer",
    "city_code": "360100"
  }
}
```

#### 绑定手机号
```
POST /api/v1/auth/bind-mobile/
Request:
{
  "mobile": "13800138000",
  "code": "验证码"
}

Response:
{
  "message": "绑定成功"
}
```

### 4.2 任务接口

#### 获取任务列表
```
GET /api/v1/tasks/?city=360100&category=advertising&tags=发光字安装&status=open&sort=latest&page=1&size=20
Response:
{
  "count": 100,
  "next": "...",
  "previous": null,
  "results": [
    {
      "id": 1,
      "title": "招发光字安装师傅",
      "category": "advertising",
      "category_display": "广告类用工",
      "tags": ["发光字安装", "高空作业"],
      "city_code": "360100",
      "city_name": "南昌市",
      "address": "红谷滩区XXX",
      "description": "需要安装门头发光字...",
      "budget_min": 500.00,
      "budget_max": 800.00,
      "images": ["https://..."],
      "status": "open",
      "status_display": "待接单",
      "publisher": {
        "id": 2,
        "nickname": "张老板",
        "avatar": "https://..."
      },
      "created_at": "2025-10-14T10:30:00Z"
    }
  ]
}
```

#### 发布任务
```
POST /api/v1/tasks/
Request:
{
  "title": "招发光字安装师傅",
  "category": "advertising",
  "tags": ["发光字安装", "高空作业"],
  "city_code": "360100",
  "address": "红谷滩区XXX",
  "latitude": 28.6829,
  "longitude": 115.8579,
  "description": "需要安装门头发光字，高度约3米，面积10平米",
  "budget_min": 500.00,
  "budget_max": 800.00,
  "images": ["https://...", "https://..."],
  "contact_name": "张老板",
  "contact_mobile": "13800138000"
}

Response:
{
  "id": 1,
  "title": "招发光字安装师傅",
  ...
}
```

#### 获取任务详情
```
GET /api/v1/tasks/1/
Response:
{
  "id": 1,
  "title": "招发光字安装师傅",
  "category": "advertising",
  "tags": ["发光字安装", "高空作业"],
  "city_code": "360100",
  "city_name": "南昌市",
  "address": "红谷滩区XXX",
  "latitude": 28.6829,
  "longitude": 115.8579,
  "description": "需要安装门头发光字...",
  "budget_min": 500.00,
  "budget_max": 800.00,
  "images": ["https://..."],
  "contact_name": "张老板",
  "contact_mobile": "138****0000",  // 脱敏显示
  "status": "open",
  "publisher": {
    "id": 2,
    "nickname": "张老板",
    "avatar": "https://..."
  },
  "taker": null,
  "taken_at": null,
  "created_at": "2025-10-14T10:30:00Z",
  "can_take": true,  // 当前用户是否可接单
  "can_contact": false  // 当前用户是否可查看联系方式
}
```

#### 接单
```
POST /api/v1/tasks/1/take/
Response:
{
  "message": "接单成功",
  "task": {
    "id": 1,
    "status": "taken",
    "contact_mobile": "13800138000",  // 接单后可见完整号码
    ...
  }
}
```

#### 我发布的任务
```
GET /api/v1/tasks/my-published/?status=open&page=1
Response: (同任务列表格式)
```

#### 我接的任务
```
GET /api/v1/tasks/my-taken/?page=1
Response: (同任务列表格式)
```

### 4.3 订阅接口

#### 获取我的订阅
```
GET /api/v1/subscriptions/me/
Response:
{
  "id": 1,
  "user_id": 1,
  "city_codes": ["360100", "410100"],
  "categories": ["advertising", "household"],
  "tags": ["发光字安装", "灯箱安装", "电路检修"],
  "is_active": true,
  "created_at": "2025-10-14T10:00:00Z"
}
```

#### 更新订阅
```
PUT /api/v1/subscriptions/me/
Request:
{
  "city_codes": ["360100"],
  "categories": ["advertising"],
  "tags": ["发光字安装", "灯箱安装", "字牌安装"]
}

Response:
{
  "message": "订阅更新成功",
  "subscription": {...}
}
```

### 4.4 门店接口

#### 获取门店列表
```
GET /api/v1/stores/?city=360100&skills=发光字安装&page=1&size=20
Response:
{
  "count": 50,
  "results": [
    {
      "id": 1,
      "name": "张师傅广告安装",
      "city_code": "360100",
      "city_name": "南昌市",
      "intro": "专业广告安装10年经验",
      "skills": ["发光字安装", "灯箱安装", "高空作业"],
      "avatar": "https://...",
      "cert_status": "approved",
      "complaint_count": 0,
      "created_at": "2025-10-01T00:00:00Z"
    }
  ]
}
```

#### 获取门店详情
```
GET /api/v1/stores/1/
Response:
{
  "id": 1,
  "name": "张师傅广告安装",
  "city_code": "360100",
  "city_name": "南昌市",
  "intro": "专业广告安装10年经验，服务过200+客户",
  "skills": ["发光字安装", "灯箱安装", "高空作业"],
  "avatar": "https://...",
  "cert_status": "approved",
  "cert_images": ["https://..."],
  "contact_mobile": "139****5678",  // 根据权限脱敏
  "contact_wechat": "zhang***",
  "complaint_count": 0,
  "owner": {
    "id": 5,
    "nickname": "张师傅",
    "avatar": "https://..."
  },
  "can_contact": false,  // 当前用户是否可查看完整联系方式
  "created_at": "2025-10-01T00:00:00Z"
}
```

#### 提交门店认证
```
POST /api/v1/stores/
Request:
{
  "name": "张师傅广告安装",
  "city_code": "360100",
  "intro": "专业广告安装10年经验",
  "skills": ["发光字安装", "灯箱安装"],
  "cert_images": ["https://...", "https://..."],
  "contact_mobile": "13900001234",
  "contact_wechat": "zhangshifu",
  "avatar": "https://..."
}

Response:
{
  "id": 1,
  "cert_status": "pending",
  "message": "认证申请已提交，请等待审核"
}
```

#### 更新门店信息
```
PUT /api/v1/stores/1/
Request:
{
  "intro": "更新后的简介",
  "skills": ["发光字安装", "灯箱安装", "霓虹灯安装"]
}

Response: (同门店详情)
```

### 4.5 公告接口

#### 获取公告列表
```
GET /api/v1/announcements/?page=1&size=20
Response:
{
  "count": 10,
  "results": [
    {
      "id": 1,
      "title": "平台使用规则",
      "published_at": "2025-10-14T09:00:00Z"
    }
  ]
}
```

#### 获取公告详情
```
GET /api/v1/announcements/1/
Response:
{
  "id": 1,
  "title": "平台使用规则",
  "content": "<p>详细内容...</p>",
  "published_at": "2025-10-14T09:00:00Z"
}
```

### 4.6 投诉接口

#### 提交投诉
```
POST /api/v1/complaints/
Request:
{
  "target_type": "task",  // task / store / user
  "target_id": 1,
  "reason": "发布虚假信息",
  "evidence_urls": ["https://...", "https://..."]
}

Response:
{
  "id": 1,
  "status": "pending",
  "message": "投诉已提交，我们将尽快处理"
}
```

#### 我的投诉列表
```
GET /api/v1/complaints/my/?page=1
Response:
{
  "count": 5,
  "results": [
    {
      "id": 1,
      "target_type": "task",
      "target_id": 1,
      "reason": "发布虚假信息",
      "status": "processing",
      "status_display": "处理中",
      "created_at": "2025-10-14T10:00:00Z"
    }
  ]
}
```

### 4.7 拨号记录接口

#### 记录拨号
```
POST /api/v1/call-logs/
Request:
{
  "mobile": "13800138000",
  "source_type": "task",  // task / store
  "source_id": 1
}

Response:
{
  "message": "记录成功"
}
```

#### 我的拨号记录
```
GET /api/v1/call-logs/my/?page=1
Response:
{
  "count": 20,
  "results": [
    {
      "id": 1,
      "mobile": "138****0000",
      "source_type": "task",
      "source_id": 1,
      "source_title": "招发光字安装师傅",
      "created_at": "2025-10-14T11:00:00Z"
    }
  ]
}
```

### 4.8 字典接口

#### 获取数据字典
```
GET /api/v1/dict/
Response:
{
  "categories": [
    {
      "code": "advertising",
      "name": "广告类用工",
      "tags": [
        {"code": "lightsign", "name": "发光字安装"},
        {"code": "lightbox", "name": "灯箱安装"},
        ...
      ]
    },
    ...
  ],
  "cities": [
    {
      "code": "360100",
      "name": "南昌市",
      "province": "江西省",
      "is_hot": true
    },
    ...
  ]
}
```

### 4.9 用户接口

#### 获取当前用户信息
```
GET /api/v1/users/me/
Response:
{
  "id": 1,
  "nickname": "用户昵称",
  "avatar": "https://...",
  "mobile": "138****1234",
  "role": "employer",
  "city_code": "360100",
  "city_name": "南昌市",
  "is_verified": false,
  "created_at": "2025-10-01T00:00:00Z"
}
```

#### 更新用户信息
```
PUT /api/v1/users/me/
Request:
{
  "nickname": "新昵称",
  "city_code": "360100"
}

Response: (同用户信息)
```

---

## 5. 前端开发规范

### 5.1 目录结构规范

- `pages/`：页面文件，按功能模块划分
- `components/`：公共组件，每个组件独立目录
- `api/`：接口调用，按模块划分
- `store/`：Vuex状态管理
- `utils/`：工具函数
- `static/`：静态资源

### 5.2 命名规范

- **文件命名**：kebab-case（如 `task-card.vue`）
- **组件命名**：PascalCase（如 `TaskCard`）
- **变量/函数**：camelCase（如 `getUserInfo`）
- **常量**：UPPER_CASE（如 `API_BASE_URL`）

### 5.3 网络请求封装

```javascript
// utils/request.js
import { getToken } from './auth'

const baseURL = 'https://api.bangbangpeng.com'

export default function request(options) {
  const token = getToken()
  
  return new Promise((resolve, reject) => {
    uni.request({
      url: baseURL + options.url,
      method: options.method || 'GET',
      data: options.data || {},
      header: {
        'Content-Type': 'application/json',
        'Authorization': token ? `Bearer ${token}` : '',
        ...options.header
      },
      success: (res) => {
        if (res.statusCode === 200) {
          resolve(res.data)
        } else if (res.statusCode === 401) {
          // 未授权，跳转登录
          uni.navigateTo({ url: '/pages/auth/login' })
          reject(res)
        } else {
          uni.showToast({
            title: res.data.message || '请求失败',
            icon: 'none'
          })
          reject(res)
        }
      },
      fail: (err) => {
        uni.showToast({
          title: '网络错误',
          icon: 'none'
        })
        reject(err)
      }
    })
  })
}
```

### 5.4 API调用示例

```javascript
// api/task.js
import request from '@/utils/request'

export const getTaskList = (params) => {
  return request({
    url: '/api/v1/tasks/',
    method: 'GET',
    data: params
  })
}

export const getTaskDetail = (id) => {
  return request({
    url: `/api/v1/tasks/${id}/`,
    method: 'GET'
  })
}

export const publishTask = (data) => {
  return request({
    url: '/api/v1/tasks/',
    method: 'POST',
    data
  })
}

export const takeTask = (id) => {
  return request({
    url: `/api/v1/tasks/${id}/take/`,
    method: 'POST'
  })
}
```

### 5.5 Vuex状态管理

```javascript
// store/modules/user.js
export default {
  namespaced: true,
  state: {
    userInfo: null,
    token: uni.getStorageSync('token') || null
  },
  mutations: {
    SET_USER_INFO(state, userInfo) {
      state.userInfo = userInfo
    },
    SET_TOKEN(state, token) {
      state.token = token
      uni.setStorageSync('token', token)
    },
    CLEAR_USER(state) {
      state.userInfo = null
      state.token = null
      uni.removeStorageSync('token')
    }
  },
  actions: {
    async login({ commit }, { access, user }) {
      commit('SET_TOKEN', access)
      commit('SET_USER_INFO', user)
    },
    logout({ commit }) {
      commit('CLEAR_USER')
    }
  },
  getters: {
    isLoggedIn: state => !!state.token
  }
}
```

### 5.6 页面开发示例

```vue
<!-- pages/task/list.vue -->
<template>
  <view class="task-list">
    <!-- 筛选器 -->
    <view class="filter-bar">
      <category-filter @change="handleCategoryChange" />
      <city-picker v-model="cityCode" @change="handleCityChange" />
    </view>
    
    <!-- 任务列表 -->
    <scroll-view 
      scroll-y 
      class="list-container"
      @scrolltolower="loadMore"
    >
      <task-card 
        v-for="task in taskList" 
        :key="task.id"
        :task="task"
        @click="goToDetail(task.id)"
      />
      
      <view v-if="!taskList.length" class="empty-state">
        <image src="/static/images/empty.png" />
        <text>暂无任务</text>
      </view>
      
      <view v-if="loading" class="loading">
        <uni-load-more status="loading" />
      </view>
    </scroll-view>
    
    <!-- 浮动按钮 -->
    <view class="float-btn" @click="goToPublish">
      <text>发活找人</text>
    </view>
  </view>
</template>

<script>
import { getTaskList } from '@/api/task'
import TaskCard from '@/components/TaskCard'
import CategoryFilter from '@/components/CategoryFilter'
import CityPicker from '@/components/CityPicker'

export default {
  components: {
    TaskCard,
    CategoryFilter,
    CityPicker
  },
  data() {
    return {
      taskList: [],
      cityCode: '',
      category: '',
      page: 1,
      pageSize: 20,
      hasMore: true,
      loading: false
    }
  },
  onLoad() {
    this.getCityFromLocation()
    this.loadTaskList()
  },
  methods: {
    async loadTaskList(refresh = false) {
      if (this.loading || (!this.hasMore && !refresh)) return
      
      if (refresh) {
        this.page = 1
        this.hasMore = true
      }
      
      this.loading = true
      try {
        const res = await getTaskList({
          city: this.cityCode,
          category: this.category,
          page: this.page,
          size: this.pageSize
        })
        
        if (refresh) {
          this.taskList = res.results
        } else {
          this.taskList = [...this.taskList, ...res.results]
        }
        
        this.hasMore = !!res.next
        this.page++
      } catch (err) {
        console.error('加载任务失败', err)
      } finally {
        this.loading = false
      }
    },
    
    loadMore() {
      this.loadTaskList()
    },
    
    handleCategoryChange(category) {
      this.category = category
      this.loadTaskList(true)
    },
    
    handleCityChange(cityCode) {
      this.cityCode = cityCode
      this.loadTaskList(true)
    },
    
    getCityFromLocation() {
      uni.getLocation({
        type: 'gcj02',
        success: (res) => {
          // 调用逆地理编码获取城市
          // 简化示例，实际需要调用腾讯地图API
          this.cityCode = '360100'
        }
      })
    },
    
    goToDetail(id) {
      uni.navigateTo({
        url: `/pages/task/detail?id=${id}`
      })
    },
    
    goToPublish() {
      uni.navigateTo({
        url: '/pages/task/publish'
      })
    }
  }
}
</script>

<style lang="scss" scoped>
.task-list {
  height: 100vh;
  display: flex;
  flex-direction: column;
  
  .filter-bar {
    padding: 20rpx;
    background: #fff;
    border-bottom: 1rpx solid #eee;
  }
  
  .list-container {
    flex: 1;
    padding: 20rpx;
  }
  
  .empty-state {
    text-align: center;
    padding: 100rpx 0;
    
    image {
      width: 200rpx;
      height: 200rpx;
      margin-bottom: 20rpx;
    }
    
    text {
      color: #999;
      font-size: 28rpx;
    }
  }
  
  .float-btn {
    position: fixed;
    right: 40rpx;
    bottom: 100rpx;
    width: 140rpx;
    height: 140rpx;
    border-radius: 50%;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 8rpx 20rpx rgba(102, 126, 234, 0.4);
    
    text {
      color: #fff;
      font-size: 28rpx;
      font-weight: bold;
    }
  }
}
</style>
```

---

## 6. 后端开发规范

### 6.1 Django项目配置

#### settings/base.py 核心配置
```python
import os
from pathlib import Path
from datetime import timedelta

BASE_DIR = Path(__file__).resolve().parent.parent.parent

SECRET_KEY = os.environ.get('SECRET_KEY', 'your-secret-key-here')

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # 第三方应用
    'rest_framework',
    'rest_framework_simplejwt',
    'corsheaders',
    'django_filters',
    
    # 业务应用
    'apps.users',
    'apps.tasks',
    'apps.stores',
    'apps.subscriptions',
    'apps.announcements',
    'apps.complaints',
    'apps.common',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'corsheaders.middleware.CorsMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# 数据库配置
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': os.environ.get('DB_NAME', 'bangbangpeng'),
        'USER': os.environ.get('DB_USER', 'root'),
        'PASSWORD': os.environ.get('DB_PASSWORD', ''),
        'HOST': os.environ.get('DB_HOST', 'localhost'),
        'PORT': os.environ.get('DB_PORT', '3306'),
        'OPTIONS': {
            'charset': 'utf8mb4',
            'init_command': "SET sql_mode='STRICT_TRANS_TABLES'"
        }
    }
}

# Redis配置
REDIS_URL = os.environ.get('REDIS_URL', 'redis://localhost:6379/0')

CACHES = {
    'default': {
        'BACKEND': 'django_redis.cache.RedisCache',
        'LOCATION': REDIS_URL,
        'OPTIONS': {
            'CLIENT_CLASS': 'django_redis.client.DefaultClient',
        }
    }
}

# REST Framework配置
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticatedOrReadOnly',
    ],
    'DEFAULT_PAGINATION_CLASS': 'apps.common.pagination.StandardPagination',
    'PAGE_SIZE': 20,
    'DEFAULT_FILTER_BACKENDS': [
        'django_filters.rest_framework.DjangoFilterBackend',
        'rest_framework.filters.SearchFilter',
        'rest_framework.filters.OrderingFilter',
    ],
    'EXCEPTION_HANDLER': 'apps.common.exceptions.custom_exception_handler',
}

# JWT配置
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(days=7),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=30),
    'AUTH_HEADER_TYPES': ('Bearer',),
}

# 文件上传
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

# OSS配置（阿里云）
OSS_ACCESS_KEY_ID = os.environ.get('OSS_ACCESS_KEY_ID', '')
OSS_ACCESS_KEY_SECRET = os.environ.get('OSS_ACCESS_KEY_SECRET', '')
OSS_BUCKET_NAME = os.environ.get('OSS_BUCKET_NAME', '')
OSS_ENDPOINT = os.environ.get('OSS_ENDPOINT', '')

# 微信小程序配置
WECHAT_APPID = os.environ.get('WECHAT_APPID', '')
WECHAT_SECRET = os.environ.get('WECHAT_SECRET', '')

# Celery配置
CELERY_BROKER_URL = REDIS_URL
CELERY_RESULT_BACKEND = REDIS_URL
CELERY_TASK_SERIALIZER = 'json'
CELERY_ACCEPT_CONTENT = ['json']
CELERY_TIMEZONE = 'Asia/Shanghai'
```

### 6.2 Model层示例

```python
# apps/tasks/models.py
from django.db import models
from apps.common.models import TimeStampedModel

class JobTask(TimeStampedModel):
    """任务模型"""
    
    STATUS_CHOICES = [
        ('open', '待接单'),
        ('taken', '已接单'),
        ('done', '已完成'),
        ('cancelled', '已取消'),
    ]
    
    CATEGORY_CHOICES = [
        ('decoration', '装修类用工'),
        ('advertising', '广告类用工'),
        ('household', '家居类用工'),
        ('other', '其他类用工'),
    ]
    
    title = models.CharField('标题', max_length=200)
    category = models.CharField('分类', max_length=50, choices=CATEGORY_CHOICES)
    tags = models.JSONField('工种标签', default=list)
    city_code = models.CharField('城市编码', max_length=20, db_index=True)
    address = models.CharField('详细地址', max_length=500, blank=True)
    latitude = models.DecimalField('纬度', max_digits=10, decimal_places=7, null=True, blank=True)
    longitude = models.DecimalField('经度', max_digits=10, decimal_places=7, null=True, blank=True)
    description = models.TextField('任务描述')
    budget_min = models.DecimalField('预算下限', max_digits=10, decimal_places=2, null=True, blank=True)
    budget_max = models.DecimalField('预算上限', max_digits=10, decimal_places=2, null=True, blank=True)
    images = models.JSONField('图片', default=list, blank=True)
    contact_name = models.CharField('联系人', max_length=50)
    contact_mobile = models.CharField('联系电话', max_length=11)
    status = models.CharField('状态', max_length=20, choices=STATUS_CHOICES, default='open', db_index=True)
    publisher = models.ForeignKey('users.User', on_delete=models.CASCADE, related_name='published_tasks', verbose_name='发布者')
    taker = models.ForeignKey('users.User', on_delete=models.SET_NULL, null=True, blank=True, related_name='taken_tasks', verbose_name='接单者')
    taken_at = models.DateTimeField('接单时间', null=True, blank=True)
    
    class Meta:
        db_table = 'tasks_jobtask'
        verbose_name = '任务'
        verbose_name_plural = verbose_name
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['city_code', 'category']),
            models.Index(fields=['status', 'created_at']),
        ]
    
    def __str__(self):
        return self.title
    
    def can_be_taken_by(self, user):
        """判断用户是否可以接单"""
        return (
            self.status == 'open' and
            self.publisher != user and
            not self.taker
        )
    
    def can_contact_by(self, user):
        """判断用户是否可以查看联系方式"""
        return (
            user == self.publisher or
            user == self.taker
        )
```

### 6.3 Serializer层示例

```python
# apps/tasks/serializers.py
from rest_framework import serializers
from .models import JobTask
from apps.users.serializers import UserBriefSerializer

class TaskListSerializer(serializers.ModelSerializer):
    """任务列表序列化器"""
    
    category_display = serializers.CharField(source='get_category_display', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    city_name = serializers.SerializerMethodField()
    publisher = UserBriefSerializer(read_only=True)
    
    class Meta:
        model = JobTask
        fields = [
            'id', 'title', 'category', 'category_display', 'tags',
            'city_code', 'city_name', 'address', 'description',
            'budget_min', 'budget_max', 'images', 'status', 'status_display',
            'publisher', 'created_at'
        ]
    
    def get_city_name(self, obj):
        # 从缓存或数据库获取城市名称
        from apps.common.utils import get_city_name
        return get_city_name(obj.city_code)

class TaskDetailSerializer(serializers.ModelSerializer):
    """任务详情序列化器"""
    
    category_display = serializers.CharField(source='get_category_display', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    city_name = serializers.SerializerMethodField()
    publisher = UserBriefSerializer(read_only=True)
    taker = UserBriefSerializer(read_only=True)
    contact_mobile = serializers.SerializerMethodField()
    can_take = serializers.SerializerMethodField()
    can_contact = serializers.SerializerMethodField()
    
    class Meta:
        model = JobTask
        fields = '__all__'
    
    def get_city_name(self, obj):
        from apps.common.utils import get_city_name
        return get_city_name(obj.city_code)
    
    def get_contact_mobile(self, obj):
        """根据权限返回脱敏或完整手机号"""
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            if obj.can_contact_by(request.user):
                return obj.contact_mobile
        # 脱敏显示
        mobile = obj.contact_mobile
        return f"{mobile[:3]}****{mobile[-4:]}"
    
    def get_can_take(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return obj.can_be_taken_by(request.user)
        return False
    
    def get_can_contact(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return obj.can_contact_by(request.user)
        return False

class TaskCreateSerializer(serializers.ModelSerializer):
    """任务创建序列化器"""
    
    class Meta:
        model = JobTask
        fields = [
            'title', 'category', 'tags', 'city_code', 'address',
            'latitude', 'longitude', 'description', 'budget_min',
            'budget_max', 'images', 'contact_name', 'contact_mobile'
        ]
    
    def validate_tags(self, value):
        """验证工种标签"""
        if not value or len(value) == 0:
            raise serializers.ValidationError('请至少选择一个工种')
        if len(value) > 10:
            raise serializers.ValidationError('工种标签不能超过10个')
        return value
    
    def validate_contact_mobile(self, value):
        """验证手机号"""
        import re
        if not re.match(r'^1[3-9]\d{9}$', value):
            raise serializers.ValidationError('手机号格式不正确')
        return value
    
    def create(self, validated_data):
        validated_data['publisher'] = self.context['request'].user
        return super().create(validated_data)
```

### 6.4 View层示例

```python
# apps/tasks/views.py
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from django_filters.rest_framework import DjangoFilterBackend
from django.utils import timezone

from .models import JobTask
from .serializers import (
    TaskListSerializer,
    TaskDetailSerializer,
    TaskCreateSerializer
)
from .filters import TaskFilter

class TaskViewSet(viewsets.ModelViewSet):
    """任务视图集"""
    
    queryset = JobTask.objects.select_related('publisher', 'taker').all()
    filter_backends = [DjangoFilterBackend]
    filterset_class = TaskFilter
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    def get_serializer_class(self):
        if self.action == 'list':
            return TaskListSerializer
        elif self.action == 'create':
            return TaskCreateSerializer
        return TaskDetailSerializer
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # 根据不同action过滤
        if self.action == 'my_published':
            queryset = queryset.filter(publisher=self.request.user)
        elif self.action == 'my_taken':
            queryset = queryset.filter(taker=self.request.user)
        
        return queryset
    
    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def take(self, request, pk=None):
        """接单"""
        task = self.get_object()
        user = request.user
        
        # 检查是否可以接单
        if not task.can_be_taken_by(user):
            return Response(
                {'message': '该任务不可接单'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # 更新任务状态
        task.status = 'taken'
        task.taker = user
        task.taken_at = timezone.now()
        task.save()
        
        # 发送通知给发布者（使用Celery异步）
        from apps.subscriptions.tasks import notify_task_taken
        notify_task_taken.delay(task.id)
        
        serializer = self.get_serializer(task)
        return Response({
            'message': '接单成功',
            'task': serializer.data
        })
    
    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def my_published(self, request):
        """我发布的任务"""
        queryset = self.filter_queryset(self.get_queryset())
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def my_taken(self, request):
        """我接的任务"""
        queryset = self.filter_queryset(self.get_queryset())
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
```

### 6.5 Filter过滤器示例

```python
# apps/tasks/filters.py
from django_filters import rest_framework as filters
from .models import JobTask

class TaskFilter(filters.FilterSet):
    """任务过滤器"""
    
    city = filters.CharFilter(field_name='city_code', lookup_expr='exact')
    category = filters.CharFilter(field_name='category', lookup_expr='exact')
    tags = filters.CharFilter(method='filter_tags')
    status = filters.CharFilter(field_name='status', lookup_expr='exact')
    sort = filters.CharFilter(method='filter_sort')
    
    class Meta:
        model = JobTask
        fields = ['city', 'category', 'tags', 'status']
    
    def filter_tags(self, queryset, name, value):
        """按工种标签筛选"""
        if value:
            tags = value.split(',')
            # 使用JSON字段查询（MySQL 5.7+）
            from django.db.models import Q
            q = Q()
            for tag in tags:
                q |= Q(tags__contains=tag)
            return queryset.filter(q)
        return queryset
    
    def filter_sort(self, queryset, name, value):
        """排序"""
        if value == 'latest':
            return queryset.order_by('-created_at')
        elif value == 'budget':
            return queryset.order_by('-budget_max')
        return queryset
```

---

## 7. 开发环境搭建

### 7.1 后端环境搭建

#### 安装依赖
```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# macOS/Linux:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# 安装依赖
pip install -r requirements/dev.txt
```

#### requirements/base.txt
```
Django==4.2.8
djangorestframework==3.14.0
djangorestframework-simplejwt==5.3.1
django-cors-headers==4.3.1
django-filter==23.5
django-redis==5.4.0
mysqlclient==2.2.1
celery==5.3.4
redis==5.0.1
Pillow==10.1.0
requests==2.31.0
python-dotenv==1.0.0
oss2==2.18.3
```

#### 配置环境变量
```bash
# .env
DEBUG=True
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1

# Database
DB_NAME=bangbangpeng
DB_USER=root
DB_PASSWORD=your-password
DB_HOST=localhost
DB_PORT=3306

# Redis
REDIS_URL=redis://localhost:6379/0

# WeChat
WECHAT_APPID=your-appid
WECHAT_SECRET=your-secret

# OSS
OSS_ACCESS_KEY_ID=your-access-key
OSS_ACCESS_KEY_SECRET=your-secret-key
OSS_BUCKET_NAME=your-bucket
OSS_ENDPOINT=oss-cn-hangzhou.aliyuncs.com
```

#### 初始化数据库
```bash
# 创建数据库
mysql -u root -p
CREATE DATABASE bangbangpeng CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

# 迁移数据库
python manage.py makemigrations
python manage.py migrate

# 创建超级用户
python manage.py createsuperuser

# 加载初始数据
python manage.py loaddata initial_data.json
```

#### 启动服务
```bash
# 启动Django
python manage.py runserver 0.0.0.0:8000

# 启动Celery（新终端）
celery -A config worker -l info

# 启动Celery Beat（定时任务，新终端）
celery -A config beat -l info
```

### 7.2 前端环境搭建

#### 安装HBuilderX
- 下载地址：https://www.dcloud.io/hbuilderx.html
- 安装uniapp插件

#### 创建项目
1. 打开HBuilderX
2. 文件 -> 新建 -> 项目
3. 选择uni-app，填写项目名称
4. 选择默认模板

#### 安装依赖
```bash
# 进入项目目录
cd bangbangpeng-miniapp

# 安装uView UI
npm install uview-ui@2.0.36

# 或使用yarn
yarn add uview-ui@2.0.36
```

#### 配置uView UI
```javascript
// main.js
import uView from 'uview-ui'
Vue.use(uView)

// App.vue
<style lang="scss">
@import 'uview-ui/index.scss';
</style>

// uni.scss
@import 'uview-ui/theme.scss';
```

#### 配置API地址
```javascript
// utils/config.js
export const API_BASE_URL = process.env.NODE_ENV === 'development'
  ? 'http://localhost:8000'
  : 'https://api.bangbangpeng.com'
```

#### 微信小程序配置
```json
// manifest.json
{
  "mp-weixin": {
    "appid": "你的小程序AppID",
    "setting": {
      "urlCheck": false,
      "minified": true
    },
    "permission": {
      "scope.userLocation": {
        "desc": "获取您的位置信息，用于匹配附近任务"
      }
    }
  }
}
```

#### 运行项目
1. HBuilderX -> 运行 -> 运行到小程序模拟器 -> 微信开发者工具
2. 首次运行会自动打开微信开发者工具
3. 在微信开发者工具中查看效果

---

## 8. 部署方案

### 8.1 后端部署

#### 使用Docker部署（推荐）

**Dockerfile**
```dockerfile
FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1

WORKDIR /app

# 安装系统依赖
RUN apt-get update && apt-get install -y \
    gcc \
    default-libmysqlclient-dev \
    && rm -rf /var/lib/apt/lists/*

# 安装Python依赖
COPY requirements/prod.txt .
RUN pip install --no-cache-dir -r prod.txt

# 复制项目文件
COPY . .

# 收集静态文件
RUN python manage.py collectstatic --noinput

EXPOSE 8000

CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "4"]
```

**docker-compose.yml**
```yaml
version: '3.8'

services:
  db:
    image: mysql:8.0
    environment:
      MYSQL_DATABASE: bangbangpeng
      MYSQL_ROOT_PASSWORD: ${DB_PASSWORD}
    volumes:
      - mysql_data:/var/lib/mysql
    ports:
      - "3306:3306"
  
  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
  
  web:
    build: .
    command: gunicorn config.wsgi:application --bind 0.0.0.0:8000 --workers 4
    volumes:
      - .:/app
      - static_volume:/app/static
      - media_volume:/app/media
    ports:
      - "8000:8000"
    env_file:
      - .env
    depends_on:
      - db
      - redis
  
  celery:
    build: .
    command: celery -A config worker -l info
    volumes:
      - .:/app
    env_file:
      - .env
    depends_on:
      - db
      - redis
  
  celery-beat:
    build: .
    command: celery -A config beat -l info
    volumes:
      - .:/app
    env_file:
      - .env
    depends_on:
      - db
      - redis
  
  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - static_volume:/app/static
      - media_volume:/app/media
      - ./ssl:/etc/nginx/ssl
    depends_on:
      - web

volumes:
  mysql_data:
  static_volume:
  media_volume:
```

**nginx.conf**
```nginx
upstream django {
    server web:8000;
}

server {
    listen 80;
    server_name api.bangbangpeng.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl;
    server_name api.bangbangpeng.com;
    
    ssl_certificate /etc/nginx/ssl/cert.pem;
    ssl_certificate_key /etc/nginx/ssl/key.pem;
    
    client_max_body_size 10M;
    
    location /static/ {
        alias /app/static/;
    }
    
    location /media/ {
        alias /app/media/;
    }
    
    location / {
        proxy_pass http://django;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

#### 部署步骤
```bash
# 1. 上传代码到服务器
git clone https://github.com/your-repo/bangbangpeng-backend.git
cd bangbangpeng-backend

# 2. 配置环境变量
cp .env.example .env
vim .env  # 修改生产环境配置

# 3. 启动服务
docker-compose up -d

# 4. 初始化数据库
docker-compose exec web python manage.py migrate
docker-compose exec web python manage.py loaddata initial_data.json

# 5. 创建管理员账号
docker-compose exec web python manage.py createsuperuser

# 6. 查看日志
docker-compose logs -f
```

### 8.2 前端部署

#### 小程序发布流程

1. **构建发布版本**
   - HBuilderX -> 发行 -> 小程序-微信
   - 填写版本号和项目备注
   - 点击发行

2. **上传到微信后台**
   - 打开微信开发者工具
   - 上传代码到微信后台
   - 填写版本说明

3. **提交审核**
   - 登录微信公众平台
   - 进入开发管理 -> 版本管理
   - 选择提交审核
   - 填写功能说明、测试账号等信息

4. **发布上线**
   - 审核通过后，点击发布
   - 设置体验版、灰度发布等

#### CDN配置（H5版本）
```bash
# 打包H5版本
npm run build:h5

# 上传到CDN
# 使用阿里云OSS、腾讯云COS等
ossutil cp -r unpackage/dist/build/h5/ oss://your-bucket/h5/ -f
```

---

## 9. 测试方案

### 9.1 后端测试

#### 单元测试
```python
# apps/tasks/tests.py
from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import JobTask

User = get_user_model()

class TaskModelTest(TestCase):
    def setUp(self):
        self.user1 = User.objects.create_user(
            openid='test_openid_1',
            nickname='测试用户1'
        )
        self.user2 = User.objects.create_user(
            openid='test_openid_2',
            nickname='测试用户2'
        )
        self.task = JobTask.objects.create(
            title='测试任务',
            category='advertising',
            tags=['发光字安装'],
            city_code='360100',
            description='测试描述',
            contact_name='张三',
            contact_mobile='13800138000',
            publisher=self.user1
        )
    
    def test_can_be_taken_by(self):
        """测试接单权限"""
        # 发布者不能接自己的单
        self.assertFalse(self.task.can_be_taken_by(self.user1))
        
        # 其他用户可以接单
        self.assertTrue(self.task.can_be_taken_by(self.user2))
        
        # 已接单后不能再次接单
        self.task.status = 'taken'
        self.task.taker = self.user2
        self.task.save()
        self.assertFalse(self.task.can_be_taken_by(self.user2))
    
    def test_can_contact_by(self):
        """测试联系权限"""
        # 发布者可以查看联系方式
        self.assertTrue(self.task.can_contact_by(self.user1))
        
        # 接单前，其他用户不能查看
        self.assertFalse(self.task.can_contact_by(self.user2))
        
        # 接单后，接单者可以查看
        self.task.taker = self.user2
        self.assertTrue(self.task.can_contact_by(self.user2))
```

#### 运行测试
```bash
# 运行所有测试
python manage.py test

# 运行指定应用测试
python manage.py test apps.tasks

# 生成覆盖率报告
coverage run --source='.' manage.py test
coverage report
coverage html
```

### 9.2 前端测试

#### 使用uni-app自动化测试
```javascript
// tests/task-list.spec.js
describe('任务列表页', () => {
  let page
  
  beforeAll(async () => {
    page = await program.navigateTo('/pages/task/list')
    await page.waitFor(500)
  })
  
  it('页面加载正常', async () => {
    expect.assertions(1)
    const title = await page.$('.page-title')
    expect(title).toBeTruthy()
  })
  
  it('任务卡片点击跳转', async () => {
    const card = await page.$('.task-card')
    await card.tap()
    await page.waitFor(500)
    expect(page.path).toBe('pages/task/detail')
  })
})
```

---

## 10. 项目开发流程

### 10.1 开发流程（2周Sprint）

#### Sprint 1: 基础功能（第1-2周）
**后端任务：**
- [ ] 搭建Django项目框架
- [ ] 配置数据库、Redis、Celery
- [ ] 实现用户模型和微信登录
- [ ] 实现任务模块（发布、列表、详情、接单）
- [ ] 实现数据字典管理
- [ ] 编写API文档

**前端任务：**
- [ ] 创建uniapp项目
- [ ] 配置页面路由和底部Tab
- [ ] 实现微信登录流程
- [ ] 实现首页（任务列表、分类筛选、城市切换）
- [ ] 实现任务详情页
- [ ] 实现发布任务页
- [ ] 实现我的页面

#### Sprint 2: 门店与订阅（第3-4周）
**后端任务：**
- [ ] 实现门店模块（认证、列表、详情）
- [ ] 实现订阅模块（保存、查询）
- [ ] 实现订阅推送（Celery异步任务）
- [ ] 实现公告模块
- [ ] 实现拨号记录

**前端任务：**
- [ ] 实现门店认证页
- [ ] 实现门店列表和详情
- [ ] 实现来活提醒（订阅设置）
- [ ] 实现公告列表和详情
- [ ] 实现拨号记录页
- [ ] 集成微信订阅消息

#### Sprint 3: 投诉与优化（第5-6周）
**后端任务：**
- [ ] 实现投诉模块
- [ ] 添加内容审核（脏词过滤）
- [ ] 添加频率限制（防刷）
- [ ] 性能优化（数据库索引、缓存）
- [ ] 编写单元测试

**前端任务：**
- [ ] 实现投诉举报页
- [ ] 实现我的投诉列表
- [ ] UI/UX优化
- [ ] 性能优化（分页、懒加载、图片压缩）
- [ ] 错误处理和用户提示优化

#### Sprint 4: 测试与发布（第7-8周）
**后端任务：**
- [ ] 完善单元测试
- [ ] 接口压力测试
- [ ] 安全加固
- [ ] 部署到生产环境
- [ ] 配置监控和日志

**前端任务：**
- [ ] 完整功能测试
- [ ] 兼容性测试
- [ ] 提交微信审核
- [ ] 准备运营素材
- [ ] 发布上线

### 10.2 Git工作流

```bash
# 主分支
main         # 生产环境
develop      # 开发环境

# 功能分支
feature/user-auth          # 用户认证
feature/task-module        # 任务模块
feature/store-module       # 门店模块
feature/subscription       # 订阅功能

# 修复分支
hotfix/fix-login-bug       # 紧急修复

# 发布分支
release/v1.0.0             # 版本发布
```

### 10.3 代码审查规范

- 每个Pull Request必须经过至少1人审查
- 检查代码规范（PEP8、ESLint）
- 检查是否有单元测试
- 检查是否有安全隐患
- 检查性能优化点

---

## 11. 监控与运维

### 11.1 日志管理

```python
# config/settings/base.py
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {message}',
            'style': '{',
        },
    },
    'handlers': {
        'file': {
            'level': 'INFO',
            'class': 'logging.handlers.RotatingFileHandler',
            'filename': 'logs/django.log',
            'maxBytes': 1024 * 1024 * 10,  # 10MB
            'backupCount': 5,
            'formatter': 'verbose',
        },
        'error_file': {
            'level': 'ERROR',
            'class': 'logging.handlers.RotatingFileHandler',
            'filename': 'logs/error.log',
            'maxBytes': 1024 * 1024 * 10,
            'backupCount': 5,
            'formatter': 'verbose',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['file'],
            'level': 'INFO',
            'propagate': True,
        },
        'apps': {
            'handlers': ['file', 'error_file'],
            'level': 'INFO',
            'propagate': False,
        },
    },
}
```

### 11.2 性能监控

- 使用Django Debug Toolbar（开发环境）
- 使用Sentry监控错误
- 使用Prometheus + Grafana监控系统指标
- 配置数据库慢查询日志

### 11.3 备份策略

```bash
# 数据库备份脚本
#!/bin/bash
BACKUP_DIR="/backup/mysql"
DATE=$(date +%Y%m%d_%H%M%S)
mysqldump -u root -p bangbangpeng > $BACKUP_DIR/bangbangpeng_$DATE.sql
# 保留最近7天的备份
find $BACKUP_DIR -name "*.sql" -mtime +7 -delete
```

### 11.4 安全加固

- 启用HTTPS
- 配置CORS白名单
- 设置请求频率限制
- 定期更新依赖包
- 敏感信息加密存储
- 定期备份数据

---

## 12. 附录

### 12.1 常用命令

```bash
# Django
python manage.py makemigrations      # 生成迁移文件
python manage.py migrate             # 执行迁移
python manage.py createsuperuser     # 创建管理员
python manage.py shell               # 进入shell
python manage.py dbshell             # 进入数据库shell

# Docker
docker-compose up -d                 # 启动服务
docker-compose down                  # 停止服务
docker-compose logs -f web           # 查看日志
docker-compose exec web bash         # 进入容器

# Git
git checkout -b feature/xxx          # 创建功能分支
git add .                            # 添加所有更改
git commit -m "feat: xxx"            # 提交
git push origin feature/xxx          # 推送
```

### 12.2 常见问题

**Q: 微信登录失败？**
A: 检查WECHAT_APPID和WECHAT_SECRET配置是否正确

**Q: 图片上传失败？**
A: 检查OSS配置，确认Bucket权限设置

**Q: Celery任务不执行？**
A: 检查Redis连接，确认Celery worker是否启动

**Q: 跨域问题？**
A: 配置CORS_ALLOWED_ORIGINS，添加小程序域名

### 12.3 参考资料

- Django官方文档：https://docs.djangoproject.com/
- Django REST Framework：https://www.django-rest-framework.org/
- uniapp官方文档：https://uniapp.dcloud.io/
- 微信小程序开发文档：https://developers.weixin.qq.com/miniprogram/dev/framework/

---

**文档更新日期：2025-10-14**  
**维护人员：开发团队**

