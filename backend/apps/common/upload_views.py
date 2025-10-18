"""
文件上传视图
"""
import os
import uuid
from django.conf import settings
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, AllowAny
# from PIL import Image  # 暂时不需要图片处理
import logging

logger = logging.getLogger('apps')


class ImageUploadView(APIView):
    """
    图片上传接口
    """
    permission_classes = [AllowAny]  # 临时允许匿名上传，后续可以根据需要调整

    def post(self, request):
        """上传图片"""
        try:
            # 获取上传的文件
            file = request.FILES.get('file')
            if not file:
                return Response({
                    'success': False,
                    'message': '请选择要上传的文件',
                    'data': None
                }, status=status.HTTP_400_BAD_REQUEST)

            # 检查文件类型
            allowed_types = ['image/jpeg', 'image/jpg', 'image/png', 'image/gif']
            if file.content_type not in allowed_types:
                return Response({
                    'success': False,
                    'message': '只支持 JPG、PNG、GIF 格式的图片',
                    'data': None
                }, status=status.HTTP_400_BAD_REQUEST)

            # 检查文件大小（5MB）
            max_size = 5 * 1024 * 1024
            if file.size > max_size:
                return Response({
                    'success': False,
                    'message': '图片大小不能超过 5MB',
                    'data': None
                }, status=status.HTTP_400_BAD_REQUEST)

            # 生成文件名
            file_extension = os.path.splitext(file.name)[1]
            filename = f"{uuid.uuid4().hex}{file_extension}"
            
            # 确定存储路径
            upload_path = f"uploads/images/{filename}"
            
            # 保存文件
            saved_path = default_storage.save(upload_path, ContentFile(file.read()))
            
            # 获取文件URL
            file_url = default_storage.url(saved_path)
            
            # 如果是本地存储，构建完整URL
            if hasattr(settings, 'MEDIA_URL') and settings.MEDIA_URL:
                if not file_url.startswith('http'):
                    file_url = f"{request.build_absolute_uri('/')[:-1]}{file_url}"
            
            return Response({
                'success': True,
                'message': '上传成功',
                'data': {
                    'url': file_url,
                    'filename': filename,
                    'size': file.size,
                    'content_type': file.content_type
                }
            })

        except Exception as e:
            logger.error(f'图片上传失败: {e}')
            return Response({
                'success': False,
                'message': '上传失败，请重试',
                'data': None
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class MultipleImageUploadView(APIView):
    """
    多图片上传接口
    """
    permission_classes = [AllowAny]  # 临时允许匿名上传，后续可以根据需要调整

    def post(self, request):
        """批量上传图片"""
        try:
            files = request.FILES.getlist('files')
            if not files:
                return Response({
                    'success': False,
                    'message': '请选择要上传的文件',
                    'data': None
                }, status=status.HTTP_400_BAD_REQUEST)

            # 检查文件数量
            max_count = 9
            if len(files) > max_count:
                return Response({
                    'success': False,
                    'message': f'最多只能上传 {max_count} 张图片',
                    'data': None
                }, status=status.HTTP_400_BAD_REQUEST)

            uploaded_files = []
            allowed_types = ['image/jpeg', 'image/jpg', 'image/png', 'image/gif']
            max_size = 5 * 1024 * 1024

            for file in files:
                # 检查文件类型
                if file.content_type not in allowed_types:
                    return Response({
                        'success': False,
                        'message': f'文件 {file.name} 格式不支持，只支持 JPG、PNG、GIF 格式',
                        'data': None
                    }, status=status.HTTP_400_BAD_REQUEST)

                # 检查文件大小
                if file.size > max_size:
                    return Response({
                        'success': False,
                        'message': f'文件 {file.name} 大小超过 5MB 限制',
                        'data': None
                    }, status=status.HTTP_400_BAD_REQUEST)

                # 生成文件名
                file_extension = os.path.splitext(file.name)[1]
                filename = f"{uuid.uuid4().hex}{file_extension}"
                
                # 确定存储路径
                upload_path = f"uploads/images/{filename}"
                
                # 保存文件
                saved_path = default_storage.save(upload_path, ContentFile(file.read()))
                
                # 获取文件URL
                file_url = default_storage.url(saved_path)
                
                # 如果是本地存储，构建完整URL
                if hasattr(settings, 'MEDIA_URL') and settings.MEDIA_URL:
                    if not file_url.startswith('http'):
                        file_url = f"{request.build_absolute_uri('/')[:-1]}{file_url}"
                
                uploaded_files.append({
                    'url': file_url,
                    'filename': filename,
                    'size': file.size,
                    'content_type': file.content_type
                })

            return Response({
                'success': True,
                'message': f'成功上传 {len(uploaded_files)} 张图片',
                'data': uploaded_files
            })

        except Exception as e:
            logger.error(f'批量图片上传失败: {e}')
            return Response({
                'success': False,
                'message': '上传失败，请重试',
                'data': None
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
