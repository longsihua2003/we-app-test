"""
门店视图
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters

from .models import StoreProfile
from .serializers import (
    StoreListSerializer,
    StoreDetailSerializer,
    StoreCreateSerializer
)


class StoreViewSet(viewsets.ModelViewSet):
    """门店视图集"""
    
    queryset = StoreProfile.objects.select_related('owner').filter(deleted=False)
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    search_fields = ['name', 'intro']
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    def get_serializer_class(self):
        if self.action == 'list':
            return StoreListSerializer
        elif self.action == 'create':
            return StoreCreateSerializer
        return StoreDetailSerializer
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # 筛选条件
        city = self.request.query_params.get('city')
        if city:
            queryset = queryset.filter(city_code=city)
        
        skills = self.request.query_params.get('skills')
        if skills:
            from django.db.models import Q
            q = Q()
            for skill in skills.split(','):
                q |= Q(skills__contains=skill)
            queryset = queryset.filter(q)
        
        return queryset
    
    def create(self, request, *args, **kwargs):
        """提交门店认证"""
        # 检查是否已有门店
        if StoreProfile.objects.filter(owner=request.user).exists():
            return Response({
                'success': False,
                'message': '您已提交过认证申请',
                'data': None
            }, status=status.HTTP_400_BAD_REQUEST)
        
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        
        return Response({
            'success': True,
            'message': '认证申请已提交，请等待审核',
            'data': StoreDetailSerializer(serializer.instance, context={'request': request}).data
        }, status=status.HTTP_201_CREATED)
    
    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def my(self, request):
        """获取我的门店信息"""
        try:
            store = StoreProfile.objects.get(owner=request.user, deleted=False)
            serializer = StoreDetailSerializer(store, context={'request': request})
            return Response({
                'success': True,
                'message': '获取成功',
                'data': serializer.data
            })
        except StoreProfile.DoesNotExist:
            return Response({
                'success': False,
                'message': '您还未提交认证',
                'data': None
            }, status=status.HTTP_404_NOT_FOUND)

