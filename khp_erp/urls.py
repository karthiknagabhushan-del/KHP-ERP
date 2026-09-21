"""
URL configuration for khp_erp project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
"""

from django.urls import path

from khp_erp.admin import admin_site

urlpatterns = [
    path("admin/", admin_site.urls),
]
