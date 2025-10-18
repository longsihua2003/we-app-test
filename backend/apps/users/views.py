"""
用户视图
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from django.utils import timezone
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .models import User, CallLog
from .serializers import (
    UserSerializer, 
    UserBriefSerializer,
    UserUpdateSerializer,
    WeChatLoginSerializer,
    BindMobileSerializer,
    CallLogSerializer,
    CallLogCreateSerializer
)
from apps.common.utils import get_wechat_openid


class AuthViewSet(viewsets.GenericViewSet):
    """认证视图集"""
    
    permission_classes = [AllowAny]
    
    @swagger_auto_schema(
        operation_summary="微信登录",
        operation_description="通过微信授权码进行登录",
        request_body=WeChatLoginSerializer,
        responses={
            200: openapi.Response(
                description="登录成功",
                examples={
                    "application/json": {
                        "success": True,
                        "message": "登录成功",
                        "data": {
                            "user": {
                                "id": 1,
                                "openid": "wx_openid_123",
                                "nickname": "用户昵称",
                                "avatar": "头像URL",
                                "mobile": "13800138000",
                                "role": "employer",
                                "is_verified": True
                            },
                            "tokens": {
                                "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
                                "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
                            }
                        }
                    }
                }
            ),
            400: openapi.Response(description="登录失败")
        },
        tags=['认证']
    )
    @action(detail=False, methods=['post'], url_path='wechat/login')
    def wechat_login(self, request):
        """微信登录"""
        serializer = WeChatLoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        code = serializer.validated_data['code']
        
        # 获取微信openid
        wechat_data = get_wechat_openid(code)
        if not wechat_data:
            return Response({
                'success': False,
                'message': '微信登录失败',
                'data': None
            }, status=status.HTTP_400_BAD_REQUEST)
        
        openid = wechat_data['openid']
        unionid = wechat_data.get('unionid')
        
        # 查找或创建用户
        user, created = User.objects.get_or_create(
            openid=openid,
            defaults={
                'unionid': unionid,
                'nickname': f'用户{openid[-6:]}',
            }
        )
        
        # 如果不是新用户，更新unionid
        if not created and unionid and not user.unionid:
            user.unionid = unionid
            user.save()
        
        # 生成JWT token
        refresh = RefreshToken.for_user(user)
        
        return Response({
            'success': True,
            'message': '登录成功',
            'data': {
                'access': str(refresh.access_token),
                'refresh': str(refresh),
                'user': UserSerializer(user).data
            }
        })
    
    @action(detail=False, methods=['post'], url_path='bind-mobile', permission_classes=[IsAuthenticated])
    def bind_mobile(self, request):
        """绑定手机号"""
        serializer = BindMobileSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        mobile = serializer.validated_data['mobile']
        # TODO: 验证短信验证码
        
        # 检查手机号是否已被绑定
        if User.objects.filter(mobile=mobile).exclude(id=request.user.id).exists():
            return Response({
                'success': False,
                'message': '该手机号已被绑定',
                'data': None
            }, status=status.HTTP_400_BAD_REQUEST)
        
        # 绑定手机号
        request.user.mobile = mobile
        request.user.save()
        
        return Response({
            'success': True,
            'message': '绑定成功',
            'data': UserSerializer(request.user).data
        })


class UserViewSet(viewsets.GenericViewSet):
    """用户视图集"""
    
    permission_classes = [IsAuthenticated]
    queryset = User.objects.all()
    serializer_class = UserSerializer
    
    def get_serializer_class(self):
        if self.action == 'update_me':
            return UserUpdateSerializer
        return UserSerializer
    
    @action(detail=False, methods=['get'])
    def me(self, request):
        """获取当前用户信息"""
        serializer = self.get_serializer(request.user)
        return Response({
            'success': True,
            'message': '获取成功',
            'data': serializer.data
        })
    
    @action(detail=False, methods=['put'])
    def update_me(self, request):
        """更新当前用户信息"""
        serializer = self.get_serializer(request.user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        
        # 返回更新后的完整用户信息
        user_serializer = UserSerializer(request.user)
        return Response({
            'success': True,
            'message': '更新成功',
            'data': user_serializer.data
        })
    
    @action(detail=False, methods=['post'])
    def change_role(self, request):
        """切换用户角色"""
        role = request.data.get('role')
        if role not in ['employer', 'worker', 'both']:
            return Response({
                'success': False,
                'message': '无效的角色类型',
                'data': None
            }, status=status.HTTP_400_BAD_REQUEST)
        
        request.user.role = role
        request.user.save()
        
        serializer = self.get_serializer(request.user)
        return Response({
            'success': True,
            'message': '角色切换成功',
            'data': serializer.data
        })


class CallLogViewSet(viewsets.GenericViewSet):
    """拨号记录视图集"""
    
    permission_classes = [IsAuthenticated]
    queryset = CallLog.objects.all()
    serializer_class = CallLogSerializer
    
    def get_serializer_class(self):
        if self.action == 'create_log':
            return CallLogCreateSerializer
        return CallLogSerializer
    
    @action(detail=False, methods=['post'])
    def create_log(self, request):
        """记录拨号"""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        CallLog.objects.create(
            user=request.user,
            mobile=serializer.validated_data['mobile'],
            source_type=serializer.validated_data['source_type'],
            source_id=serializer.validated_data['source_id'],
            creator=request.user.nickname
        )
        
        return Response({
            'success': True,
            'message': '记录成功',
            'data': None
        })
    
    @action(detail=False, methods=['get'])
    def my(self, request):
        """我的拨号记录"""
        queryset = self.queryset.filter(user=request.user).order_by('-create_time')
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response({
                'success': True,
                'message': '获取成功',
                'data': serializer.data
            })
        
        serializer = self.get_serializer(queryset, many=True)
        return Response({
            'success': True,
            'message': '获取成功',
            'data': serializer.data
        })

