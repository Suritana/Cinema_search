# scraper.py (реальная версия)
import requests
from bs4 import BeautifulSoup


def get_now_showing():
    """Парсинг реальных сеансов с сайта (пример)"""

    # Пример для сайта kinopoisk.ru (адаптируйте под любой сайт)
    url = "https://www.kinopoisk.ru/afisha/"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")

        # Здесь нужно найти селекторы под конкретный сайт
        # Пример для демонстрации:
        movies = soup.find_all("div", class_="movie-title")[:5]
        result = [movie.text.strip() for movie in movies]

        return result if result else ["Сеансы временно недоступны"]

    except Exception as e:
        # Если скрапинг не удался, возвращаем демо-данные
        return [
            "Барби - 18:00, 21:00",
            "Оппенгеймер - 19:00, 22:30",
            "Головоломка 2 - 15:00, 17:30"
        ]