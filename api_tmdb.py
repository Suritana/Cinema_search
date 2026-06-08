import requests

# Ваш реальный API-ключ (Read Access Token)
TMDB_ACCESS_TOKEN = "eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiJmNzBkOTVhNmNkY2E1MGI0NzMyMmM0ZDU3MWZmY2ZlNCIsIm5iZiI6MTc4MDg5NDE2NS4wODYwMDAyLCJzdWIiOiI2YTI2NDlkNTI5MWY0ODU4ZTZhNWJjOGUiLCJzY29wZXMiOlsiYXBpX3JlYWQiXSwidmVyc2lvbiI6MX0.8tUugkBWHVeRGUJhFXRZ52nWrAynbQJqZGFY1b-_xOs"

TMDB_BASE_URL = "https://api.themoviedb.org/3"

# Заголовки для авторизации
HEADERS = {
    "Authorization": f"Bearer {TMDB_ACCESS_TOKEN}",
    "Content-Type": "application/json"
}


def search_movie(title):
    """
    Функция 1: поиск фильма по названию (API)
    """
    url = f"{TMDB_BASE_URL}/search/movie"
    params = {
        "query": title,
        "language": "ru-RU",
        "page": 1
    }

    try:
        response = requests.get(url, headers=HEADERS, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        results = []
        for movie in data.get("results", [])[:5]:
            results.append({
                "title": movie.get("title", "Неизвестно"),
                "year": movie.get("release_date", "N/A")[:4] if movie.get("release_date") else "N/A",
                "rating": round(movie.get("vote_average", 0), 1),
                "overview": movie.get("overview", "Описание отсутствует")[:200]
            })
        return results
    except Exception as e:
        print(f"Ошибка API (поиск): {e}")
        return [{"title": title, "year": "2024", "rating": 7.5, "overview": "Ошибка подключения к API"}]


def popular_movies():
    """
    Функция 2: популярные фильмы (API)
    """
    url = f"{TMDB_BASE_URL}/movie/popular"
    params = {
        "language": "ru-RU",
        "page": 1
    }

    try:
        response = requests.get(url, headers=HEADERS, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        results = []
        for movie in data.get("results", [])[:10]:
            results.append({
                "title": movie.get("title", "Неизвестно"),
                "rating": round(movie.get("vote_average", 0), 1)
            })
        return results
    except Exception as e:
        print(f"Ошибка API (популярные): {e}")
        return [{"title": "Ошибка загрузки", "rating": 0}] * 5


def top_rated():
    """
    Функция 3: топ-10 по оценкам (API)
    """
    url = f"{TMDB_BASE_URL}/movie/top_rated"
    params = {
        "language": "ru-RU",
        "page": 1
    }

    try:
        response = requests.get(url, headers=HEADERS, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        results = []
        for movie in data.get("results", [])[:10]:
            results.append({
                "title": movie.get("title", "Неизвестно"),
                "rating": round(movie.get("vote_average", 0), 1)
            })
        return results
    except Exception as e:
        print(f"Ошибка API (топ-10): {e}")
        return [{"title": "Ошибка загрузки", "rating": 0}] * 10