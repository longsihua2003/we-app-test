"""
分页器
"""
from rest_framework.pagination import PageNumberPagination


class StandardPagination(PageNumberPagination):
    """标准分页器"""
    page_size = 20
    page_size_query_param = 'size'
    page_query_param = 'page'
    max_page_size = 100

