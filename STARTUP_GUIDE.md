# 「帮帮碰」项目启动指南

## 📋 项目概述

「帮帮碰」是一个基于 Django + uni-app 的零工兼职平台，包含：
- **后端服务**：Django REST API
- **小程序前端**：uni-app 微信小程序
- **管理后台**：Web 管理端（待开发）

## 🛠️ 环境要求

### 后端环境
- Python 3.8+
- MySQL 8.0+
- Redis 6.0+
- Node.js 14+ (用于前端开发)

### 前端环境
- HBuilderX 或 微信开发者工具
- Node.js 14+

## 🚀 后端启动步骤

### 1. 环境准备

```bash
# 进入后端目录
cd backend

# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

### 2. 安装依赖

```bash
# 安装开发环境依赖
pip install -r requirements/dev.txt
```

### 3. 数据库配置

#### 创建 MySQL 数据库
```sql
CREATE DATABASE bangbangpeng CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

#### 配置环境变量
```bash
# 复制环境变量模板
cp .env.example .env

# 编辑 .env 文件，修改数据库配置
# DB_NAME=bangbangpeng
# DB_USER=root
# DB_PASSWORD=your-mysql-password
# DB_HOST=localhost
# DB_PORT=3306
```

### 4. 数据库迁移

```bash
# 生成迁移文件
python manage.py makemigrations

# 执行迁移
python manage.py migrate

# 创建超级用户
python manage.py createsuperuser
```

### 5. 初始化基础数据

```bash
# 创建分类、工种标签、城市等基础数据
python manage.py init_data
```

### 6. 启动服务

```bash
# 启动 Django 开发服务器
python manage.py runserver 0.0.0.0:8000

# 新终端启动 Celery Worker（可选）
celery -A config worker -l info

# 新终端启动 Celery Beat（可选）
celery -A config beat -l info
```

### 7. 验证后端服务

访问以下地址验证服务是否正常：
- API 根路径：http://localhost:8000/api/v1/
- 管理后台：http://localhost:8000/admin/
- 数据字典：http://localhost:8000/api/v1/dict/

## 📱 前端启动步骤

### 1. 环境准备

```bash
# 进入前端目录
cd front-uni

# 安装依赖
npm install
```

### 2. 配置 API 地址

编辑 `utils/config.js` 文件：

```javascript
// 开发环境
export const API_BASE_URL = 'http://localhost:8000'

// 生产环境
// export const API_BASE_URL = 'https://api.bangbangpeng.com'
```

### 3. 微信小程序配置

#### 方法一：使用 HBuilderX
1. 打开 HBuilderX
2. 文件 -> 打开目录 -> 选择 `front-uni` 目录
3. 运行 -> 运行到小程序模拟器 -> 微信开发者工具

#### 方法二：使用微信开发者工具
1. 编译项目：
```bash
npm run dev:mp-weixin
```

2. 打开微信开发者工具
3. 导入项目：选择 `front-uni/unpackage/dist/dev/mp-weixin` 目录
4. 配置 AppID：`wx1d7fa7c87f2534d0`

### 4. H5 版本启动（可选）

```bash
# 启动 H5 开发服务器
npm run dev:h5

# 访问：http://localhost:8080
```

## 🔧 常见问题解决

### 后端问题

#### 1. 数据库连接失败
```bash
# 检查 MySQL 服务是否启动
# Windows: 服务管理器
# macOS: brew services start mysql
# Linux: systemctl start mysql

# 检查数据库配置
python manage.py dbshell
```

#### 2. Redis 连接失败
```bash
# 检查 Redis 服务
redis-cli ping

# 启动 Redis
# Windows: 下载 Redis for Windows
# macOS: brew services start redis
# Linux: systemctl start redis
```

#### 3. 依赖安装失败
```bash
# 升级 pip
pip install --upgrade pip

# 使用国内镜像
pip install -r requirements/dev.txt -i https://pypi.tuna.tsinghua.edu.cn/simple/
```

### 前端问题

#### 1. npm 安装失败
```bash
# 使用国内镜像
npm config set registry https://registry.npmmirror.com

# 或使用 yarn
npm install -g yarn
yarn install
```

#### 2. 微信开发者工具无法打开
- 确保已安装微信开发者工具
- 检查项目路径是否正确
- 重新编译项目

#### 3. API 请求失败
- 检查后端服务是否启动
- 检查 API_BASE_URL 配置
- 查看浏览器控制台错误信息

## 📊 项目结构说明

```
零工兼职平台小程序-all/
├── backend/                 # Django 后端
│   ├── config/             # 项目配置
│   ├── apps/               # 业务模块
│   │   ├── common/         # 公共模块
│   │   ├── users/          # 用户模块
│   │   ├── tasks/          # 任务模块
│   │   ├── stores/         # 门店模块
│   │   ├── subscriptions/  # 订阅模块
│   │   ├── announcements/  # 公告模块
│   │   └── complaints/     # 投诉模块
│   ├── requirements/       # 依赖文件
│   └── manage.py          # Django 管理脚本
├── front-uni/              # uni-app 前端
│   ├── pages/             # 页面
│   ├── components/        # 组件
│   ├── api/               # API 接口
│   ├── store/             # Vuex 状态管理
│   ├── utils/             # 工具函数
│   └── static/            # 静态资源
├── doc/                   # 设计文档
└── README.md             # 项目说明
```

## 🎯 开发建议

### 后端开发
1. 使用虚拟环境隔离依赖
2. 遵循 Django 最佳实践
3. 编写单元测试
4. 使用 Git 进行版本控制

### 前端开发
1. 遵循 Vue 官方风格指南
2. 使用 ESLint 检查代码质量
3. 组件化开发
4. 响应式设计

## 📞 技术支持

如遇到问题，请：
1. 查看本文档的常见问题部分
2. 检查项目 README 文件
3. 查看设计文档：`doc/项目开发文档_Django_Uniapp.md`
4. 提交 Issue 或联系开发团队

---

**祝您开发愉快！** 🎉
