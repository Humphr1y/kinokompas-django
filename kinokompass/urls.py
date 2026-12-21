"""Корневая конфигурация маршрутов проекта «КиноКомпас»."""

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    # Административная панель Django
    path("admin/", admin.site.urls),

    # Страницы веб-приложения
    path("", include("catalog.urls")),
]
