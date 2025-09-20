from flask import Flask, render_template
import json
import os

app = Flask(__name__)

POINTS_FILE = "points.json"

def load_points():
    if os.path.exists(POINTS_FILE):
        with open(POINTS_FILE, "r") as f:
            return json.load(f)
    return {}

@app.route("/")
def index():
    points = load_points()
    # Rendezés pontszám alapján (csökkenő)
    sorted_points = sorted(points.items(), key=lambda x: x[1], reverse=True)
    return render_template("leaderboard.html", leaderboard=sorted_points)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)