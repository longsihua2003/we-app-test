"""
工具函数
"""
import requests
from django.core.cache import cache
from django.conf import settings
import logging

logger = logging.getLogger('apps')


def get_city_name(city_code):
    """
    根据城市编码获取城市名称（带缓存）
    """
    cache_key = f'city_name_{city_code}'
    city_name = cache.get(cache_key)
    
    if city_name is None:
        from .models import City
        try:
            city = City.objects.get(code=city_code, is_active=True)
            city_name = city.name
            # 缓存1天
            cache.set(cache_key, city_name, 86400)
        except City.DoesNotExist:
            city_name = '未知城市'
    
    return city_name


def mask_mobile(mobile):
    """
    手机号脱敏
    """
    if not mobile or len(mobile) < 11:
        return mobile
    return f"{mobile[:3]}****{mobile[-4:]}"


def get_wechat_openid(code):
    """
    通过微信code获取openid
    """
    # 开发环境测试支持
    if settings.DEBUG and code.startswith('test_'):
        logger.info(f'使用测试code: {code}')
        return {
            'openid': f'test_openid_{code}',
            'session_key': 'test_session_key',
            'unionid': f'test_unionid_{code}'
        }
    
    # 检查微信配置
    if not settings.WECHAT_APPID or not settings.WECHAT_SECRET:
        logger.error('微信AppID或Secret未配置')
        return None
    
    url = 'https://api.weixin.qq.com/sns/jscode2session'
    params = {
        'appid': settings.WECHAT_APPID,
        'secret': settings.WECHAT_SECRET,
        'js_code': code,
        'grant_type': 'authorization_code'
    }
    
    try:
        response = requests.get(url, params=params, timeout=10)
        data = response.json()
        
        if 'openid' in data:
            return {
                'openid': data['openid'],
                'session_key': data.get('session_key'),
                'unionid': data.get('unionid')
            }
        else:
            logger.error(f'微信登录失败: {data}')
            return None
    except Exception as e:
        logger.error(f'微信登录异常: {e}')
        return None


def generate_snowflake_id():
    """
    生成雪花ID
    """
    from pysnowflake import SnowflakeGenerator
    gen = SnowflakeGenerator(42)
    return next(gen)

