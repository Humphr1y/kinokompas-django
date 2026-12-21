"""Демонстрационные данные для веб-приложения «КиноКомпас».

Запуск:
    python manage.py seed_demo
"""

from urllib.parse import quote

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from catalog.models import (
    Genre, ListItem, Mood, Movie, MoviePlatform, Platform, Profile, Review,
)

User = get_user_model()

GENRES = ["Драма", "Комедия", "Фантастика", "Триллер", "Боевик",
          "Анимация", "Ужасы", "Мелодрама", "Детектив", "Приключения"]

MOODS = ["Захватывающее", "Смешное", "Романтическое", "Грустное", "Спокойное", "Страшно"]

PLATFORMS = {
    "Кинопоиск": "Онлайн-кинотеатр",
    "Wink": "Онлайн-кинотеатр",
    "Иви": "Онлайн-кинотеатр",
    "Okko": "Онлайн-кинотеатр",
    "Netflix": "Международный стриминг",
    "Apple TV+": "Международный стриминг",
}

POSTER_FILES = {
    "Начало": "nachalo.jpg",
    "Зелёная миля": "zelenaya_milya.jpg",
    "Паразиты": "parazity.png",
    "Интерстеллар": "interstellar.jpg",
    "Шрек": "shrek.jpg",
    "Один дома": "odin_doma.jpg",
    "Молчание ягнят": "molchanie_yagnyat.jpg",
    "Ла-Ла Ленд": "la_la_land.png",
    "Как приручить дракона": "drakon.jpg",
    "Дюна": "duna.jpg",
    "Достать ножи": "nozhi.jpeg",
    "Социальная сеть": "social_network.png",
    "Побег из Шоушенка": "shoushenk.jpg",
    "Криминальное чтиво": "chitvo.jpg",
    "Форрест Гамп": "gamp.jpg",
    "Титаник": "titanik.png",
    "Властелин колец: Братство кольца": "vk.jpg",
    "Гарри Поттер и философский камень": "garri.jpg",
    "Матрица": "matrica.png",
    "Тёмный рыцарь": "temny_rycar.jpg",
}

