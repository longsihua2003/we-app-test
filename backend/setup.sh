# 开发环境启动脚本（可选）

#!/bin/bash

echo "🚀 启动帮帮碰开发环境..."

# 检查 Python 环境
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 未安装，请先安装 Python 3.8+"
    exit 1
fi

# 检查 MySQL
if ! command -v mysql &> /dev/null; then
    echo "❌ MySQL 未安装，请先安装 MySQL 8.0+"
    exit 1
fi

# 检查 Redis
if ! command -v redis-cli &> /dev/null; then
    echo "❌ Redis 未安装，请先安装 Redis 6.0+"
    exit 1
fi

echo "✅ 环境检查通过"

# 进入后端目录
cd backend

# 检查虚拟环境
if [ ! -d "venv" ]; then
    echo "📦 创建虚拟环境..."
    python3 -m venv venv
fi

# 激活虚拟环境
echo "🔧 激活虚拟环境..."
source venv/bin/activate

# 安装依赖
echo "📥 安装依赖..."
pip install -r requirements/dev.txt

# 检查环境变量
if [ ! -f ".env" ]; then
    echo "⚙️ 创建环境变量文件..."
    cp .env.example .env
    echo "请编辑 .env 文件配置数据库等信息"
fi

# 数据库迁移
echo "🗄️ 执行数据库迁移..."
python manage.py makemigrations
python manage.py migrate

# 初始化数据
echo "📊 初始化基础数据..."
python manage.py init_data

echo "🎉 后端环境准备完成！"
echo "运行以下命令启动服务："
echo "  python manage.py runserver"
echo ""
echo "访问地址："
echo "  API: http://localhost:8000/api/v1/"
echo "  管理后台: http://localhost:8000/admin/"

