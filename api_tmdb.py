import requests

# Для демо используем заглушку. При желании зарегистрируйтесь на TMDB и вставьте ключ
TMDB_API_KEY = "demo_mode"  # или ваш реальный ключ
TMDB_BASE_URL = "https://api.themoviedb.org/3"


def search_movie(title):
    """Функция 1: поиск фильма по названию"""
    if TMDB_API_KEY == "demo_mode":
        return [{"title": title, "year": "2023", "rating": 7.5, "overview": f"Демо-результат для '{title}'"}]

    url = f"{TMDB_BASE_URL}/search/movie"
    params = {"api_key": TMDB_API_KEY, "query": title, "language": "ru-RU"}
    response = requests.get(url, params=params)
    data = response.json()
    results = []
    for movie in data.get("results", [])[:5]:
        results.append({
            "title": movie["title"],
            "year": movie["release_date"][:4] if movie["release_date"] else "N/A",
            "rating": round(movie["vote_average"], 1),
            "overview": movie["overview"][:150]
        })
    return results


def popular_movies():
    """Функция 2: популярные фильмы"""
    if TMDB_API_KEY == "demo_mode":
        return [{"title": "Дюна: Часть вторая", "rating": 8.5},
                {"title": "Головоломка 2", "rating": 8.3},
                {"title": "Вонка", "rating": 7.9},
                {"title": "Мастер и Маргарита", "rating": 8.1},
                {"title": "Барби", "rating": 7.8}]

    url = f"{TMDB_BASE_URL}/movie/popular"
    params = {"api_key": TMDB_API_KEY, "language": "ru-RU"}
    response = requests.get(url, params=params)
    data = response.json()
    return [{"title": m["title"], "rating": round(m["vote_average"], 1)} for m in data.get("results", [])[:10]]


def top_rated():
    """Функция 3: топ-10 по оценкам"""
    if TMDB_API_KEY == "demo_mode":
        return [{"title": f"Топ фильм {i}", "rating": round(9.0 - i * 0.2, 1)} for i in range(1, 11)]

    url = f"{TMDB_BASE_URL}/movie/top_rated"
    params = {"api_key": TMDB_API_KEY, "language": "ru-RU"}
    response = requests.get(url, params=params)
    data = response.json()
    return [{"title": m["title"], "rating": round(m["vote_average"], 1)} for m in data.get("results", [])[:10]]