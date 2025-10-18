"""
初始化数据命令
"""
from django.core.management.base import BaseCommand
from django.db import transaction
from apps.common.models import Category, JobTag, City


class Command(BaseCommand):
    help = '初始化基础数据'

    def handle(self, *args, **options):
        self.stdout.write('开始初始化基础数据...')
        
        with transaction.atomic():
            # 初始化分类数据
            self.init_categories()
            
            # 初始化工种标签数据
            self.init_job_tags()
            
            # 初始化城市数据
            self.init_cities()
        
        self.stdout.write(
            self.style.SUCCESS('基础数据初始化完成！')
        )

    def init_categories(self):
        """初始化分类数据"""
        categories_data = [
            {'code': 'decoration', 'name': '装修类用工', 'sort_order': 1},
            {'code': 'advertising', 'name': '广告类用工', 'sort_order': 2},
            {'code': 'household', 'name': '家居类用工', 'sort_order': 3},
            {'code': 'other', 'name': '其他类用工', 'sort_order': 4},
        ]
        
        for data in categories_data:
            category, created = Category.objects.get_or_create(
                code=data['code'],
                defaults={
                    'name': data['name'],
                    'sort_order': data['sort_order'],
                    'creator': 'system'
                }
            )
            if created:
                self.stdout.write(f'创建分类: {category.name}')
            else:
                self.stdout.write(f'分类已存在: {category.name}')

    def init_job_tags(self):
        """初始化工种标签数据"""
        job_tags_data = [
            # 装修类用工
            {'category_code': 'decoration', 'code': 'painting', 'name': '油漆工', 'sort_order': 1},
            {'category_code': 'decoration', 'code': 'tiling', 'name': '瓦工', 'sort_order': 2},
            {'category_code': 'decoration', 'code': 'carpentry', 'name': '木工', 'sort_order': 3},
            {'category_code': 'decoration', 'code': 'plumbing', 'name': '水电工', 'sort_order': 4},
            {'category_code': 'decoration', 'code': 'flooring', 'name': '地板工', 'sort_order': 5},
            {'category_code': 'decoration', 'code': 'ceiling', 'name': '吊顶工', 'sort_order': 6},
            
            # 广告类用工
            {'category_code': 'advertising', 'code': 'lightsign', 'name': '发光字安装', 'sort_order': 1},
            {'category_code': 'advertising', 'code': 'lightbox', 'name': '灯箱安装', 'sort_order': 2},
            {'category_code': 'advertising', 'code': 'banner', 'name': '横幅安装', 'sort_order': 3},
            {'category_code': 'advertising', 'code': 'poster', 'name': '海报张贴', 'sort_order': 4},
            {'category_code': 'advertising', 'code': 'signboard', 'name': '招牌制作', 'sort_order': 5},
            {'category_code': 'advertising', 'code': 'neon', 'name': '霓虹灯安装', 'sort_order': 6},
            
            # 家居类用工
            {'category_code': 'household', 'code': 'cleaning', 'name': '保洁', 'sort_order': 1},
            {'category_code': 'household', 'code': 'moving', 'name': '搬家', 'sort_order': 2},
            {'category_code': 'household', 'code': 'repair', 'name': '维修', 'sort_order': 3},
            {'category_code': 'household', 'code': 'assembly', 'name': '组装', 'sort_order': 4},
            {'category_code': 'household', 'code': 'delivery', 'name': '配送', 'sort_order': 5},
            {'category_code': 'household', 'code': 'gardening', 'name': '园艺', 'sort_order': 6},
            
            # 其他类用工
            {'category_code': 'other', 'code': 'security', 'name': '安保', 'sort_order': 1},
            {'category_code': 'other', 'code': 'catering', 'name': '餐饮', 'sort_order': 2},
            {'category_code': 'other', 'code': 'logistics', 'name': '物流', 'sort_order': 3},
            {'category_code': 'other', 'code': 'sales', 'name': '销售', 'sort_order': 4},
            {'category_code': 'other', 'code': 'service', 'name': '服务', 'sort_order': 5},
            {'category_code': 'other', 'code': 'temporary', 'name': '临时工', 'sort_order': 6},
        ]
        
        for data in job_tags_data:
            job_tag, created = JobTag.objects.get_or_create(
                code=data['code'],
                defaults={
                    'category_code': data['category_code'],
                    'name': data['name'],
                    'sort_order': data['sort_order'],
                    'creator': 'system'
                }
            )
            if created:
                self.stdout.write(f'创建工种标签: {job_tag.name}')
            else:
                self.stdout.write(f'工种标签已存在: {job_tag.name}')

    def init_cities(self):
        """初始化城市数据"""
        cities_data = [
            # 直辖市
            {'code': '110100', 'name': '北京市', 'province': '北京市', 'is_hot': True, 'sort_order': 1},
            {'code': '120100', 'name': '天津市', 'province': '天津市', 'is_hot': True, 'sort_order': 2},
            {'code': '310100', 'name': '上海市', 'province': '上海市', 'is_hot': True, 'sort_order': 3},
            {'code': '500100', 'name': '重庆市', 'province': '重庆市', 'is_hot': True, 'sort_order': 4},
            
            # 省会城市
            {'code': '440100', 'name': '广州市', 'province': '广东省', 'is_hot': True, 'sort_order': 5},
            {'code': '440300', 'name': '深圳市', 'province': '广东省', 'is_hot': True, 'sort_order': 6},
            {'code': '320100', 'name': '南京市', 'province': '江苏省', 'is_hot': True, 'sort_order': 7},
            {'code': '320200', 'name': '无锡市', 'province': '江苏省', 'is_hot': False, 'sort_order': 8},
            {'code': '320300', 'name': '徐州市', 'province': '江苏省', 'is_hot': False, 'sort_order': 9},
            {'code': '320400', 'name': '常州市', 'province': '江苏省', 'is_hot': False, 'sort_order': 10},
            {'code': '320500', 'name': '苏州市', 'province': '江苏省', 'is_hot': True, 'sort_order': 11},
            {'code': '330100', 'name': '杭州市', 'province': '浙江省', 'is_hot': True, 'sort_order': 12},
            {'code': '330200', 'name': '宁波市', 'province': '浙江省', 'is_hot': False, 'sort_order': 13},
            {'code': '330300', 'name': '温州市', 'province': '浙江省', 'is_hot': False, 'sort_order': 14},
            {'code': '370100', 'name': '济南市', 'province': '山东省', 'is_hot': False, 'sort_order': 15},
            {'code': '370200', 'name': '青岛市', 'province': '山东省', 'is_hot': True, 'sort_order': 16},
            {'code': '410100', 'name': '郑州市', 'province': '河南省', 'is_hot': False, 'sort_order': 17},
            {'code': '420100', 'name': '武汉市', 'province': '湖北省', 'is_hot': True, 'sort_order': 18},
            {'code': '430100', 'name': '长沙市', 'province': '湖南省', 'is_hot': False, 'sort_order': 19},
            {'code': '440400', 'name': '珠海市', 'province': '广东省', 'is_hot': False, 'sort_order': 20},
            {'code': '440500', 'name': '汕头市', 'province': '广东省', 'is_hot': False, 'sort_order': 21},
            {'code': '440600', 'name': '佛山市', 'province': '广东省', 'is_hot': False, 'sort_order': 22},
            {'code': '440700', 'name': '江门市', 'province': '广东省', 'is_hot': False, 'sort_order': 23},
            {'code': '440800', 'name': '湛江市', 'province': '广东省', 'is_hot': False, 'sort_order': 24},
            {'code': '440900', 'name': '茂名市', 'province': '广东省', 'is_hot': False, 'sort_order': 25},
            {'code': '441200', 'name': '肇庆市', 'province': '广东省', 'is_hot': False, 'sort_order': 26},
            {'code': '441300', 'name': '惠州市', 'province': '广东省', 'is_hot': False, 'sort_order': 27},
            {'code': '441400', 'name': '梅州市', 'province': '广东省', 'is_hot': False, 'sort_order': 28},
            {'code': '441500', 'name': '汕尾市', 'province': '广东省', 'is_hot': False, 'sort_order': 29},
            {'code': '441600', 'name': '河源市', 'province': '广东省', 'is_hot': False, 'sort_order': 30},
            {'code': '441700', 'name': '阳江市', 'province': '广东省', 'is_hot': False, 'sort_order': 31},
            {'code': '441800', 'name': '清远市', 'province': '广东省', 'is_hot': False, 'sort_order': 32},
            {'code': '441900', 'name': '东莞市', 'province': '广东省', 'is_hot': True, 'sort_order': 33},
            {'code': '442000', 'name': '中山市', 'province': '广东省', 'is_hot': False, 'sort_order': 34},
            {'code': '445100', 'name': '潮州市', 'province': '广东省', 'is_hot': False, 'sort_order': 35},
            {'code': '445200', 'name': '揭阳市', 'province': '广东省', 'is_hot': False, 'sort_order': 36},
            {'code': '445300', 'name': '云浮市', 'province': '广东省', 'is_hot': False, 'sort_order': 37},
            
            # 江西省
            {'code': '360100', 'name': '南昌市', 'province': '江西省', 'is_hot': True, 'sort_order': 38},
            {'code': '360200', 'name': '景德镇市', 'province': '江西省', 'is_hot': False, 'sort_order': 39},
            {'code': '360300', 'name': '萍乡市', 'province': '江西省', 'is_hot': False, 'sort_order': 40},
            {'code': '360400', 'name': '九江市', 'province': '江西省', 'is_hot': False, 'sort_order': 41},
            {'code': '360500', 'name': '新余市', 'province': '江西省', 'is_hot': False, 'sort_order': 42},
            {'code': '360600', 'name': '鹰潭市', 'province': '江西省', 'is_hot': False, 'sort_order': 43},
            {'code': '360700', 'name': '赣州市', 'province': '江西省', 'is_hot': False, 'sort_order': 44},
            {'code': '360800', 'name': '吉安市', 'province': '江西省', 'is_hot': False, 'sort_order': 45},
            {'code': '360900', 'name': '宜春市', 'province': '江西省', 'is_hot': False, 'sort_order': 46},
            {'code': '361000', 'name': '抚州市', 'province': '江西省', 'is_hot': False, 'sort_order': 47},
            {'code': '361100', 'name': '上饶市', 'province': '江西省', 'is_hot': False, 'sort_order': 48},
        ]
        
        for data in cities_data:
            city, created = City.objects.get_or_create(
                code=data['code'],
                defaults={
                    'name': data['name'],
                    'province': data['province'],
                    'is_hot': data['is_hot'],
                    'sort_order': data['sort_order'],
                    'creator': 'system'
                }
            )
            if created:
                self.stdout.write(f'创建城市: {city.name}')
            else:
                self.stdout.write(f'城市已存在: {city.name}')
