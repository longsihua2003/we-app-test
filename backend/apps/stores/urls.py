"""
门店模块路由
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register('', views.StoreViewSet, basename='store')

urlpatterns = router.urls

