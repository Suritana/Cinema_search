from bs4 import BeautifulSoup

def get_now_showing():
    """
    Функция 4: парсинг 'сейчас в кино'
    """
    # Демо-данные (можно заменить на реальный скрапинг)
    html_demo = """
    <html>
        <body>
            <div class="movie">🎬 Барби - Зал 1: 18:00, 21:00</div>
            <div class="movie">🎬 Оппенгеймер - Зал 2: 19:00, 22:30</div>
            <div class="movie">🎬 Головоломка 2 - Зал 3: 15:00, 17:30</div>
            <div class="movie">🎬 Дюна 2 - IMAX: 20:00, 23:00</div>
        </body>
    </html>
    """
    soup = BeautifulSoup(html_demo, "html.parser")
    movies = soup.find_all("div", class_="movie")
    return [movie.text.strip() for movie in movies]

# Реальный скрапинг (пример - раскомментируйте при наличии подходящего сайта):
# def get_now_showing_real():
#     import requests
#     url = "https://www.kinopoisk.ru/afisha/"
#     headers = {"User-Agent": "Mozilla/5.0"}
#     response = requests.get(url, headers=headers)
#     soup = BeautifulSoup(response.text, "html.parser")
#     # адаптируйте под структуру сайта
#     items = soup.find_all(...)
#     return [...]