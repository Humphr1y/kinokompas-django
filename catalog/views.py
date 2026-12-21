"""Представления веб-приложения «КиноКомпас»."""

from django.contrib import messages
from django.contrib.auth import authenticate, get_user_model, login as auth_login, logout
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Avg, Q
from django.http import Http404, HttpResponseRedirect
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .forms import LoginForm, ProfileForm, RegisterForm, ReviewForm
from .models import Genre, ListItem, Mood, Movie, Profile, Review

User = get_user_model()


# ---------- Вспомогательные функции ----------

def _get_profile(user):
    profile, _ = Profile.objects.get_or_create(user=user)
    return profile


def _time_filter(qs, time_value):
    """Фильтр по доступному времени."""
    if time_value == "short":
        return qs.filter(duration__gt=0, duration__lte=60)
    if time_value == "medium":
        return qs.filter(duration__gt=60, duration__lte=120)
    if time_value == "long":
        return qs.filter(duration__gt=120)
    return qs


# ---------- Главная ----------

def home(request):
    movies = Movie.objects.all()

    recommendations = movies.order_by("-rating")[:8]
    if request.user.is_authenticated:
        favorite_ids = set(
            ListItem.objects.filter(user=request.user, list_type=ListItem.ListType.FAVORITE)
            .values_list("movie_id", flat=True)
        )
        rated_ids = set(
            Review.objects.filter(user=request.user).values_list("movie_id", flat=True)
        )
        seen_ids = favorite_ids | rated_ids
        if seen_ids:
            genre_ids = set(
                Movie.objects.filter(pk__in=seen_ids).values_list("genres__id", flat=True)
            )
            if genre_ids:
                personal = (
                    movies.exclude(pk__in=seen_ids)
                    .filter(genres__in=genre_ids)
                    .distinct()
                    .order_by("-rating")[:8]
                )
                if personal:
                    recommendations = personal

    context = {
        "recommendations": recommendations,
        "page_code": "home",
    }
    return render(request, "catalog/home.html", context)


# ---------- Каталог ----------

def catalog(request):
    qs = Movie.objects.all()

    q = request.GET.get("q", "").strip()
    if q:
        qs = qs.filter(
            Q(title__icontains=q)
            | Q(original_title__icontains=q)
            | Q(director__icontains=q)
            | Q(actors__icontains=q)
        )

    genre_id = request.GET.get("genre", "")
    if genre_id.isdigit():
        qs = qs.filter(genres__id=int(genre_id))

    year = request.GET.get("year", "")
    if year.isdigit():
        qs = qs.filter(year=int(year))

    country = request.GET.get("country", "").strip()
    if country:
        qs = qs.filter(country__iexact=country)

    rating_min = request.GET.get("rating", "")
    if rating_min.replace(".", "", 1).isdigit():
        qs = qs.filter(rating__gte=float(rating_min))

    duration = request.GET.get("duration", "")
    qs = _time_filter(qs, duration)

    sort = request.GET.get("sort", "rating")
    sort_map = {
        "rating": "-rating",
        "year": "-year",
        "title": "title",
    }
    qs = qs.distinct().order_by(sort_map.get(sort, "-rating"), "title")

    paginator = Paginator(qs, 12)
    page_obj = paginator.get_page(request.GET.get("page"))

    years = (
        Movie.objects.values_list("year", flat=True).distinct().order_by("-year")
    )
    countries = (
        Movie.objects.values_list("country", flat=True).distinct().order_by("country")
    )

    context = {
        "page_obj": page_obj,
        "genres": Genre.objects.all(),
        "years": [y for y in years if y],
        "countries": [c for c in countries if c],
        "filters": {
            "q": q,
            "genre": genre_id,
            "year": year,
            "country": country,
            "rating": rating_min,
            "duration": duration,
            "sort": sort,
        },
        "page_code": "catalog",
    }
    return render(request, "catalog/catalog.html", context)


# ---------- Карточка фильма ----------

