from app import app, VERSION

def client():
    return app.test_client()

def test_health():
    r = client().get("/health")
    assert r.status_code == 200
    assert r.get_json() == {"status": "ok", "version": VERSION}

def test_seats_only_available():
    ids = [s["id"] for s in client().get("/seats").get_json()["seats"]]
    assert ids == ["A1", "A3", "B1", "B3"]

def test_outlet_off_by_default(monkeypatch):
    monkeypatch.delenv("FEATURE_OUTLET", raising=False)
    seats = client().get("/seats").get_json()["seats"]
    assert all("outlet" not in s for s in seats)

def test_outlet_on(monkeypatch):
    monkeypatch.setenv("FEATURE_OUTLET", "on")
    seats = client().get("/seats").get_json()["seats"]
    assert seats[0] == {"id": "A1", "outlet": True}
