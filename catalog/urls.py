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
    path("movie/<int:movie_id>/list/", views.movie_list_toggle, name="movie_list_toggle"),
    path("movie/<int:movie_id>/review/", views.review_create, name="review_create"),

    # Контекстный подбор по настроению, времени и компании
    path("selection/", views.selection, name="selection"),

    # Аутентификация
    path("register/", views.register, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("password-reset/", views.password_reset, name="password_reset"),

    # Списки пользователя
    path("lists/", views.lists, name="lists"),
    path("lists/<slug:list_type>/", views.list_detail, name="list_detail"),
    path("lists/item/<int:item_id>/remove/", views.list_item_remove, name="list_item_remove"),

    # Личный профиль
    path("profile/", views.profile, name="profile"),
    path("profile/edit/", views.profile_edit, name="profile_edit"),
]
