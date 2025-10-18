# 「帮帮碰」后端项目

基于 Django + Django REST Framework 的零工兼职平台后端服务

## 技术栈

- Python 3.11+
- Django 4.2 LTS
- Django REST Framework 3.14+
- MySQL 8.0
- Redis 7.0+
- Celery 5.3+

## 项目结构

```
backend/
├── config/                    # 项目配置
│   ├── settings/             # 分环境配置
│   ├── urls.py              # 主路由
│   ├── wsgi.py              # WSGI配置
│   └── celery.py            # Celery配置
├── apps/                     # 应用模块
│   ├── common/              # 公共模块
│   ├── users/               # 用户模块
│   ├── tasks/               # 任务模块
│   ├── stores/              # 门店模块
│   ├── subscriptions/       # 订阅模块
│   ├── announcements/       # 公告模块
│   └── complaints/          # 投诉模块
├── requirements/             # 依赖文件
├── logs/                    # 日志目录
└── manage.py                # Django管理脚本
```

## 快速开始

### 1. 创建虚拟环境

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 2. 安装依赖

```bash
pip install -r requirements/dev.txt
```

### 3. 配置环境变量

复制 `.env.example` 为 `.env` 并修改配置：

```bash
cp .env.example .env
```

### 4. 创建数据库

```bash
mysql -u root -p
CREATE DATABASE bangbangpeng CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 5. 运行迁移

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. 创建超级用户

```bash
python manage.py createsuperuser
```

### 7. 启动服务

```bash
# 启动 Django 开发服务器
python manage.py runserver 0.0.0.0:8000

# 启动 Celery Worker（新终端）
celery -A config worker -l info

# 启动 Celery Beat（新终端）
celery -A config beat -l info
```

## API 文档

启动服务后访问：
- 管理后台：http://localhost:8000/admin/
- API 根路径：http://localhost:8000/api/v1/

### 主要 API 端点

- `/api/v1/auth/wechat/login/` - 微信登录
- `/api/v1/tasks/` - 任务管理
- `/api/v1/stores/` - 门店管理
- `/api/v1/subscriptions/me/` - 订阅管理
- `/api/v1/announcements/` - 公告列表
- `/api/v1/complaints/` - 投诉管理

## 开发规范

### 代码风格

- 遵循 PEP 8
- 使用 Black 格式化代码
- 使用 isort 排序导入

### 提交规范

- feat: 新功能
- fix: 修复bug
- docs: 文档更新
- style: 代码格式调整
- refactor: 重构
- test: 测试相关
- chore: 构建/工具相关

## 部署

参考 `项目开发文档_Django_Uniapp.md` 第8章部署方案

## 许可证

Copyright © 2025 帮帮碰团队

