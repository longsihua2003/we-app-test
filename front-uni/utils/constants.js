/**
 * 常量定义
 */

// 任务状态
export const TASK_STATUS = {
  OPEN: 'open',
  TAKEN: 'taken',
  DONE: 'done',
  CANCELLED: 'cancelled'
}

export const TASK_STATUS_TEXT = {
  [TASK_STATUS.OPEN]: '待接单',
  [TASK_STATUS.TAKEN]: '已接单',
  [TASK_STATUS.DONE]: '已完成',
  [TASK_STATUS.CANCELLED]: '已取消'
}

// 门店认证状态
export const CERT_STATUS = {
  PENDING: 'pending',
  APPROVED: 'approved',
  REJECTED: 'rejected'
}

export const CERT_STATUS_TEXT = {
  [CERT_STATUS.PENDING]: '待审核',
  [CERT_STATUS.APPROVED]: '已通过',
  [CERT_STATUS.REJECTED]: '已拒绝'
}

// 投诉状态
export const COMPLAINT_STATUS = {
  PENDING: 'pending',
  PROCESSING: 'processing',
  RESOLVED: 'resolved',
  REJECTED: 'rejected'
}

export const COMPLAINT_STATUS_TEXT = {
  [COMPLAINT_STATUS.PENDING]: '待处理',
  [COMPLAINT_STATUS.PROCESSING]: '处理中',
  [COMPLAINT_STATUS.RESOLVED]: '已解决',
  [COMPLAINT_STATUS.REJECTED]: '已拒绝'
}

// 用户角色
export const USER_ROLE = {
  EMPLOYER: 'employer',
  WORKER: 'worker',
  BOTH: 'both'
}

export const USER_ROLE_TEXT = {
  [USER_ROLE.EMPLOYER]: '雇主',
  [USER_ROLE.WORKER]: '工人',
  [USER_ROLE.BOTH]: '双重角色'
}

// 分类
export const CATEGORIES = [
  { code: 'decoration', name: '装修类用工' },
  { code: 'advertising', name: '广告类用工' },
  { code: 'household', name: '家居类用工' },
  { code: 'other', name: '其他类用工' }
]

// 工种标签（按分类）
export const JOB_TAGS = {
  decoration: [
    { code: 'painting', name: '油漆工' },
    { code: 'tiling', name: '瓦工' },
    { code: 'carpentry', name: '木工' },
    { code: 'plumbing', name: '水电工' },
    { code: 'flooring', name: '地板工' },
    { code: 'ceiling', name: '吊顶工' }
  ],
  advertising: [
    { code: 'lightsign', name: '发光字安装' },
    { code: 'lightbox', name: '灯箱安装' },
    { code: 'banner', name: '横幅安装' },
    { code: 'poster', name: '海报张贴' },
    { code: 'signboard', name: '招牌制作' },
    { code: 'neon', name: '霓虹灯安装' }
  ],
  household: [
    { code: 'cleaning', name: '保洁' },
    { code: 'moving', name: '搬家' },
    { code: 'repair', name: '维修' },
    { code: 'assembly', name: '组装' },
    { code: 'delivery', name: '配送' },
    { code: 'gardening', name: '园艺' }
  ],
  other: [
    { code: 'security', name: '安保' },
    { code: 'catering', name: '餐饮' },
    { code: 'logistics', name: '物流' },
    { code: 'sales', name: '销售' },
    { code: 'service', name: '服务' },
    { code: 'temporary', name: '临时工' }
  ]
}

// 热门城市
export const HOT_CITIES = [
  { code: '110100', name: '北京市', province: '北京市' },
  { code: '120100', name: '天津市', province: '天津市' },
  { code: '310100', name: '上海市', province: '上海市' },
  { code: '500100', name: '重庆市', province: '重庆市' },
  { code: '440100', name: '广州市', province: '广东省' },
  { code: '440300', name: '深圳市', province: '广东省' },
  { code: '320100', name: '南京市', province: '江苏省' },
  { code: '320500', name: '苏州市', province: '江苏省' },
  { code: '330100', name: '杭州市', province: '浙江省' },
  { code: '370200', name: '青岛市', province: '山东省' },
  { code: '420100', name: '武汉市', province: '湖北省' },
  { code: '441900', name: '东莞市', province: '广东省' },
  { code: '360100', name: '南昌市', province: '江西省' }
]

// 省份列表
export const PROVINCES = [
  '北京市', '天津市', '上海市', '重庆市',
  '广东省', '江苏省', '浙江省', '山东省', '河南省', '湖北省', '湖南省',
  '江西省', '安徽省', '福建省', '四川省', '贵州省', '云南省', '陕西省',
  '甘肃省', '青海省', '河北省', '山西省', '辽宁省', '吉林省', '黑龙江省',
  '海南省', '广西壮族自治区', '内蒙古自治区', '宁夏回族自治区', '新疆维吾尔自治区', '西藏自治区'
]

// 页面配置
export const PAGE_CONFIG = {
  PAGE_SIZE: 20,
  MAX_UPLOAD_SIZE: 5 * 1024 * 1024, // 5MB
  SUPPORTED_IMAGE_TYPES: ['jpg', 'jpeg', 'png', 'gif'],
  MAX_IMAGE_COUNT: 9
}

// API 状态码
export const API_STATUS = {
  SUCCESS: 200,
  UNAUTHORIZED: 401,
  FORBIDDEN: 403,
  NOT_FOUND: 404,
  SERVER_ERROR: 500
}

// 存储键名
export const STORAGE_KEYS = {
  TOKEN: 'token',
  USER_INFO: 'userInfo',
  CITY_CODE: 'cityCode',
  DICT_DATA: 'dictData',
  LAST_UPDATE_TIME: 'lastUpdateTime'
}

