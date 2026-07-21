"""Tests for curated India places dataset endpoints (iteration 4)."""
import os
import pytest
import requests
from pathlib import Path

def _load_backend_url():
    env_url = os.environ.get("REACT_APP_BACKEND_URL")
    if env_url:
        return env_url
    fe_env = Path("/app/frontend/.env")
    for line in fe_env.read_text().splitlines():
        if line.startswith("REACT_APP_BACKEND_URL="):
            return line.split("=", 1)[1].strip()
    raise RuntimeError("REACT_APP_BACKEND_URL not found")

BASE_URL = _load_backend_url().rstrip("/")
API = f"{BASE_URL}/api"


@pytest.fixture(scope="module")
def s():
    sess = requests.Session()
    sess.headers.update({"Content-Type": "application/json"})
    return sess


# ---------- Browse ----------
def test_browse_returns_all_places(s):
    r = s.get(f"{API}/places/browse", params={"limit": 200}, timeout=15)
    assert r.status_code == 200
    data = r.json()
    places = data.get("places") or data.get("results") or data
    if isinstance(data, dict) and "places" in data:
        places = data["places"]
    assert isinstance(places, list)
    assert len(places) >= 100, f"expected >=100 places, got {len(places)}"
    required = {"id", "name", "city", "state", "category", "rating"}
    missing = [p["id"] for p in places if not required.issubset(p.keys())]
    assert not missing, f"places missing required keys: {missing[:5]}"


# ---------- Categories ----------
def test_categories_diverse(s):
    r = s.get(f"{API}/places/categories", timeout=10)
    assert r.status_code == 200
    cats_data = r.json()
    cats = cats_data.get("categories", cats_data)
    names = {c["name"] if isinstance(c, dict) else c for c in cats}
    expected_any = {"Temple", "Hill Station", "Monument", "Beach", "National Park", "Palace", "Fort", "Lake"}
    hit = expected_any & names
    assert len(hit) >= 6, f"expected diverse categories, matched {hit}"


# ---------- Autocomplete accuracy ----------
@pytest.mark.parametrize("query,expected_substrings,min_hits", [
    ("kerala", ["Munnar", "Alleppey", "Varkala", "Kovalam"], 3),
    ("himachal", ["Shimla", "Manali", "Dharamshala"], 2),
    ("goa", ["Goa"], 1),
    ("temple", ["Temple"], 3),
    ("jaipur", ["Hawa Mahal", "Amber", "City Palace", "Jantar Mantar"], 3),
])
def test_autocomplete(s, query, expected_substrings, min_hits):
    r = s.get(f"{API}/places/autocomplete", params={"q": query, "sessionToken": "test-tok"}, timeout=10)
    assert r.status_code == 200, r.text
    body = r.json()
    preds = body.get("suggestions", [])
    text_blob = " | ".join(
        p.get("placePrediction", {}).get("text", {}).get("text", "") for p in preds
    )
    # Count actual predictions matching any substring
    if len(expected_substrings) == 1:
        sub = expected_substrings[0].lower()
        hits = sum(1 for p in preds if sub in p.get("placePrediction", {}).get("text", {}).get("text", "").lower())
    else:
        hits = sum(1 for sub in expected_substrings if sub.lower() in text_blob.lower())
    assert hits >= min_hits, f"query='{query}' expected >={min_hits} of {expected_substrings}, got predictions: {text_blob[:400]}"


# ---------- Place details accuracy ----------
def test_leh_details_accurate(s):
    r = s.get(f"{API}/places/india_leh_ladakh", params={"sessionToken": "t"}, timeout=10)
    assert r.status_code == 200
    d = r.json()
    name = d.get("displayName", {}).get("text", "")
    desc = d.get("editorialSummary", {}).get("text", "")
    loc = d.get("location", {})
    lat = loc.get("latitude")
    lng = loc.get("longitude")
    assert "Leh" in name and "Ladakh" in name
    assert abs(lat - 34.1526) < 0.01
    assert abs(lng - 77.5771) < 0.01
    assert "3,500" in desc or "3500" in desc
    assert "Tibetan" in desc or "monaster" in desc.lower()


@pytest.mark.parametrize("place_id,expected_state,expected_name_sub", [
    ("india_taj_mahal", "Uttar Pradesh", "Taj Mahal"),
    ("india_golden_temple", "Punjab", "Golden Temple"),
    ("india_hampi", "Karnataka", "Hampi"),
    ("india_konark_sun_temple", "Odisha", "Konark"),
    ("india_ajanta_caves", "Maharashtra", "Ajanta"),
])
def test_place_details(s, place_id, expected_state, expected_name_sub):
    r = s.get(f"{API}/places/{place_id}", params={"sessionToken": "t"}, timeout=10)
    assert r.status_code == 200
    d = r.json()
    name = d.get("displayName", {}).get("text", "")
    addr = d.get("formattedAddress", "")
    assert expected_name_sub.lower() in name.lower()
    assert expected_state in addr, f"{place_id} missing state {expected_state} in addr={addr}"


# ---------- Nearby ----------
def test_nearby_leh(s):
    r = s.get(
        f"{API}/places/india_leh_ladakh/nearby",
        params={"lat": 34.1526, "lng": 77.5771},
        timeout=10,
    )
    assert r.status_code == 200
    d = r.json()
    results = d.get("results") or d.get("nearby") or d
    blob = str(results).lower()
    # Expect at least 2 known Ladakh nearby places
    keywords = ["khardung", "nubra", "pangong", "tso moriri", "hemis", "thiksey"]
    hits = sum(1 for k in keywords if k in blob)
    assert hits >= 2, f"expected Ladakh nearby places, got: {blob[:500]}"


# ---------- Featured ----------
def test_featured(s):
    r = s.get(f"{API}/places/featured", timeout=10)
    assert r.status_code == 200
    d = r.json()
    places = d.get("featured") or d.get("places") or d.get("results") or d
    assert isinstance(places, list) and len(places) >= 6
    for p in places[:5]:
        assert p.get("name") and p.get("city") and p.get("state")
        assert p.get("rating") is not None
        assert p.get("image") or p.get("photo")
