"""
订阅模块路由
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register('', views.SubscriptionViewSet, basename='subscription')

urlpatterns = router.urls