def movie_detail(request, movie_id):
    movie = get_object_or_404(Movie.objects.prefetch_related("genres", "moods"), pk=movie_id)
    platform_links = movie.platform_links.select_related("platform").all()
    reviews = movie.reviews.select_related("user").all()
    avg_score = reviews.aggregate(avg=Avg("score"))["avg"]

    in_lists = []
    review_form = ReviewForm()
    if request.user.is_authenticated:
        in_lists = list(
            ListItem.objects.filter(user=request.user, movie=movie).values_list("list_type", flat=True)
        )

    context = {
        "movie": movie,
        "platform_links": platform_links,
        "reviews": reviews,
        "avg_score": avg_score,
        "in_lists": in_lists,
        "review_form": review_form,
        "list_types": ListItem.ListType.choices,
        "page_code": "",
    }
    return render(request, "catalog/movie_detail.html", context)


@login_required
@require_POST
def movie_list_toggle(request, movie_id):
    """Добавление фильма в список или удаление из него."""
    movie = get_object_or_404(Movie, pk=movie_id)
    list_type = request.POST.get("list_type", "")
    valid = {value for value, _ in ListItem.ListType.choices}
    if list_type not in valid:
        raise Http404("Неизвестный тип списка")

    item = ListItem.objects.filter(user=request.user, movie=movie, list_type=list_type).first()
    if item is None:
        ListItem.objects.create(user=request.user, movie=movie, list_type=list_type)
        messages.success(request, f"Фильм добавлен в список «{item_label(list_type)}».")
    else:
        item.delete()
        messages.info(request, f"Фильм удалён из списка «{item_label(list_type)}».")
    return redirect(reverse("catalog:movie_detail", args=[movie.pk]))


def item_label(list_type):
    return dict(ListItem.ListType.choices).get(list_type, list_type)


@login_required
@require_POST
def review_create(request, movie_id):
    movie = get_object_or_404(Movie, pk=movie_id)
    form = ReviewForm(request.POST)
    if form.is_valid():
        Review.objects.update_or_create(
            user=request.user,
            movie=movie,
            defaults={
                "score": form.cleaned_data["score"],
                "text": form.cleaned_data.get("text", ""),
                "spoiler_free": form.cleaned_data.get("spoiler_free", False),
            },
        )
        messages.success(request, "Оценка и отзыв сохранены.")
    else:
        messages.error(request, "Проверьте оценку: она должна быть от 1 до 10.")
    return redirect(reverse("catalog:movie_detail", args=[movie.pk]))


@login_required
@require_POST
def review_delete(request, review_id):
    """Удаление собственного отзыва (администратор может удалить любой)."""
    review = get_object_or_404(Review, pk=review_id)
    if review.user_id != request.user.id and not request.user.is_staff:
        raise Http404("Отзыв не найден")
    movie_id = review.movie_id
    review.delete()
    messages.info(request, "Отзыв удалён.")
    return redirect(reverse("catalog:movie_detail", args=[movie_id]))


# ---------- Контекстный подбор ----------

TIME_CHOICES = [
    ("", "Любое время"),
    ("short", "До 1 часа"),
    ("medium", "1–2 часа"),
    ("long", "Более 2 часов"),
]

COMPANY_CHOICES = [
    ("", "Не важно"),
    ("solo", "Один"),
    ("couple", "Вдвоём"),
    ("family", "С семьёй"),
]


def selection(request):
    mood_id = request.GET.get("mood", "")
    time_value = request.GET.get("time", "")
    company = request.GET.get("company", "")

    results = None
    applied = False
    if mood_id or time_value or company:
        applied = True
        qs = Movie.objects.all()
        if mood_id.isdigit():
            qs = qs.filter(moods__id=int(mood_id))
        if company:
            qs = qs.filter(companions__icontains=company)
        qs = _time_filter(qs, time_value)
        results = qs.distinct().order_by("-rating")

    context = {
        "moods": Mood.objects.all(),
        "time_choices": TIME_CHOICES,
        "company_choices": COMPANY_CHOICES,
        "selected": {"mood": mood_id, "time": time_value, "company": company},
        "results": results,
        "applied": applied,
        "page_code": "selection",
    }
    return render(request, "catalog/selection.html", context)


