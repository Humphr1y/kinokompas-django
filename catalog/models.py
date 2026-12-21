"""Модели данных веб-приложения «КиноКомпас»."""

from django.conf import settings
from django.db import models


class Genre(models.Model):
    """Жанр фильма."""

    name = models.CharField("название", max_length=64, unique=True)

    class Meta:
        verbose_name = "жанр"
        verbose_name_plural = "жанры"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Mood(models.Model):
    """Настроение для контекстного подбора."""

    name = models.CharField("название", max_length=64, unique=True)

    class Meta:
        verbose_name = "настроение"
        verbose_name_plural = "настроения"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Platform(models.Model):
    """Стриминговая платформа."""

    name = models.CharField("название", max_length=64, unique=True)
    description = models.CharField("описание", max_length=255, blank=True)

    class Meta:
        verbose_name = "платформа"
        verbose_name_plural = "платформы"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Movie(models.Model):
    """Фильм или сериал."""

    title = models.CharField("название", max_length=200, db_index=True)
    original_title = models.CharField("оригинальное название", max_length=200, blank=True)
    year = models.PositiveSmallIntegerField("год выпуска", db_index=True)
    country = models.CharField("страна", max_length=100, db_index=True)
    genres = models.ManyToManyField(Genre, verbose_name="жанры", related_name="movies", blank=True)
    moods = models.ManyToManyField(Mood, verbose_name="настроения", related_name="movies", blank=True)
    rating = models.DecimalField("рейтинг", max_digits=3, decimal_places=1, default=0.0, db_index=True)
    duration = models.PositiveSmallIntegerField("длительность, мин", help_text="0 — не указана")
    director = models.CharField("режиссёр", max_length=200, blank=True)
    actors = models.TextField("актёры", blank=True)
    description = models.TextField("описание", blank=True)
    poster_url = models.URLField("постер", blank=True)
    trailer_url = models.URLField("трейлер", blank=True)
    companions = models.CharField(
        "компания",
        max_length=50,
        blank=True,
        help_text="Через запятую: solo, couple, family",
    )
    created_at = models.DateTimeField("добавлен", auto_now_add=True)

    class Meta:
        verbose_name = "фильм"
        verbose_name_plural = "фильмы"
        ordering = ["-rating", "title"]
        indexes = [
            models.Index(fields=["year", "rating"]),
        ]

    def __str__(self):
        return f"{self.title} ({self.year})"


class MoviePlatform(models.Model):
    """Доступность фильма на платформе и способ доступа."""

    class AccessType(models.TextChoices):
        SUBSCRIPTION = "subscription", "Подписка"
        RENT = "rent", "Аренда"
        PURCHASE = "purchase", "Покупка"
        FREE = "free", "Бесплатно"

    movie = models.ForeignKey(Movie, verbose_name="фильм", on_delete=models.CASCADE,
                              related_name="platform_links")
    platform = models.ForeignKey(Platform, verbose_name="платформа", on_delete=models.CASCADE,
                                 related_name="movie_links")
    access_type = models.CharField("способ доступа", max_length=20,
                                   choices=AccessType.choices, default=AccessType.SUBSCRIPTION)

    class Meta:
        verbose_name = "доступность на платформе"
        verbose_name_plural = "доступность на платформах"
        constraints = [
            models.UniqueConstraint(fields=["movie", "platform", "access_type"],
                                    name="unique_movie_platform_access"),
        ]

    def __str__(self):
        return f"{self.movie} — {self.platform} ({self.get_access_type_display()})"


class Profile(models.Model):
    """Дополнительные данные пользователя."""

    class Role(models.TextChoices):
        USER = "USER", "Пользователь"
        ADMIN = "ADMIN", "Администратор"

    user = models.OneToOneField(settings.AUTH_USER_MODEL, verbose_name="пользователь",
                                on_delete=models.CASCADE, related_name="profile")
    role = models.CharField("роль", max_length=10, choices=Role.choices, default=Role.USER)
    banned = models.BooleanField("заблокирован", default=False)

    class Meta:
        verbose_name = "профиль"
        verbose_name_plural = "профили"

    def __str__(self):
        return f"{self.user} ({self.get_role_display()})"


class ListItem(models.Model):
    """Элемент списка пользователя."""

    class ListType(models.TextChoices):
        WANT = "want", "Хочу посмотреть"
        SEEN = "seen", "Просмотрено"
        FAVORITE = "favorite", "Избранное"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, verbose_name="пользователь",
                             on_delete=models.CASCADE, related_name="list_items")
    movie = models.ForeignKey(Movie, verbose_name="фильм", on_delete=models.CASCADE,
                              related_name="list_items")
    list_type = models.CharField("список", max_length=10, choices=ListType.choices)
    added_at = models.DateTimeField("добавлен", auto_now_add=True)

    class Meta:
        verbose_name = "элемент списка"
        verbose_name_plural = "элементы списков"
        ordering = ["-added_at"]
        constraints = [
            models.UniqueConstraint(fields=["user", "movie", "list_type"],
                                    name="unique_user_movie_list"),
        ]

    def __str__(self):
        return f"{self.user} → {self.movie} [{self.list_type}]"


class Review(models.Model):
    """Оценка и отзыв пользователя о фильме."""

    user = models.ForeignKey(settings.AUTH_USER_MODEL, verbose_name="пользователь",
                             on_delete=models.CASCADE, related_name="reviews")
    movie = models.ForeignKey(Movie, verbose_name="фильм", on_delete=models.CASCADE,
                              related_name="reviews")
    score = models.PositiveSmallIntegerField("оценка", help_text="от 1 до 10")
    text = models.TextField("отзыв", blank=True)
    spoiler_free = models.BooleanField("без спойлеров", default=False)
    created_at = models.DateTimeField("создан", auto_now_add=True)

    class Meta:
        verbose_name = "отзыв"
        verbose_name_plural = "отзывы"
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(fields=["user", "movie"], name="unique_user_movie_review"),
            models.CheckConstraint(condition=models.Q(score__gte=1, score__lte=10),
                                   name="review_score_1_10"),
        ]

    def __str__(self):
        return f"{self.user} → {self.movie}: {self.score}"