MOVIES = [
    {
        "title": "Начало", "original_title": "Inception", "year": 2010, "country": "США",
        "genres": ["Фантастика", "Триллер", "Боевик"], "rating": 8.8, "duration": 148,
        "director": "Кристофер Нолан",
        "actors": "Леонардо ДиКаприо, Джозеф Гордон-Левитт, Эллиот Пейдж",
        "description": "Вор, проникающий в чужие сны, получает задание внедрить идею в подсознание "
                       "богатого наследника. Чем глубже уровень сна, тем выше риск потерять реальность.",
        "moods": ["Захватывающее"], "companions": "solo,couple",
        "platforms": [("Netflix", "subscription"), ("Кинопоиск", "subscription"), ("Apple TV+", "rent")],
    },
    {
        "title": "Зелёная миля", "original_title": "The Green Mile", "year": 1999, "country": "США",
        "genres": ["Драма", "Детектив", "Фантастика"], "rating": 9.1, "duration": 189,
        "director": "Фрэнк Дарабонт",
        "actors": "Том Хэнкс, Майкл Кларк Дункан, Дэвид Морс",
        "description": "Тюремный надзиратель сталкивается с заключённым, наделённым даром исцеления. "
                       "История о доброте, чуде и цене человеческой жестокости.",
        "moods": ["Грустное"], "companions": "solo,couple",
        "platforms": [("Кинопоиск", "subscription"), ("Иви", "subscription")],
    },
    {
        "title": "Паразиты", "original_title": "Gisaengchung", "year": 2019, "country": "Южная Корея",
        "genres": ["Триллер", "Драма", "Комедия"], "rating": 8.5, "duration": 132,
        "director": "Пон Джун Хо",
        "actors": "Сон Кан Хо, Ли Сон Гюн, Чо Ё Джон",
        "description": "Бедная семья постепенно проникает в дом богатых людей. Остроумная и жёсткая "
                       "притча о социальном неравенстве.",
        "moods": ["Захватывающее"], "companions": "solo,couple",
        "platforms": [("Кинопоиск", "subscription"), ("Okko", "rent")],
    },
    {
        "title": "Интерстеллар", "original_title": "Interstellar", "year": 2014, "country": "США",
        "genres": ["Фантастика", "Драма", "Приключения"], "rating": 8.6, "duration": 169,
        "director": "Кристофер Нолан",
        "actors": "Мэттью Макконахи, Энн Хэтэуэй, Джессика Честейн",
        "description": "Группа исследователей отправляется через червоточину в поисках нового дома "
                       "для человечества. Космос, время и отцовская любовь.",
        "moods": ["Захватывающее", "Грустное"], "companions": "solo,couple,family",
        "platforms": [("Netflix", "subscription"), ("Wink", "subscription"), ("Кинопоиск", "purchase")],
    },
    {
        "title": "Шрек", "original_title": "Shrek", "year": 2001, "country": "США",
        "genres": ["Анимация", "Комедия", "Приключения"], "rating": 7.8, "duration": 90,
        "director": "Эндрю Адамсон",
        "actors": "Майк Майерс, Эдди Мёрфи, Кэмерон Диас",
        "description": "Огр Шрек отправляется спасать принцессу, чтобы вернуть себе болото. "
                       "Добрая пародия на сказки для всей семьи.",
        "moods": ["Смешное", "Спокойное"], "companions": "family,solo",
        "platforms": [("Кинопоиск", "free"), ("Иви", "subscription")],
    },
    {
        "title": "Один дома", "original_title": "Home Alone", "year": 1990, "country": "США",
        "genres": ["Комедия", "Приключения"], "rating": 7.6, "duration": 103,
        "director": "Крис Коламбус",
        "actors": "Маколей Калкин, Джо Пеши, Дэниел Стерн",
        "description": "Мальчик остаётся дома один и даёт отпор двум грабителям. Классическая "
                       "новогодняя комедия.",
        "moods": ["Смешное"], "companions": "family",
        "platforms": [("Wink", "subscription"), ("Кинопоиск", "subscription")],
    },
    {
        "title": "Молчание ягнят", "original_title": "The Silence of the Lambs", "year": 1991,
        "country": "США",
        "genres": ["Триллер", "Детектив", "Ужасы"], "rating": 8.2, "duration": 118,
        "director": "Джонатан Демме",
        "actors": "Джоди Фостер, Энтони Хопкинс, Скотт Гленн",
        "description": "Молодой агент ФБР просит помощи у заключённого каннибала, чтобы поймать "
                       "серийного убийцу.",
        "moods": ["Страшно", "Захватывающее"], "companions": "solo",
        "platforms": [("Okko", "subscription"), ("Apple TV+", "rent")],
    },
    {
        "title": "Ла-Ла Ленд", "original_title": "La La Land", "year": 2016, "country": "США",
        "genres": ["Мелодрама", "Драма", "Комедия"], "rating": 8.0, "duration": 128,
        "director": "Дэмьен Шазелл",
        "actors": "Райан Гослинг, Эмма Стоун, Джон Ледженд",
        "description": "Джазмен и начинающая актриса влюбляются в Лос-Анджелесе, но их мечты "
                       "проверяют чувства на прочность.",
        "moods": ["Романтическое", "Грустное"], "companions": "couple",
        "platforms": [("Netflix", "subscription"), ("Иви", "rent")],
    },
    {
        "title": "Как приручить дракона", "original_title": "How to Train Your Dragon", "year": 2010,
        "country": "США",
        "genres": ["Анимация", "Приключения", "Комедия"], "rating": 8.1, "duration": 98,
        "director": "Дин ДеБлуа",
        "actors": "Джей Барушель, Америка Феррера, Джерард Батлер",
        "description": "Юный викинг подружился с драконом и изменил представление своего племени "
                       "о врагах.",
        "moods": ["Спокойное", "Смешное"], "companions": "family",
        "platforms": [("Кинопоиск", "subscription"), ("Wink", "subscription")],
    },
    {
        "title": "Дюна", "original_title": "Dune", "year": 2021, "country": "США",
        "genres": ["Фантастика", "Приключения", "Драма"], "rating": 7.7, "duration": 155,
        "director": "Дени Вильнёв",
        "actors": "Тимоти Шаламе, Ребекка Фергюсон, Зендея",
        "description": "Наследник знатного дома оказывается в центре борьбы за пустынную планету "
                       "Арракис — единственный источник ценного ресурса.",
        "moods": ["Захватывающее"], "companions": "solo,couple",
        "platforms": [("Netflix", "subscription"), ("Кинопоиск", "rent")],
    },
    {
        "title": "Достать ножи", "original_title": "Knives Out", "year": 2019, "country": "США",
        "genres": ["Детектив", "Комедия", "Триллер"], "rating": 7.9, "duration": 130,
        "director": "Райан Джонсон",
        "actors": "Дэниел Крейг, Ана де Армас, Крис Эванс",
        "description": "Частный детектив расследует загадочную смерть главы богатой семьи. "
                       "Современный детектив с блестящим составом.",
        "moods": ["Смешное", "Захватывающее"], "companions": "solo,couple,family",
        "platforms": [("Иви", "subscription"), ("Okko", "subscription")],
    },
    {
        "title": "Социальная сеть", "original_title": "The Social Network", "year": 2010,
        "country": "США",
        "genres": ["Драма", "Детектив"], "rating": 7.7, "duration": 120,
        "director": "Дэвид Финчер",
        "actors": "Джесси Айзенберг, Эндрю Гарфилд, Джастин Тимберлейк",
        "description": "История создания Facebook и судебных споров вокруг него. О дружбе, "
                       "амбициях и цене успеха.",
        "moods": ["Грустное"], "companions": "solo,couple",
        "platforms": [("Netflix", "subscription"), ("Кинопоиск", "subscription")],
    },
    {
        "title": "Побег из Шоушенка", "original_title": "The Shawshank Redemption", "year": 1994,
        "country": "США",
        "genres": ["Драма", "Детектив"], "rating": 9.2, "duration": 142,
        "director": "Фрэнк Дарабонт",
        "actors": "Тим Роббинс, Морган Фриман, Боб Гантон",
        "description": "Банкир Энди Дюфрейн попадает в тюрьму за преступление, которого не совершал. "
                       "История о надежде, дружбе и свободе.",
        "moods": ["Грустное", "Спокойное"], "companions": "solo,couple",
        "platforms": [("Кинопоиск", "subscription"), ("Иви", "rent")],
    },
    {
        "title": "Криминальное чтиво", "original_title": "Pulp Fiction", "year": 1994,
        "country": "США",
        "genres": ["Триллер", "Комедия", "Детектив"], "rating": 8.5, "duration": 154,
        "director": "Квентин Тарантино",
        "actors": "Джон Траволта, Сэмюэл Л. Джексон, Ума Турман",
        "description": "Несколько переплетённых историй о гангстерах, боксёре и ограблении "
                       "закусочной.",
        "moods": ["Захватывающее", "Смешное"], "companions": "solo,couple",
        "platforms": [("Netflix", "subscription"), ("Кинопоиск", "rent")],
    },
    {
        "title": "Форрест Гамп", "original_title": "Forrest Gump", "year": 1994, "country": "США",
        "genres": ["Драма", "Мелодрама", "Комедия"], "rating": 8.8, "duration": 142,
        "director": "Роберт Земекис",
        "actors": "Том Хэнкс, Робин Райт, Гэри Синиз",
        "description": "Простой парень из Алабамы становится свидетелем ключевых событий эпохи "
                       "и не теряет доброты.",
        "moods": ["Спокойное", "Грустное"], "companions": "solo,couple,family",
        "platforms": [("Кинопоиск", "subscription"), ("Wink", "subscription")],
    },
    {
        "title": "Титаник", "original_title": "Titanic", "year": 1997, "country": "США",
        "genres": ["Мелодрама", "Драма", "Триллер"], "rating": 8.4, "duration": 194,
        "director": "Джеймс Кэмерон",
        "actors": "Леонардо ДиКаприо, Кейт Уинслет, Билли Зейн",
        "description": "Любовь на борту гибнущего лайнера. Классическая катастрофа с "
                       "оскароносными спецэффектами.",
        "moods": ["Романтическое", "Грустное"], "companions": "couple",
        "platforms": [("Netflix", "subscription"), ("Okko", "rent")],
    },
    {
        "title": "Властелин колец: Братство кольца",
        "original_title": "The Lord of the Rings: The Fellowship of the Ring",
        "year": 2001, "country": "США",
        "genres": ["Фантастика", "Приключения", "Драма"], "rating": 8.8, "duration": 178,
        "director": "Питер Джексон",
        "actors": "Элайджа Вуд, Иэн Маккеллен, Орландо Блум",
        "description": "Хоббит Фродо получает кольцо и отправляется в опасный путь, чтобы "
                       "уничтожить его.",
        "moods": ["Захватывающее"], "companions": "solo,couple,family",
        "platforms": [("Кинопоиск", "subscription"), ("Иви", "subscription")],
    },
    {
        "title": "Гарри Поттер и философский камень",
        "original_title": "Harry Potter and the Philosopher's Stone",
        "year": 2001, "country": "Великобритания",
        "genres": ["Фантастика", "Приключения"], "rating": 7.6, "duration": 152,
        "director": "Крис Коламбус",
        "actors": "Дэниел Рэдклифф, Эмма Уотсон, Руперт Гринт",
        "description": "Мальчик узнаёт, что он волшебник, и попадает в школу магии Хогвартс.",
        "moods": ["Спокойное", "Захватывающее"], "companions": "family",
        "platforms": [("Кинопоиск", "subscription"), ("Wink", "subscription")],
    },
    {
        "title": "Матрица", "original_title": "The Matrix", "year": 1999, "country": "США",
        "genres": ["Фантастика", "Боевик"], "rating": 8.5, "duration": 136,
        "director": "Лана Вачовски, Лилли Вачовски",
        "actors": "Киану Ривз, Лоуренс Фишборн, Кэрри-Энн Мосс",
        "description": "Хакер Нео узнаёт, что мир — симуляция, и выбирает сражаться за свободу.",
        "moods": ["Захватывающее"], "companions": "solo,couple",
        "platforms": [("Netflix", "subscription"), ("Кинопоиск", "subscription")],
    },
    {
        "title": "Тёмный рыцарь", "original_title": "The Dark Knight", "year": 2008, "country": "США",
        "genres": ["Боевик", "Триллер", "Драма"], "rating": 9.0, "duration": 152,
        "director": "Кристофер Нолан",
        "actors": "Кристиан Бэйл, Хит Леджер, Аарон Экхарт",
        "description": "Бэтмен противостоит Джокеру, который испытывает город на прочность.",
        "moods": ["Захватывающее", "Страшно"], "companions": "solo,couple",
        "platforms": [("Netflix", "subscription"), ("Кинопоиск", "subscription"), ("Okko", "rent")],
    },
]