# ---------- Списки ----------

@login_required
def lists(request):
    tab = request.GET.get("tab", ListItem.ListType.WANT)
    valid = {value for value, _ in ListItem.ListType.choices}
    if tab not in valid:
        tab = ListItem.ListType.WANT

    tabs = []
    for value, label in ListItem.ListType.choices:
        tabs.append({
            "value": value,
            "label": label,
            "count": ListItem.objects.filter(user=request.user, list_type=value).count(),
            "active": value == tab,
        })

    items = (
        ListItem.objects.filter(user=request.user, list_type=tab)
        .select_related("movie")
        .prefetch_related("movie__genres")
    )
    context = {
        "tab": tab,
        "tabs": tabs,
        "items": items,
        "page_code": "lists",
    }
    return render(request, "catalog/lists.html", context)


@login_required
def list_detail(request, list_type):
    valid = {value for value, _ in ListItem.ListType.choices}
    if list_type not in valid:
        raise Http404("Неизвестный тип списка")
    return HttpResponseRedirect(reverse("catalog:lists") + f"?tab={list_type}")


@login_required
@require_POST
def list_item_remove(request, item_id):
    item = get_object_or_404(ListItem, pk=item_id, user=request.user)
    tab = item.list_type
    item.delete()
    messages.info(request, "Фильм удалён из списка.")
    return redirect(reverse("catalog:lists") + f"?tab={tab}")


# ---------- Профиль ----------

@login_required
def profile(request):
    user_profile = _get_profile(request.user)
    context = {
        "profile": user_profile,
        "user": request.user,
        "list_count": ListItem.objects.filter(user=request.user).count(),
        "review_count": Review.objects.filter(user=request.user).count(),
        "page_code": "profile",
    }
    return render(request, "catalog/profile.html", context)


@login_required
def profile_edit(request):
    form = ProfileForm(request.POST or None, user=request.user)
    if request.method == "POST" and form.is_valid():
        user = request.user
        new_email = form.cleaned_data["email"]
        user.username = new_email
        user.email = new_email
        new_password = form.cleaned_data.get("new_password")
        if new_password:
            user.set_password(new_password)
        user.save()
        messages.success(request, "Профиль обновлён.")
        if new_password:
            return redirect("catalog:login")
        return redirect("catalog:profile")

    context = {
        "form": form,
        "page_code": "profile",
    }
    return render(request, "catalog/profile_edit.html", context)


# ---------- Аутентификация ----------

def register(request):
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        email = form.cleaned_data["email"]
        user = User.objects.create_user(username=email, email=email,
                                        password=form.cleaned_data["password1"])
        Profile.objects.create(user=user)
        auth_login(request, user)
        messages.success(request, "Учётная запись создана.")
        return redirect("catalog:home")

    return render(request, "catalog/register.html", {"form": form})


def login_view(request):
    form = LoginForm(request.POST or None)
    next_url = request.GET.get("next") or request.POST.get("next") or ""

    if request.method == "POST" and form.is_valid():
        user = authenticate(
            request,
            username=form.cleaned_data["email"],
            password=form.cleaned_data["password"],
        )
        if user is not None:
            profile = _get_profile(user)
            if profile.banned:
                messages.error(request, "Учётная запись заблокирована администратором.")
            else:
                auth_login(request, user)
                if profile.role == Profile.Role.ADMIN and not (user.is_staff and user.is_superuser):
                    user.is_staff = True
                    user.is_superuser = True
                    user.save(update_fields=["is_staff", "is_superuser"])
                if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
                    return redirect(next_url)
                return redirect("catalog:home")
        else:
            messages.error(request, "Неверный адрес электронной почты или пароль.")

    return render(request, "catalog/login.html", {"form": form, "next": next_url})


def logout_view(request):
    logout(request)
    messages.info(request, "Вы вышли из учётной записи.")
    return redirect("catalog:home")
