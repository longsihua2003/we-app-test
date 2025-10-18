"""
公共视图
"""
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from .models import Category, JobTag, City
from django.core.cache import cache
import logging

logger = logging.getLogger('apps')


class DictView(APIView):
    """
    获取数据字典
    """
    permission_classes = [AllowAny]

    def get(self, request):
        """获取分类、工种标签和城市字典"""
        # 尝试从缓存获取
        cache_key = 'dict_data'
        data = cache.get(cache_key)
        
        if data is None:
            try:
                # 获取分类和标签
                categories = []
                for category in Category.objects.filter(is_active=True, deleted=False):
                    tags = JobTag.objects.filter(
                        category_code=category.code,
                        is_active=True,
                        deleted=False
                    ).values('code', 'name', 'sort_order')
                    
                    categories.append({
                        'code': category.code,
                        'name': category.name,
                        'sort_order': category.sort_order,
                        'tags': list(tags)
                    })
                
                # 获取城市
                cities = list(City.objects.filter(is_active=True, deleted=False).values(
                    'code', 'name', 'province', 'is_hot', 'sort_order'
                ))
                
                data = {
                    'categories': categories,
                    'cities': cities
                }
                
                # 缓存1小时
                cache.set(cache_key, data, 3600)
                
            except Exception as e:
                logger.error(f'获取数据字典失败: {e}')
                return Response({
                    'success': False,
                    'message': '获取数据字典失败',
                    'data': None
                }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
        return Response({
            'success': True,
            'message': '获取成功',
            'data': data
        })


class CitiesView(APIView):
    """
    城市相关接口
    """
    permission_classes = [AllowAny]

    def get(self, request):
        """获取城市列表"""
        province = request.GET.get('province')
        is_hot = request.GET.get('is_hot')
        
        queryset = City.objects.filter(is_active=True, deleted=False)
        
        if province:
            queryset = queryset.filter(province=province)
        
        if is_hot is not None:
            queryset = queryset.filter(is_hot=is_hot.lower() == 'true')
        
        cities = list(queryset.values(
            'code', 'name', 'province', 'is_hot', 'sort_order'
        ))
        
        return Response({
            'success': True,
            'message': '获取成功',
            'data': cities
        })


class CategoriesView(APIView):
    """
    分类相关接口
    """
    permission_classes = [AllowAny]

    def get(self, request):
        """获取分类列表"""
        categories = []
        for category in Category.objects.filter(is_active=True, deleted=False):
            tags = JobTag.objects.filter(
                category_code=category.code,
                is_active=True,
                deleted=False
            ).values('code', 'name', 'sort_order')
            
            categories.append({
                'code': category.code,
                'name': category.name,
                'sort_order': category.sort_order,
                'tags': list(tags)
            })
        
        return Response({
            'success': True,
            'message': '获取成功',
            'data': categories
        })


class JobTagsView(APIView):
    """
    工种标签相关接口
    """
    permission_classes = [AllowAny]

    def get(self, request):
        """获取工种标签列表"""
        category_code = request.GET.get('category_code')
        
        queryset = JobTag.objects.filter(is_active=True, deleted=False)
        
        if category_code:
            queryset = queryset.filter(category_code=category_code)
        
        tags = list(queryset.values(
            'code', 'name', 'category_code', 'sort_order'
        ))
        
        return Response({
            'success': True,
            'message': '获取成功',
            'data': tags
        })

