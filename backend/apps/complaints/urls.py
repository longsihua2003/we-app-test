"""
投诉模块路由
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register('', views.ComplaintViewSet, basename='complaint')

urlpatterns = router.urls

