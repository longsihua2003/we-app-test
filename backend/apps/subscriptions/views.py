"""
订阅视图
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import Subscription
from .serializers import SubscriptionSerializer


class SubscriptionViewSet(viewsets.GenericViewSet):
    """订阅视图集"""
    
    permission_classes = [IsAuthenticated]
    queryset = Subscription.objects.all()
    serializer_class = SubscriptionSerializer
    
    @action(detail=False, methods=['get'])
    def me(self, request):
        """获取我的订阅"""
        subscription, created = Subscription.objects.get_or_create(
            user=request.user,
            defaults={'creator': request.user.nickname}
        )
        serializer = self.get_serializer(subscription)
        return Response({
            'success': True,
            'message': '获取成功',
            'data': serializer.data
        })
    
    @action(detail=False, methods=['put'])
    def update_me(self, request):
        """更新我的订阅"""
        subscription, created = Subscription.objects.get_or_create(
            user=request.user,
            defaults={'creator': request.user.nickname}
        )
        
        serializer = self.get_serializer(subscription, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save(updater=request.user.nickname)
        
        return Response({
            'success': True,
            'message': '订阅更新成功',
            'data': serializer.data
        })