class Command(BaseCommand):
    help = "Создаёт демонстрационные данные: жанры, настроения, платформы, фильмы и пользователей."

    def handle(self, *args, **options):
        genres = {name: Genre.objects.get_or_create(name=name)[0] for name in GENRES}
        moods = {name: Mood.objects.get_or_create(name=name)[0] for name in MOODS}
        platforms = {}
        for name, desc in PLATFORMS.items():
            platforms[name] = Platform.objects.get_or_create(name=name, defaults={"description": desc})[0]

        created_movies = 0
        for data in MOVIES:
            movie, created = Movie.objects.get_or_create(
                title=data["title"],
                defaults={
                    "original_title": data.get("original_title", ""),
                    "year": data["year"],
                    "country": data["country"],
                    "rating": data["rating"],
                    "duration": data["duration"],
                    "director": data.get("director", ""),
                    "actors": data.get("actors", ""),
                    "description": data.get("description", ""),
                    "companions": data.get("companions", ""),
                },
            )
            poster_file = POSTER_FILES.get(data["title"])
            if poster_file:
                movie.poster_url = f"/static/catalog/posters/{poster_file}"
            movie.trailer_url = (
                "https://www.youtube.com/results?search_query="
                + quote(f"{data['title']} трейлер")
            )
            movie.save(update_fields=["poster_url", "trailer_url"])
            movie.genres.set([genres[g] for g in data.get("genres", [])])
            movie.moods.set([moods[m] for m in data.get("moods", [])])
            for platform_name, access_type in data.get("platforms", []):
                MoviePlatform.objects.get_or_create(
                    movie=movie, platform=platforms[platform_name],
                    access_type=access_type,
                )
            if created:
                created_movies += 1

        # Пользователи: администратор и обычный пользователь
        admin, created = User.objects.get_or_create(
            username="admin@kinokompas.ru",
            defaults={"email": "admin@kinokompas.ru", "is_staff": True, "is_superuser": True},
        )
        if created:
            admin.set_password("admin12345")
            admin.save()
        Profile.objects.get_or_create(user=admin, defaults={"role": Profile.Role.ADMIN})

        user, created = User.objects.get_or_create(
            username="user@kinokompas.ru",
            defaults={"email": "user@kinokompas.ru"},
        )
        if created:
            user.set_password("user12345")
            user.save()
        Profile.objects.get_or_create(user=user, defaults={"role": Profile.Role.USER})

        # Несколько записей пользователя для демонстрации
        some_movies = list(Movie.objects.all()[:4])
        for m in some_movies[:2]:
            ListItem.objects.get_or_create(user=user, movie=m, list_type=ListItem.ListType.WANT)
        if some_movies:
            ListItem.objects.get_or_create(user=user, movie=some_movies[0],
                                           list_type=ListItem.ListType.FAVORITE)
            Review.objects.get_or_create(
                user=user, movie=some_movies[0],
                defaults={"score": 9, "text": "Отличный фильм, рекомендую посмотреть.", "spoiler_free": True},
            )

        self.stdout.write(self.style.SUCCESS(
            f"Готово: добавлено фильмов — {created_movies}, всего фильмов — {Movie.objects.count()}."
        ))
