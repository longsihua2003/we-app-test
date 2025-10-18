"""
公共模块路由
"""
from django.urls import path
from . import views
from .upload_views import ImageUploadView, MultipleImageUploadView

urlpatterns = [
    path('dict/', views.DictView.as_view(), name='dict'),
    path('cities/', views.CitiesView.as_view(), name='cities'),
    path('categories/', views.CategoriesView.as_view(), name='categories'),
    path('job-tags/', views.JobTagsView.as_view(), name='job-tags'),
    path('upload/image/', ImageUploadView.as_view(), name='upload-image'),
    path('upload/images/', MultipleImageUploadView.as_view(), name='upload-images'),
]

