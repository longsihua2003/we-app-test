"""
任务过滤器
"""
from django_filters import rest_framework as filters
from .models import JobTask


class TaskFilter(filters.FilterSet):
    """任务过滤器"""
    
    city = filters.CharFilter(field_name='city_code', lookup_expr='exact')
    category = filters.CharFilter(field_name='category', lookup_expr='exact')
    tags = filters.CharFilter(method='filter_tags')
    status = filters.CharFilter(field_name='status', lookup_expr='exact')
    sort = filters.CharFilter(method='filter_sort')
    
    class Meta:
        model = JobTask
        fields = ['city', 'category', 'tags', 'status']
    
    def filter_tags(self, queryset, name, value):
        """按工种标签筛选"""
        if value:
            tags = value.split(',')
            from django.db.models import Q
            q = Q()
            for tag in tags:
                q |= Q(tags__contains=tag)
            return queryset.filter(q)
        return queryset
    
    def filter_sort(self, queryset, name, value):
        """排序"""
        if value == 'latest':
            return queryset.order_by('-create_time')
        elif value == 'budget':
            return queryset.order_by('-budget_max')
        return queryset

