"""
异常处理
"""
from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status
import logging

logger = logging.getLogger('apps')


def custom_exception_handler(exc, context):
    """
    自定义异常处理器，统一返回格式
    """
    # 调用REST framework默认的异常处理器
    response = exception_handler(exc, context)

    if response is not None:
        # 统一错误响应格式
        custom_response = {
            'success': False,
            'message': str(exc),
            'data': None,
            'errors': response.data
        }
        response.data = custom_response

    else:
        # 处理未被捕获的异常
        logger.error(f'Unhandled exception: {exc}', exc_info=True)
        response = Response({
            'success': False,
            'message': '服务器内部错误',
            'data': None,
            'errors': str(exc)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    return response

