"""
用户模块路由
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register('auth', views.AuthViewSet, basename='auth')
router.register('users', views.UserViewSet, basename='users')
router.register('call-logs', views.CallLogViewSet, basename='call-logs')

urlpatterns = [
    path('', include(router.urls)),
]

