# 帮帮碰 API 测试文档

## 基础信息

- **Base URL**: `http://localhost:8000/api/v1`
- **认证方式**: JWT Bearer Token
- **Content-Type**: `application/json`

## 认证流程

### 1. 微信登录
```http
POST /api/v1/auth/wechat/login/
Content-Type: application/json

{
    "code": "微信授权码"
}
```

**响应示例**:
```json
{
    "success": true,
    "message": "登录成功",
    "data": {
        "user": {
            "id": 1,
            "openid": "wx_openid_123",
            "nickname": "用户昵称",
            "avatar": "头像URL",
            "mobile": "13800138000",
            "role": "employer",
            "is_verified": true
        },
        "tokens": {
            "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
            "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
        }
    }
}
```

### 2. Token刷新
```http
POST /api/v1/auth/token/refresh/
Content-Type: application/json

{
    "refresh": "refresh_token"
}
```

## 用户相关API

### 1. 获取用户信息
```http
GET /api/v1/users/users/me/
Authorization: Bearer <access_token>
```

### 2. 更新用户信息
```http
PUT /api/v1/users/users/me/
Authorization: Bearer <access_token>
Content-Type: application/json

{
    "nickname": "新昵称",
    "avatar": "头像URL",
    "city_code": "110100"
}
```

### 3. 绑定手机号
```http
POST /api/v1/users/users/bind-mobile/
Authorization: Bearer <access_token>
Content-Type: application/json

{
    "mobile": "13800138000",
    "code": "123456"
}
```

## 任务相关API

### 1. 获取任务列表
```http
GET /api/v1/tasks/?page=1&page_size=20&category=delivery&city=110100&status=pending
```

**查询参数**:
- `page`: 页码
- `page_size`: 每页数量
- `category`: 任务分类 (delivery, cleaning, maintenance, other)
- `city`: 城市编码
- `status`: 任务状态 (pending, taken, completed, cancelled)
- `tags`: 工种标签，多个用逗号分隔
- `search`: 搜索关键词

### 2. 获取任务详情
```http
GET /api/v1/tasks/{task_id}/
Authorization: Bearer <access_token>
```

### 3. 发布任务
```http
POST /api/v1/tasks/
Authorization: Bearer <access_token>
Content-Type: application/json

{
    "title": "任务标题",
    "category": "delivery",
    "tags": ["快递", "配送"],
    "city_code": "110100",
    "address": "详细地址",
    "latitude": 39.9042,
    "longitude": 116.4074,
    "description": "任务描述",
    "budget_min": 50,
    "budget_max": 100,
    "images": ["图片URL1", "图片URL2"],
    "contact_name": "联系人",
    "contact_mobile": "13800138000"
}
```

### 4. 接单
```http
POST /api/v1/tasks/{task_id}/take/
Authorization: Bearer <access_token>
```

### 5. 完成任务
```http
POST /api/v1/tasks/{task_id}/complete/
Authorization: Bearer <access_token>
```

### 6. 取消任务
```http
POST /api/v1/tasks/{task_id}/cancel/
Authorization: Bearer <access_token>
Content-Type: application/json

{
    "reason": "取消原因"
}
```

### 7. 获取我发布的任务
```http
GET /api/v1/tasks/my-published/
Authorization: Bearer <access_token>
```

### 8. 获取我接取的任务
```http
GET /api/v1/tasks/my-taken/
Authorization: Bearer <access_token>
```

## 门店相关API

### 1. 获取门店列表
```http
GET /api/v1/stores/?page=1&page_size=20&city=110100&skills=快递,配送
```

**查询参数**:
- `page`: 页码
- `page_size`: 每页数量
- `city`: 城市编码
- `skills`: 技能标签，多个用逗号分隔
- `search`: 搜索关键词

### 2. 获取门店详情
```http
GET /api/v1/stores/{store_id}/
```

