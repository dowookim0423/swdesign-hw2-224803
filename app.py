import os
from flask import Flask, jsonify

app = Flask(__name__)
VERSION = "0.1.0"

SEATS = [
    {"id": "A1", "available": True},
    {"id": "A2", "available": False},
    {"id": "A3", "available": True},
    {"id": "B1", "available": True},
    {"id": "B2", "available": False},
    {"id": "B3", "available": True},
]

@app.get("/health")
def health():
    return jsonify(status="ok", version=VERSION)

@app.get("/seats")
def seats():
    free = [{"id": s["id"]} for s in SEATS if s["available"]]
    return jsonify(version=VERSION, seats=free)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
