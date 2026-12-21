"""Настройка административной панели приложения «КиноКомпас»."""

from django.contrib import admin

from .models import Genre, ListItem, Mood, Movie, MoviePlatform, Platform, Profile, Review


class MoviePlatformInline(admin.TabularInline):
    model = MoviePlatform
    extra = 1


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ("title", "year", "country", "rating", "duration")
    list_filter = ("genres", "moods", "country", "year")
    search_fields = ("title", "original_title", "director", "actors")
    inlines = [MoviePlatformInline]


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Mood)
class MoodAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Platform)
class PlatformAdmin(admin.ModelAdmin):
    list_display = ("name", "description")
    search_fields = ("name",)


@admin.register(MoviePlatform)
class MoviePlatformAdmin(admin.ModelAdmin):
    list_display = ("movie", "platform", "access_type")
    list_filter = ("platform", "access_type")
    search_fields = ("movie__title", "platform__name")


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "role", "banned")
    list_filter = ("role", "banned")
    search_fields = ("user__username", "user__email")

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        # Роль ADMIN даёт доступ к административной панели
        user = obj.user
        user.is_staff = obj.role == Profile.Role.ADMIN
        if obj.role == Profile.Role.ADMIN:
            user.is_superuser = True
        user.save(update_fields=["is_staff", "is_superuser"])


@admin.register(ListItem)
class ListItemAdmin(admin.ModelAdmin):
    list_display = ("user", "movie", "list_type", "added_at")
    list_filter = ("list_type",)
    search_fields = ("user__username", "movie__title")


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("movie", "user", "score", "spoiler_free", "created_at")
    list_filter = ("score", "spoiler_free")
    search_fields = ("movie__title", "user__username", "text")
