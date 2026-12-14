import os
from flask import Flask, jsonify

app = Flask(__name__)
VERSION = "0.3.0"

SEATS = [
    {"id": "A1", "available": True,  "outlet": True},
    {"id": "A2", "available": False, "outlet": True},
    {"id": "A3", "available": True,  "outlet": False},
    {"id": "B1", "available": True,  "outlet": False},
    {"id": "B2", "available": False, "outlet": True},
    {"id": "B3", "available": True,  "outlet": True},
]

def outlet_on():
    return os.getenv("FEATURE_OUTLET", "off") == "on"

@app.get("/health")
def health():
    return jsonify(status="fail", version=VERSION)

@app.get("/seats")
def seats():
    free = []
    for s in SEATS:
        if s["available"]:
            item = {"id": s["id"]}
            if outlet_on():
                item["outlet"] = s["outlet"]
            free.append(item)
    return jsonify(version=VERSION, seats=free)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
