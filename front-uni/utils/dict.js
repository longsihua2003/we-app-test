/**
 * 数据字典管理工具
 */
import { getDictData } from '@/api/common'
import { STORAGE_KEYS } from '@/utils/constants'

const CACHE_DURATION = 24 * 60 * 60 * 1000 // 24小时

/**
 * 获取缓存的字典数据
 */
export function getCachedDictData() {
  try {
    const cachedData = uni.getStorageSync(STORAGE_KEYS.DICT_DATA)
    const lastUpdateTime = uni.getStorageSync(STORAGE_KEYS.LAST_UPDATE_TIME)
    
    if (cachedData && lastUpdateTime) {
      const now = Date.now()
      if (now - lastUpdateTime < CACHE_DURATION) {
        return cachedData
      }
    }
  } catch (error) {
    // 获取缓存字典数据失败
  }
  return null
}

/**
 * 缓存字典数据
 */
export function cacheDictData(data) {
  try {
    uni.setStorageSync(STORAGE_KEYS.DICT_DATA, data)
    uni.setStorageSync(STORAGE_KEYS.LAST_UPDATE_TIME, Date.now())
  } catch (error) {
    // 缓存字典数据失败
  }
}

/**
 * 获取字典数据（优先从缓存获取）
 */
export async function getDictDataWithCache() {
  // 先尝试从缓存获取
  let data = getCachedDictData()
  
  if (!data) {
    try {
      // 从服务器获取
      const res = await getDictData()
      if (res.success && res.data) {
        data = res.data
        // 缓存数据
        cacheDictData(data)
      }
    } catch (error) {
      // 获取字典数据失败
      // 如果服务器获取失败，尝试使用本地常量
      data = getLocalDictData()
    }
  }
  
  return data
}

/**
 * 获取本地字典数据（作为备用）
 */
