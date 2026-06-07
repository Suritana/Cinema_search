from flask import Flask, request, render_template, jsonify
from api_tmdb import search_movie, popular_movies, top_rated
from scraper import get_now_showing
from logger import log_action

app = Flask(__name__)

def get_user_id():
    """Получаем уникальный ID пользователя (по IP)"""
    return request.remote_addr

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/search")
def api_search():
    user_id = get_user_id()
    title = request.args.get("title", "")
    if not title:
        return jsonify([])
    results = search_movie(title)
    log_action(user_id, f"поиск фильма: {title}", str(results))
    return jsonify(results)

@app.route("/api/popular")
def api_popular():
    user_id = get_user_id()
    results = popular_movies()
    log_action(user_id, "запрос популярных фильмов", str(results[:5]))
    return jsonify(results)

@app.route("/api/toprated")
def api_toprated():
    user_id = get_user_id()
    results = top_rated()
    log_action(user_id, "запрос топ-10 фильмов", str(results[:5]))
    return jsonify(results)

@app.route("/api/nowshowing")
def api_nowshowing():
    user_id = get_user_id()
    results = get_now_showing()
    log_action(user_id, "запрос 'сейчас в кино' (скрапинг)", str(results))
    return jsonify(results)

if __name__ == "__main__":
    print("🎬 Кинопоиск Лайт запущен!")
    print("Откройте в браузере: http://127.0.0.1:5000")
    app.run(debug=True)