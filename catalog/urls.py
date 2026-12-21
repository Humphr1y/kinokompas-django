"""Маршруты страниц приложения «КиноКомпас»."""

from django.urls import path

from . import views

app_name = "catalog"

urlpatterns = [
    # Главная страница: рекомендации (для гостя — популярные фильмы)
    path("", views.home, name="home"),

    # Каталог фильмов и сериалов с поиском и фильтрацией
    path("catalog/", views.catalog, name="catalog"),

    # Карточка фильма: детальная информация и блок «Где смотреть»
    path("movie/<int:movie_id>/", views.movie_detail, name="movie_detail"),

    # Контекстный подбор по настроению, времени и компании
    path("selection/", views.selection, name="selection"),

    # Аутентификация
    path("register/", views.register, name="register"),
    path("login/", views.login, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("password-reset/", views.password_reset, name="password_reset"),

    # Списки пользователя
    path("lists/", views.lists, name="lists"),
    path("lists/<slug:list_type>/", views.list_detail, name="list_detail"),

    # Личный профиль
    path("profile/", views.profile, name="profile"),
    path("profile/edit/", views.profile_edit, name="profile_edit"),
]