export function getLocalDictData() {
  return {
    categories: [
      {
        code: 'decoration',
        name: '装修类用工',
        sort_order: 1,
        tags: [
          { code: 'painting', name: '油漆工', sort_order: 1 },
          { code: 'tiling', name: '瓦工', sort_order: 2 },
          { code: 'carpentry', name: '木工', sort_order: 3 },
          { code: 'plumbing', name: '水电工', sort_order: 4 },
          { code: 'flooring', name: '地板工', sort_order: 5 },
          { code: 'ceiling', name: '吊顶工', sort_order: 6 }
        ]
      },
      {
        code: 'advertising',
        name: '广告类用工',
        sort_order: 2,
        tags: [
          { code: 'lightsign', name: '发光字安装', sort_order: 1 },
          { code: 'lightbox', name: '灯箱安装', sort_order: 2 },
          { code: 'banner', name: '横幅安装', sort_order: 3 },
          { code: 'poster', name: '海报张贴', sort_order: 4 },
          { code: 'signboard', name: '招牌制作', sort_order: 5 },
          { code: 'neon', name: '霓虹灯安装', sort_order: 6 }
        ]
      },
      {
        code: 'household',
        name: '家居类用工',
        sort_order: 3,
        tags: [
          { code: 'cleaning', name: '保洁', sort_order: 1 },
          { code: 'moving', name: '搬家', sort_order: 2 },
          { code: 'repair', name: '维修', sort_order: 3 },
          { code: 'assembly', name: '组装', sort_order: 4 },
          { code: 'delivery', name: '配送', sort_order: 5 },
          { code: 'gardening', name: '园艺', sort_order: 6 }
        ]
      },
      {
        code: 'other',
        name: '其他类用工',
        sort_order: 4,
        tags: [
          { code: 'security', name: '安保', sort_order: 1 },
          { code: 'catering', name: '餐饮', sort_order: 2 },
          { code: 'logistics', name: '物流', sort_order: 3 },
          { code: 'sales', name: '销售', sort_order: 4 },
          { code: 'service', name: '服务', sort_order: 5 },
          { code: 'temporary', name: '临时工', sort_order: 6 }
        ]
      }
    ],
    cities: [
      // 直辖市
      { code: '110100', name: '北京市', province: '北京市', is_hot: true, sort_order: 1 },
      { code: '120100', name: '天津市', province: '天津市', is_hot: true, sort_order: 2 },
      { code: '310100', name: '上海市', province: '上海市', is_hot: true, sort_order: 3 },
      { code: '500100', name: '重庆市', province: '重庆市', is_hot: true, sort_order: 4 },
      
      // 广东省
      { code: '440100', name: '广州市', province: '广东省', is_hot: true, sort_order: 5 },
      { code: '440300', name: '深圳市', province: '广东省', is_hot: true, sort_order: 6 },
      { code: '441900', name: '东莞市', province: '广东省', is_hot: true, sort_order: 7 },
      { code: '440600', name: '佛山市', province: '广东省', is_hot: false, sort_order: 8 },
      { code: '440400', name: '珠海市', province: '广东省', is_hot: false, sort_order: 9 },
      { code: '440700', name: '江门市', province: '广东省', is_hot: false, sort_order: 10 },
      
      // 江苏省
      { code: '320100', name: '南京市', province: '江苏省', is_hot: true, sort_order: 11 },
      { code: '320500', name: '苏州市', province: '江苏省', is_hot: true, sort_order: 12 },
      { code: '320200', name: '无锡市', province: '江苏省', is_hot: false, sort_order: 13 },
      { code: '320400', name: '常州市', province: '江苏省', is_hot: false, sort_order: 14 },
      { code: '320600', name: '南通市', province: '江苏省', is_hot: false, sort_order: 15 },
      
      // 浙江省
      { code: '330100', name: '杭州市', province: '浙江省', is_hot: true, sort_order: 16 },
      { code: '330200', name: '宁波市', province: '浙江省', is_hot: false, sort_order: 17 },
      { code: '330300', name: '温州市', province: '浙江省', is_hot: false, sort_order: 18 },
      { code: '330400', name: '嘉兴市', province: '浙江省', is_hot: false, sort_order: 19 },
      { code: '330500', name: '湖州市', province: '浙江省', is_hot: false, sort_order: 20 },
      
      // 山东省
      { code: '370200', name: '青岛市', province: '山东省', is_hot: true, sort_order: 21 },
      { code: '370100', name: '济南市', province: '山东省', is_hot: false, sort_order: 22 },
      { code: '370300', name: '淄博市', province: '山东省', is_hot: false, sort_order: 23 },
      { code: '370400', name: '枣庄市', province: '山东省', is_hot: false, sort_order: 24 },
      { code: '370500', name: '东营市', province: '山东省', is_hot: false, sort_order: 25 },
      
      // 湖北省
      { code: '420100', name: '武汉市', province: '湖北省', is_hot: true, sort_order: 26 },
      { code: '420200', name: '黄石市', province: '湖北省', is_hot: false, sort_order: 27 },
      { code: '420300', name: '十堰市', province: '湖北省', is_hot: false, sort_order: 28 },
      { code: '420500', name: '宜昌市', province: '湖北省', is_hot: false, sort_order: 29 },
      { code: '420600', name: '襄阳市', province: '湖北省', is_hot: false, sort_order: 30 },
      
      // 江西省
      { code: '360100', name: '南昌市', province: '江西省', is_hot: true, sort_order: 31 },
      { code: '360200', name: '景德镇市', province: '江西省', is_hot: false, sort_order: 32 },
      { code: '360300', name: '萍乡市', province: '江西省', is_hot: false, sort_order: 33 },
      { code: '360400', name: '九江市', province: '江西省', is_hot: false, sort_order: 34 },
      { code: '360500', name: '新余市', province: '江西省', is_hot: false, sort_order: 35 },
      
      // 河南省
      { code: '410100', name: '郑州市', province: '河南省', is_hot: false, sort_order: 36 },
      { code: '410200', name: '开封市', province: '河南省', is_hot: false, sort_order: 37 },
      { code: '410300', name: '洛阳市', province: '河南省', is_hot: false, sort_order: 38 },
      { code: '410400', name: '平顶山市', province: '河南省', is_hot: false, sort_order: 39 },
      { code: '410500', name: '安阳市', province: '河南省', is_hot: false, sort_order: 40 },
      
      // 湖南省
      { code: '430100', name: '长沙市', province: '湖南省', is_hot: false, sort_order: 41 },
      { code: '430200', name: '株洲市', province: '湖南省', is_hot: false, sort_order: 42 },
      { code: '430300', name: '湘潭市', province: '湖南省', is_hot: false, sort_order: 43 },
      { code: '430400', name: '衡阳市', province: '湖南省', is_hot: false, sort_order: 44 },
      { code: '430500', name: '邵阳市', province: '湖南省', is_hot: false, sort_order: 45 },
      
      // 安徽省
      { code: '340100', name: '合肥市', province: '安徽省', is_hot: false, sort_order: 46 },
      { code: '340200', name: '芜湖市', province: '安徽省', is_hot: false, sort_order: 47 },
      { code: '340300', name: '蚌埠市', province: '安徽省', is_hot: false, sort_order: 48 },
      { code: '340400', name: '淮南市', province: '安徽省', is_hot: false, sort_order: 49 },
      { code: '340500', name: '马鞍山市', province: '安徽省', is_hot: false, sort_order: 50 },
      
      // 福建省
      { code: '350100', name: '福州市', province: '福建省', is_hot: false, sort_order: 51 },
      { code: '350200', name: '厦门市', province: '福建省', is_hot: false, sort_order: 52 },
      { code: '350300', name: '莆田市', province: '福建省', is_hot: false, sort_order: 53 },
      { code: '350400', name: '三明市', province: '福建省', is_hot: false, sort_order: 54 },
      { code: '350500', name: '泉州市', province: '福建省', is_hot: false, sort_order: 55 },
      
      // 四川省
      { code: '510100', name: '成都市', province: '四川省', is_hot: false, sort_order: 56 },
      { code: '510200', name: '自贡市', province: '四川省', is_hot: false, sort_order: 57 },
      { code: '510300', name: '攀枝花市', province: '四川省', is_hot: false, sort_order: 58 },
      { code: '510400', name: '泸州市', province: '四川省', is_hot: false, sort_order: 59 },
      { code: '510500', name: '德阳市', province: '四川省', is_hot: false, sort_order: 60 },
      
      // 河北省
      { code: '130100', name: '石家庄市', province: '河北省', is_hot: false, sort_order: 61 },
      { code: '130200', name: '唐山市', province: '河北省', is_hot: false, sort_order: 62 },
      { code: '130300', name: '秦皇岛市', province: '河北省', is_hot: false, sort_order: 63 },
      { code: '130400', name: '邯郸市', province: '河北省', is_hot: false, sort_order: 64 },
      { code: '130500', name: '邢台市', province: '河北省', is_hot: false, sort_order: 65 },
      
      // 山西省
      { code: '140100', name: '太原市', province: '山西省', is_hot: false, sort_order: 66 },
      { code: '140200', name: '大同市', province: '山西省', is_hot: false, sort_order: 67 },
      { code: '140300', name: '阳泉市', province: '山西省', is_hot: false, sort_order: 68 },
      { code: '140400', name: '长治市', province: '山西省', is_hot: false, sort_order: 69 },
      { code: '140500', name: '晋城市', province: '山西省', is_hot: false, sort_order: 70 },
      
      // 辽宁省
      { code: '210100', name: '沈阳市', province: '辽宁省', is_hot: false, sort_order: 71 },
      { code: '210200', name: '大连市', province: '辽宁省', is_hot: false, sort_order: 72 },
      { code: '210300', name: '鞍山市', province: '辽宁省', is_hot: false, sort_order: 73 },
      { code: '210400', name: '抚顺市', province: '辽宁省', is_hot: false, sort_order: 74 },
      { code: '210500', name: '本溪市', province: '辽宁省', is_hot: false, sort_order: 75 },
      
      // 吉林省
      { code: '220100', name: '长春市', province: '吉林省', is_hot: false, sort_order: 76 },
      { code: '220200', name: '吉林市', province: '吉林省', is_hot: false, sort_order: 77 },
      { code: '220300', name: '四平市', province: '吉林省', is_hot: false, sort_order: 78 },
      { code: '220400', name: '辽源市', province: '吉林省', is_hot: false, sort_order: 79 },
      { code: '220500', name: '通化市', province: '吉林省', is_hot: false, sort_order: 80 },
      
      // 黑龙江省
      { code: '230100', name: '哈尔滨市', province: '黑龙江省', is_hot: false, sort_order: 81 },
      { code: '230200', name: '齐齐哈尔市', province: '黑龙江省', is_hot: false, sort_order: 82 },
      { code: '230300', name: '鸡西市', province: '黑龙江省', is_hot: false, sort_order: 83 },
      { code: '230400', name: '鹤岗市', province: '黑龙江省', is_hot: false, sort_order: 84 },
      { code: '230500', name: '双鸭山市', province: '黑龙江省', is_hot: false, sort_order: 85 },
      
      // 海南省
      { code: '460100', name: '海口市', province: '海南省', is_hot: false, sort_order: 86 },
      { code: '460200', name: '三亚市', province: '海南省', is_hot: false, sort_order: 87 },
      { code: '460300', name: '三沙市', province: '海南省', is_hot: false, sort_order: 88 },
      { code: '460400', name: '儋州市', province: '海南省', is_hot: false, sort_order: 89 },
      
      // 广西壮族自治区
      { code: '450100', name: '南宁市', province: '广西壮族自治区', is_hot: false, sort_order: 90 },
      { code: '450200', name: '柳州市', province: '广西壮族自治区', is_hot: false, sort_order: 91 },
      { code: '450300', name: '桂林市', province: '广西壮族自治区', is_hot: false, sort_order: 92 },
      { code: '450400', name: '梧州市', province: '广西壮族自治区', is_hot: false, sort_order: 93 },
      { code: '450500', name: '北海市', province: '广西壮族自治区', is_hot: false, sort_order: 94 },
      
      // 内蒙古自治区
      { code: '150100', name: '呼和浩特市', province: '内蒙古自治区', is_hot: false, sort_order: 95 },
      { code: '150200', name: '包头市', province: '内蒙古自治区', is_hot: false, sort_order: 96 },
      { code: '150300', name: '乌海市', province: '内蒙古自治区', is_hot: false, sort_order: 97 },
      { code: '150400', name: '赤峰市', province: '内蒙古自治区', is_hot: false, sort_order: 98 },
      { code: '150500', name: '通辽市', province: '内蒙古自治区', is_hot: false, sort_order: 99 },
      
      // 宁夏回族自治区
      { code: '640100', name: '银川市', province: '宁夏回族自治区', is_hot: false, sort_order: 100 },
      { code: '640200', name: '石嘴山市', province: '宁夏回族自治区', is_hot: false, sort_order: 101 },
      { code: '640300', name: '吴忠市', province: '宁夏回族自治区', is_hot: false, sort_order: 102 },
      { code: '640400', name: '固原市', province: '宁夏回族自治区', is_hot: false, sort_order: 103 },
      { code: '640500', name: '中卫市', province: '宁夏回族自治区', is_hot: false, sort_order: 104 },
      
      // 新疆维吾尔自治区
      { code: '650100', name: '乌鲁木齐市', province: '新疆维吾尔自治区', is_hot: false, sort_order: 105 },
      { code: '650200', name: '克拉玛依市', province: '新疆维吾尔自治区', is_hot: false, sort_order: 106 },
      { code: '650300', name: '吐鲁番市', province: '新疆维吾尔自治区', is_hot: false, sort_order: 107 },
      { code: '650400', name: '哈密市', province: '新疆维吾尔自治区', is_hot: false, sort_order: 108 },
      
      // 西藏自治区
      { code: '540100', name: '拉萨市', province: '西藏自治区', is_hot: false, sort_order: 109 },
      { code: '540200', name: '日喀则市', province: '西藏自治区', is_hot: false, sort_order: 110 },
      { code: '540300', name: '昌都市', province: '西藏自治区', is_hot: false, sort_order: 111 },
      { code: '540400', name: '林芝市', province: '西藏自治区', is_hot: false, sort_order: 112 },
      
      // 贵州省
      { code: '520100', name: '贵阳市', province: '贵州省', is_hot: false, sort_order: 113 },
      { code: '520200', name: '六盘水市', province: '贵州省', is_hot: false, sort_order: 114 },
      { code: '520300', name: '遵义市', province: '贵州省', is_hot: false, sort_order: 115 },
      { code: '520400', name: '安顺市', province: '贵州省', is_hot: false, sort_order: 116 },
      { code: '520500', name: '毕节市', province: '贵州省', is_hot: false, sort_order: 117 },
      
      // 云南省
      { code: '530100', name: '昆明市', province: '云南省', is_hot: false, sort_order: 118 },
      { code: '530200', name: '曲靖市', province: '云南省', is_hot: false, sort_order: 119 },
      { code: '530300', name: '玉溪市', province: '云南省', is_hot: false, sort_order: 120 },
      { code: '530400', name: '保山市', province: '云南省', is_hot: false, sort_order: 121 },
      { code: '530500', name: '昭通市', province: '云南省', is_hot: false, sort_order: 122 },
      
      // 陕西省
      { code: '610100', name: '西安市', province: '陕西省', is_hot: false, sort_order: 123 },
      { code: '610200', name: '铜川市', province: '陕西省', is_hot: false, sort_order: 124 },
      { code: '610300', name: '宝鸡市', province: '陕西省', is_hot: false, sort_order: 125 },
      { code: '610400', name: '咸阳市', province: '陕西省', is_hot: false, sort_order: 126 },
      { code: '610500', name: '渭南市', province: '陕西省', is_hot: false, sort_order: 127 },
      
      // 甘肃省
      { code: '620100', name: '兰州市', province: '甘肃省', is_hot: false, sort_order: 128 },
      { code: '620200', name: '嘉峪关市', province: '甘肃省', is_hot: false, sort_order: 129 },
      { code: '620300', name: '金昌市', province: '甘肃省', is_hot: false, sort_order: 130 },
      { code: '620400', name: '白银市', province: '甘肃省', is_hot: false, sort_order: 131 },
      { code: '620500', name: '天水市', province: '甘肃省', is_hot: false, sort_order: 132 },
      
      // 青海省
      { code: '630100', name: '西宁市', province: '青海省', is_hot: false, sort_order: 133 },
      { code: '630200', name: '海东市', province: '青海省', is_hot: false, sort_order: 134 }
    ]
  }
}

