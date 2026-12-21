"""Маршруты страниц приложения «КиноКомпас»."""

from django.contrib.auth import views as auth_views
from django.urls import path, reverse_lazy
from django.views.generic import TemplateView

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
    path("review/<int:review_id>/delete/", views.review_delete, name="review_delete"),

    # Контекстный подбор по настроению, времени и компании
    path("selection/", views.selection, name="selection"),

    # Аутентификация
    path("register/", views.register, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),

    # Восстановление пароля (стандартные представления Django)
    path(
        "password-reset/",
        auth_views.PasswordResetView.as_view(
            template_name="catalog/password_reset.html",
            email_template_name="catalog/emails/password_reset_email.txt",
            subject_template_name="catalog/emails/password_reset_subject.txt",
            success_url=reverse_lazy("catalog:password_reset_done"),
        ),
        name="password_reset",
    ),
    path(
        "password-reset/sent/",
        TemplateView.as_view(template_name="catalog/password_reset_sent.html"),
        name="password_reset_done",
    ),
    path(
        "reset/<uidb64>/<token>/",
        auth_views.PasswordResetConfirmView.as_view(
            template_name="catalog/password_reset_confirm.html",
            success_url=reverse_lazy("catalog:password_reset_complete"),
        ),
        name="password_reset_confirm",
    ),
    path(
        "reset/done/",
        TemplateView.as_view(template_name="catalog/password_reset_complete.html"),
        name="password_reset_complete",
    ),

    # Списки пользователя
    path("lists/", views.lists, name="lists"),
    path("lists/<slug:list_type>/", views.list_detail, name="list_detail"),
    path("lists/item/<int:item_id>/remove/", views.list_item_remove, name="list_item_remove"),

    # Личный профиль
    path("profile/", views.profile, name="profile"),
    path("profile/edit/", views.profile_edit, name="profile_edit"),
]
