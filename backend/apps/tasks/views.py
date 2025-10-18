"""
任务视图
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from django_filters.rest_framework import DjangoFilterBackend
from django.utils import timezone

from .models import JobTask
from .serializers import (
    TaskListSerializer,
    TaskDetailSerializer,
    TaskCreateSerializer
)
from .filters import TaskFilter
from apps.common.constants import TASK_STATUS_TAKEN


class TaskViewSet(viewsets.ModelViewSet):
    """任务视图集"""
    
    queryset = JobTask.objects.select_related('publisher', 'taker').filter(deleted=False)
    filter_backends = [DjangoFilterBackend]
    filterset_class = TaskFilter
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    def get_serializer_class(self):
        if self.action == 'list':
            return TaskListSerializer
        elif self.action == 'create':
            return TaskCreateSerializer
        return TaskDetailSerializer
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # 根据不同action过滤
        if self.action == 'my_published':
            queryset = queryset.filter(publisher=self.request.user)
        elif self.action == 'my_taken':
            queryset = queryset.filter(taker=self.request.user)
        
        # 对于列表接口，只显示开放状态的任务
        if self.action == 'list':
            queryset = queryset.filter(status='open')
        
        return queryset
    
    def list(self, request, *args, **kwargs):
        """任务列表"""
        queryset = self.filter_queryset(self.get_queryset())
        
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            paginated_response = self.get_paginated_response(serializer.data)
            # 包装分页响应
            paginated_response.data = {
                'success': True,
                'message': '获取成功',
                'data': paginated_response.data
            }
            return paginated_response
        
        serializer = self.get_serializer(queryset, many=True)
        return Response({
            'success': True,
            'message': '获取成功',
            'data': serializer.data
        })
    
    def retrieve(self, request, *args, **kwargs):
        """任务详情"""
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response({
            'success': True,
            'message': '获取成功',
            'data': serializer.data
        })
    
    def create(self, request, *args, **kwargs):
        """发布任务"""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        
        # 触发订阅通知（异步任务）
        # from apps.subscriptions.tasks import notify_new_task
        # notify_new_task.delay(serializer.instance.id)
        
        return Response({
            'success': True,
            'message': '发布成功',
            'data': TaskDetailSerializer(serializer.instance, context={'request': request}).data
        }, status=status.HTTP_201_CREATED)
    
    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def take(self, request, pk=None):
        """接单"""
        task = self.get_object()
        user = request.user
        
        # 检查是否可以接单
        if not task.can_be_taken_by(user):
            return Response({
                'success': False,
                'message': '该任务不可接单',
                'data': None
            }, status=status.HTTP_400_BAD_REQUEST)
        
        # 更新任务状态
        task.status = TASK_STATUS_TAKEN
        task.taker = user
        task.taken_at = timezone.now()
        task.updater = user.nickname
        task.save()
        
        # 发送通知给发布者（使用Celery异步）
        # from apps.subscriptions.tasks import notify_task_taken
        # notify_task_taken.delay(task.id)
        
        serializer = TaskDetailSerializer(task, context={'request': request})
        return Response({
            'success': True,
            'message': '接单成功',
            'data': serializer.data
        })
    
    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def my_published(self, request):
        """我发布的任务"""
        queryset = self.filter_queryset(self.get_queryset())
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = TaskListSerializer(page, many=True, context={'request': request})
            return self.get_paginated_response({
                'success': True,
                'message': '获取成功',
                'data': serializer.data
            })
        
        serializer = TaskListSerializer(queryset, many=True, context={'request': request})
        return Response({
            'success': True,
            'message': '获取成功',
            'data': serializer.data
        })
    
    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def my_taken(self, request):
        """我接的任务"""
        queryset = self.filter_queryset(self.get_queryset())
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = TaskListSerializer(page, many=True, context={'request': request})
            return self.get_paginated_response({
                'success': True,
                'message': '获取成功',
                'data': serializer.data
            })
        
        serializer = TaskListSerializer(queryset, many=True, context={'request': request})
        return Response({
            'success': True,
            'message': '获取成功',
            'data': serializer.data
        })

