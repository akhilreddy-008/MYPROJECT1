
from flask import Flask, render_template, request, jsonify
import os, math

app = Flask(__name__)

PLACES = [
    {"name":"Nova Study Cafe","rating":4.7,"lat":17.3851,"lng":78.4867,"type":"cafe","price":"medium","open_now":True,"address":"Banjara Hills, Hyderabad","description":"Quiet interiors, fast Wi‑Fi, ideal for focus.","image":"https://images.unsplash.com/photo-1501339847302-ac426a4a7cbb?auto=format&fit=crop&w=1200&q=80"},
    {"name":"Orbit Library Hub","rating":4.8,"lat":17.3860,"lng":78.4875,"type":"library","price":"low","open_now":True,"address":"Panjagutta, Hyderabad","description":"Silent reading zones and long-hour access.","image":"https://images.unsplash.com/photo-1521587760476-6c12a4b040da?auto=format&fit=crop&w=1200&q=80"},
    {"name":"Skyline Rooftop Dine","rating":4.6,"lat":17.3920,"lng":78.4900,"type":"restaurant","price":"high","open_now":True,"address":"Jubilee Hills, Hyderabad","description":"Romantic skyline views and premium dining.","image":"https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?auto=format&fit=crop&w=1200&q=80"},
    {"name":"Pulse Quick Bites","rating":4.2,"lat":17.3870,"lng":78.4880,"type":"restaurant","price":"low","open_now":True,"address":"Ameerpet, Hyderabad","description":"Fast service and good for quick stops.","image":"https://images.unsplash.com/photo-1504674900247-0877df9cc836?auto=format&fit=crop&w=1200&q=80"},
    {"name":"Zen Green Park","rating":4.5,"lat":17.3845,"lng":78.4852,"type":"park","price":"low","open_now":True,"address":"KBR Side, Hyderabad","description":"Peaceful walking tracks and green space.","image":"https://images.unsplash.com/photo-1506744038136-46273834b3fb?auto=format&fit=crop&w=1200&q=80"},
    {"name":"Pixel Work Lounge","rating":4.4,"lat":17.3890,"lng":78.4912,"type":"workspace","price":"medium","open_now":True,"address":"Madhapur, Hyderabad","description":"Coworking-style environment for productive work.","image":"https://images.unsplash.com/photo-1497366754035-f200968a6e72?auto=format&fit=crop&w=1200&q=80"}
]

MOOD_MAP = {
    "study":["library","cafe","workspace"],
    "date":["restaurant","cafe","park"],
    "quick_bite":["restaurant","cafe"],
    "relax":["park","cafe"],
    "work":["workspace","library","cafe"],
    "family":["park","restaurant"]
}

def haversine(lat1, lon1, lat2, lon2):
    r = 6371
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2) ** 2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2) ** 2
    return round(r * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a)), 2)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/recommend", methods=["POST"])
def recommend():
    data = request.get_json(force=True)
    lat = float(data.get("lat", 17.3850))
    lng = float(data.get("lng", 78.4867))
    mood = data.get("mood", "study")
    matched = MOOD_MAP.get(mood, [])
    out = []
    for p in PLACES:
        dist = haversine(lat, lng, p["lat"], p["lng"])
        score = p["rating"] * 2 + max(0, 10 - dist) + (5 if p["type"] in matched else 0)
        item = dict(p)
        item["distance_km"] = dist
        item["score"] = round(score, 2)
        item["maps_url"] = f"https://www.google.com/maps/search/?api=1&query={p['lat']},{p['lng']}"
        out.append(item)
    out.sort(key=lambda x: x["score"], reverse=True)
    return jsonify({"results": out[:6], "mood": mood})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
