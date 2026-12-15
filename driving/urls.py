"""driving URL Configuration

https://docs.djangoproject.com/en/5.2/topics/http/urls/
"""
from django.conf import settings
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    # 管理画面の URL は DJANGO_ADMIN_URL で変えられる（settings.ADMIN_URL）
    path(settings.ADMIN_URL, admin.site.urls),
    path('', include('myapp.urls')),
]
