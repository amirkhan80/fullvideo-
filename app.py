from flask import Flask, render_template, jsonify, request, redirect, url_for
import json, os
import os
print("Running from:", os.getcwd())
print("Templates exist:", os.path.exists('templates'))

app = Flask(__name__)

# ── Video data (apne videos yahan add karo) ──────────────────────────────────
VIDEOS = [
    {
        "id": 1,
        "title": "Bollywood Superhit Songs 2024",
        "category": "Music",
        "thumbnail": "https://picsum.photos/seed/vid1/640/360",
        "duration": "45:32",
        "views": "2.4M",
        "rating": 4.8,
        "description": "Latest Bollywood hits collection"
    },
    {
        "id": 2,
        "title": "Action Movie Full HD",
        "category": "Movies",
        "thumbnail": "https://picsum.photos/seed/vid2/640/360",
        "duration": "2:15:00",
        "views": "1.8M",
        "rating": 4.6,
        "description": "Blockbuster action film full movie"
    },
    {
        "id": 3,
        "title": "Comedy Web Series Ep 1-10",
        "category": "Series",
        "thumbnail": "https://picsum.photos/seed/vid3/640/360",
        "duration": "3:40:00",
        "views": "3.1M",
        "rating": 4.9,
        "description": "Hilarious comedy web series"
    },
    {
        "id": 4,
        "title": "Cricket World Cup Highlights",
        "category": "Sports",
        "thumbnail": "https://picsum.photos/seed/vid4/640/360",
        "duration": "1:20:15",
        "views": "5.2M",
        "rating": 4.7,
        "description": "Best moments from the tournament"
    },
    {
        "id": 5,
        "title": "Romantic Drama Full Movie",
        "category": "Movies",
        "thumbnail": "https://picsum.photos/seed/vid5/640/360",
        "duration": "2:05:44",
        "views": "900K",
        "rating": 4.5,
        "description": "A beautiful love story"
    },
    {
        "id": 6,
        "title": "Dance Performance Viral",
        "category": "Entertainment",
        "thumbnail": "https://picsum.photos/seed/vid6/640/360",
        "duration": "12:30",
        "views": "7.3M",
        "rating": 4.9,
        "description": "Mind-blowing dance moves"
    },
    {
        "id": 7,
        "title": "Thriller Web Series Complete",
        "category": "Series",
        "thumbnail": "https://picsum.photos/seed/vid7/640/360",
        "duration": "4:55:00",
        "views": "1.2M",
        "rating": 4.7,
        "description": "Edge-of-your-seat thriller"
    },
    {
        "id": 8,
        "title": "Stand-Up Comedy Special",
        "category": "Comedy",
        "thumbnail": "https://picsum.photos/seed/vid8/640/360",
        "duration": "55:10",
        "views": "4.0M",
        "rating": 4.8,
        "description": "Laugh-out-loud comedy show"
    },
]

@app.route("/")
def index():
    return render_template("index.html", videos=VIDEOS)

@app.route("/subscribe/<int:video_id>")
def subscribe(video_id):
    video = next((v for v in VIDEOS if v["id"] == video_id), None)
    return render_template("subscribe.html", video=video)

@app.route("/payment-success")
def payment_success():
    return render_template("success.html")

if __name__ == "__main__":
    app.run(debug=True, port=5000)