### 3. 提交门店认证
```http
POST /api/v1/stores/
Authorization: Bearer <access_token>
Content-Type: application/json

{
    "name": "门店名称",
    "intro": "门店介绍",
    "city_code": "110100",
    "address": "门店地址",
    "latitude": 39.9042,
    "longitude": 116.4074,
    "skills": ["快递", "配送"],
    "images": ["营业执照URL", "门店照片URL"],
    "contact_name": "联系人",
    "contact_mobile": "13800138000"
}
```

### 4. 更新门店信息
```http
PUT /api/v1/stores/{store_id}/
Authorization: Bearer <access_token>
Content-Type: application/json

{
    "name": "新门店名称",
    "intro": "新门店介绍",
    "skills": ["快递", "配送", "清洁"]
}
```

## 订阅相关API

### 1. 获取我的订阅
```http
GET /api/v1/subscriptions/me/
Authorization: Bearer <access_token>
```

### 2. 更新我的订阅
```http
PUT /api/v1/subscriptions/me/
Authorization: Bearer <access_token>
Content-Type: application/json

{
    "categories": ["delivery", "cleaning"],
    "city_codes": ["110100", "110200"],
    "skills": ["快递", "配送"],
    "budget_min": 50,
    "budget_max": 200,
    "is_active": true
}
```

## 公告相关API

### 1. 获取公告列表
```http
GET /api/v1/announcements/?page=1&page_size=20&type=system
```

**查询参数**:
- `page`: 页码
- `page_size`: 每页数量
- `type`: 公告类型 (system, activity, notice)

### 2. 获取公告详情
```http
GET /api/v1/announcements/{announcement_id}/
```

## 投诉相关API

### 1. 获取投诉列表
```http
GET /api/v1/complaints/
Authorization: Bearer <access_token>
```

### 2. 提交投诉
```http
POST /api/v1/complaints/
Authorization: Bearer <access_token>
Content-Type: application/json

{
    "type": "task",
    "target_id": 1,
    "reason": "投诉原因",
    "description": "详细描述",
    "images": ["图片URL1", "图片URL2"]
}
```

## 拨号记录API

### 1. 获取拨号记录
```http
GET /api/v1/users/call-logs/
Authorization: Bearer <access_token>
```

### 2. 创建拨号记录
```http
POST /api/v1/users/call-logs/
Authorization: Bearer <access_token>
Content-Type: application/json

{
    "mobile": "13800138000",
    "source_type": "task",
    "source_id": 1
}
```

## 公共API

### 1. 获取字典数据
```http
GET /api/v1/dict/?type=task_category
```

### 2. 获取城市列表
```http
GET /api/v1/cities/
```

### 3. 获取任务分类
```http
GET /api/v1/categories/
```

### 4. 获取工种标签
```http
GET /api/v1/job-tags/
```

### 5. 上传单张图片
```http
POST /api/v1/upload/image/
Authorization: Bearer <access_token>
Content-Type: multipart/form-data

file: <图片文件>
```

### 6. 上传多张图片
```http
POST /api/v1/upload/images/
Authorization: Bearer <access_token>
Content-Type: multipart/form-data

files: <图片文件1>, <图片文件2>
```

## 错误响应格式

```json
{
    "success": false,
    "message": "错误信息",
    "data": null,
    "errors": {
        "field_name": ["具体错误信息"]
    }
}
```

## 常见HTTP状态码

- `200`: 成功
- `201`: 创建成功
- `400`: 请求参数错误
- `401`: 未认证
- `403`: 无权限
- `404`: 资源不存在
- `500`: 服务器错误

## 测试工具推荐

1. **Postman**: 图形化API测试工具
2. **curl**: 命令行测试工具
3. **Swagger UI**: http://localhost:8000/swagger/
4. **ReDoc**: http://localhost:8000/redoc/

## 测试步骤

1. 启动Django服务: `python manage.py runserver`
2. 访问Swagger文档: http://localhost:8000/swagger/
3. 使用微信登录获取token
4. 在请求头中添加: `Authorization: Bearer <token>`
5. 测试各个API接口

## 注意事项

1. 所有需要认证的接口都需要在请求头中携带JWT token
2. 图片上传使用multipart/form-data格式
3. 分页参数page从1开始
4. 城市编码使用国家标准编码
5. 经纬度使用WGS84坐标系
