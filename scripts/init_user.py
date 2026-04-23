import django
import os
import sys

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(base_dir)
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "tracer.settings")
django.setup()

from web import models

# 往数据库添加数据
models.UserInfo.objects.create(
    username='ghy',
    email='871865861@qq.com',
    mobile_phone='1562587294',
    password='q871865861'
)
