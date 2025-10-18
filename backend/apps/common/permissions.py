"""
自定义权限类
"""
from rest_framework import permissions


class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    对象级权限：只有所有者可以编辑
    """
    def has_object_permission(self, request, view, obj):
        # 读取权限允许所有请求
        if request.method in permissions.SAFE_METHODS:
            return True

        # 写权限只允许所有者
        return obj.creator == request.user or hasattr(obj, 'user') and obj.user == request.user


class IsOwner(permissions.BasePermission):
    """
    对象级权限：只有所有者可以访问
    """
    def has_object_permission(self, request, view, obj):
        return obj.creator == request.user or hasattr(obj, 'user') and obj.user == request.user

