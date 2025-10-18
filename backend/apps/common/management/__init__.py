# 数据库初始化脚本
# 用于创建初始数据

from django.core.management.base import BaseCommand
from apps.common.models import Category, JobTag, City


class Command(BaseCommand):
    help = '初始化基础数据'

    def handle(self, *args, **options):
        self.stdout.write('开始初始化基础数据...')
        
        # 创建分类
        categories_data = [
            {'code': 'decoration', 'name': '装修类用工', 'sort_order': 1},
            {'code': 'advertising', 'name': '广告类用工', 'sort_order': 2},
            {'code': 'household', 'name': '家居类用工', 'sort_order': 3},
            {'code': 'other', 'name': '其他类用工', 'sort_order': 4},
        ]
        
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                code=cat_data['code'],
                defaults=cat_data
            )
            if created:
                self.stdout.write(f'创建分类: {category.name}')
        
        # 创建工种标签
        job_tags_data = [
            # 装修类
            {'category_code': 'decoration', 'code': 'painting', 'name': '油漆工', 'sort_order': 1},
            {'category_code': 'decoration', 'code': 'tiling', 'name': '瓦工', 'sort_order': 2},
            {'category_code': 'decoration', 'code': 'carpentry', 'name': '木工', 'sort_order': 3},
            {'category_code': 'decoration', 'code': 'plumbing', 'name': '水电工', 'sort_order': 4},
            {'category_code': 'decoration', 'code': 'ceiling', 'name': '吊顶工', 'sort_order': 5},
            
            # 广告类
            {'category_code': 'advertising', 'code': 'signage', 'name': '招牌安装', 'sort_order': 1},
            {'category_code': 'advertising', 'code': 'banner', 'name': '横幅悬挂', 'sort_order': 2},
            {'category_code': 'advertising', 'code': 'poster', 'name': '海报张贴', 'sort_order': 3},
            {'category_code': 'advertising', 'code': 'led', 'name': 'LED安装', 'sort_order': 4},
            
            # 家居类
            {'category_code': 'household', 'code': 'cleaning', 'name': '保洁', 'sort_order': 1},
            {'category_code': 'household', 'code': 'moving', 'name': '搬家', 'sort_order': 2},
            {'category_code': 'household', 'code': 'repair', 'name': '维修', 'sort_order': 3},
            {'category_code': 'household', 'code': 'assembly', 'name': '组装', 'sort_order': 4},
            
            # 其他类
            {'category_code': 'other', 'code': 'delivery', 'name': '配送', 'sort_order': 1},
            {'category_code': 'other', 'code': 'helper', 'name': '帮工', 'sort_order': 2},
            {'category_code': 'other', 'code': 'temp', 'name': '临时工', 'sort_order': 3},
        ]
        
        for tag_data in job_tags_data:
            tag, created = JobTag.objects.get_or_create(
                code=tag_data['code'],
                defaults=tag_data
            )
            if created:
                self.stdout.write(f'创建工种标签: {tag.name}')
        
        # 创建城市
        cities_data = [
            {'code': '110100', 'name': '北京市', 'province': '北京', 'is_hot': True, 'sort_order': 1},
            {'code': '310100', 'name': '上海市', 'province': '上海', 'is_hot': True, 'sort_order': 2},
            {'code': '440100', 'name': '广州市', 'province': '广东', 'is_hot': True, 'sort_order': 3},
            {'code': '440300', 'name': '深圳市', 'province': '广东', 'is_hot': True, 'sort_order': 4},
            {'code': '320100', 'name': '南京市', 'province': '江苏', 'is_hot': False, 'sort_order': 5},
            {'code': '330100', 'name': '杭州市', 'province': '浙江', 'is_hot': False, 'sort_order': 6},
            {'code': '370100', 'name': '济南市', 'province': '山东', 'is_hot': False, 'sort_order': 7},
            {'code': '500100', 'name': '重庆市', 'province': '重庆', 'is_hot': False, 'sort_order': 8},
            {'code': '510100', 'name': '成都市', 'province': '四川', 'is_hot': False, 'sort_order': 9},
            {'code': '610100', 'name': '西安市', 'province': '陕西', 'is_hot': False, 'sort_order': 10},
        ]
        
        for city_data in cities_data:
            city, created = City.objects.get_or_create(
                code=city_data['code'],
                defaults=city_data
            )
            if created:
                self.stdout.write(f'创建城市: {city.name}')
        
        self.stdout.write(
            self.style.SUCCESS('基础数据初始化完成！')
        )

