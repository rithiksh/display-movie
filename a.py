from flask import Flask, render_template, jsonify
import json
import random

app = Flask(__name__)

def load_movies():
    try:
        with open("movie.json", "r", encoding="utf-8") as f:
            data = json.load(f)
            if not isinstance(data, list):
                return []
            for movie in data:
                if not isinstance(movie, dict):
                    continue
                movie.setdefault("title", "Unknown")
                movie.setdefault("image", "default.png")
            return data
    except (FileNotFoundError, json.JSONDecodeError):
        return []

@app.route('/')
def dashboard():
    movies = load_movies()[:5]
    return render_template("dashboard.html", movies=movies)

@app.route('/recomander')
def index():
    return render_template("index.html")

@app.route('/recomandeation')
def recomandation():
    movies = load_movies()
    if not movies:
        return jsonify({"error": "No movies found"})
    select_movies = random.choice(movies)
    return jsonify(select_movies)

if __name__ == '__main__':
    app.run(debug=True, port=8000)