/**
 * 根据分类代码获取工种标签
 */
export function getJobTagsByCategory(categoryCode, dictData = null) {
  if (!dictData) {
    dictData = getCachedDictData() || getLocalDictData()
  }
  
  const category = dictData.categories.find(cat => cat.code === categoryCode)
  return category ? category.tags : []
}

/**
 * 根据城市代码获取城市信息
 */
export function getCityByCode(cityCode, dictData = null) {
  if (!dictData) {
    dictData = getCachedDictData() || getLocalDictData()
  }
  
  return dictData.cities.find(city => city.code === cityCode)
}

/**
 * 获取热门城市
 */
export function getHotCities(dictData = null) {
  if (!dictData) {
    dictData = getCachedDictData() || getLocalDictData()
  }
  
  return dictData.cities.filter(city => city.is_hot)
}

/**
 * 根据省份获取城市列表
 */
export function getCitiesByProvince(province, dictData = null) {
  if (!dictData) {
    dictData = getCachedDictData() || getLocalDictData()
  }
  
  return dictData.cities.filter(city => city.province === province)
}

/**
 * 清除字典数据缓存
 */
export function clearDictCache() {
  try {
    uni.removeStorageSync(STORAGE_KEYS.DICT_DATA)
    uni.removeStorageSync(STORAGE_KEYS.LAST_UPDATE_TIME)
  } catch (error) {
    // 清除字典缓存失败
  }
}
