#!/bin/bash

# 启动脚本
echo "启动帮帮碰后端服务..."

# 检查虚拟环境
if [ ! -d "venv" ]; then
    echo "创建虚拟环境..."
    python3 -m venv venv
fi

# 激活虚拟环境
echo "激活虚拟环境..."
source venv/bin/activate

# 安装依赖
echo "安装依赖..."
pip install -r requirements/dev.txt

# 检查环境变量
if [ ! -f ".env" ]; then
    echo "复制环境变量文件..."
    cp .env.example .env
    echo "请编辑 .env 文件配置数据库等信息"
fi

# 数据库迁移
echo "执行数据库迁移..."
python manage.py makemigrations
python manage.py migrate

# 创建超级用户（如果不存在）
echo "检查超级用户..."
python manage.py shell -c "
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(is_superuser=True).exists():
    User.objects.create_superuser(
        openid='admin',
        nickname='管理员',
        mobile='13800138000'
    )
    print('创建超级用户: admin / 13800138000')
else:
    print('超级用户已存在')
"

# 启动服务
echo "启动Django服务..."
python manage.py runserver 0.0.0.0:8000

