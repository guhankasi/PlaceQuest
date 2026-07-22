"""Tests for merged Curated + Google Places integration (iteration 5)."""
import os
import pytest
import requests

BASE = os.environ.get("REACT_APP_BACKEND_URL", "https://place-quest.preview.emergentagent.com").rstrip("/")
API = f"{BASE}/api"
STOK = "test_session_1784616648354"


def _get(path, **params):
    params.setdefault("sessionToken", STOK)
    return requests.get(f"{API}{path}", params=params, timeout=30)


def _flatten(sugg):
    """Return list of (place_id, text, curated_bool)."""
    out = []
    for s in sugg:
        p = s.get("placePrediction", {})
        out.append((p.get("place", ""), (p.get("text", {}) or {}).get("text", ""), p.get("curated", False)))
    return out


# ---------- Autocomplete ----------
class TestAutocomplete:
    def test_generic_google_query_starbucks(self):
        r = _get("/places/autocomplete", q="starbucks")
        assert r.status_code == 200, r.text
        rows = _flatten(r.json().get("suggestions", []))
        assert len(rows) > 0, "expected results for starbucks"
        google = [row for row in rows if not row[2]]
        assert google, f"no google-sourced starbucks results: {rows}"
        text_blob = " ".join(t for _, t, _ in google).lower()
        assert "starbucks" in text_blob, f"'starbucks' missing in google results: {text_blob[:300]}"

    def test_chennai_curated_first(self):
        r = _get("/places/autocomplete", q="chennai")
        assert r.status_code == 200
        rows = _flatten(r.json().get("suggestions", []))
        assert len(rows) > 0
        assert rows[0][2] == True, f"first suggestion not curated: {rows[0]}"
        curated_count = sum(1 for _, _, c in rows if c)
        google_count = sum(1 for _, _, c in rows if not c)
        assert curated_count >= 1
        print(f"chennai: curated={curated_count} google={google_count}")

    def test_phoenix_marketcity(self):
        r = _get("/places/autocomplete", q="phoenix marketcity")
        assert r.status_code == 200
        rows = _flatten(r.json().get("suggestions", []))
        assert len(rows) > 0
        blob = " ".join(t for _, t, _ in rows).lower()
        assert "phoenix" in blob, f"names missing phoenix: {blob[:400]}"

    def test_cafe_coffee_day(self):
        r = _get("/places/autocomplete", q="cafe coffee day")
        assert r.status_code == 200
        rows = _flatten(r.json().get("suggestions", []))
        google = [row for row in rows if not row[2]]
        assert google, f"no google results for cafe coffee day: {rows}"


# ---------- Place Details ----------
class TestPlaceDetails:
    def test_curated_still_works(self):
        r = _get("/places/india_taj_mahal")
        assert r.status_code == 200
        j = r.json()
        assert "Taj Mahal" in j.get("displayName", {}).get("text", "")
        assert "Agra" in j.get("formattedAddress", "")

    def test_google_place_details_via_autocomplete(self):
        r = _get("/places/autocomplete", q="mumbai airport")
        rows = _flatten(r.json().get("suggestions", []))
        google = [row for row in rows if not row[2] and row[0]]
        assert google, f"need a google placeId to test, got {rows}"
        pid = google[0][0]
        # Google may return 'places/ChIJ...' resource name — strip prefix if present
        if pid.startswith("places/"):
            pid = pid.split("/", 1)[1]
        d = _get(f"/places/{pid}")
        assert d.status_code == 200, f"details failed: {d.status_code} {d.text[:400]}"
        j = d.json()
        assert j.get("displayName", {}).get("text"), f"no displayName: {j}"
        loc = j.get("location", {})
        assert isinstance(loc.get("latitude"), (int, float)) and isinstance(loc.get("longitude"), (int, float)), f"bad location {loc}"


# ---------- Nearby ----------
class TestNearby:
    def test_nearby_mumbai_merged(self):
        r = requests.get(f"{API}/places/anything/nearby", params={"lat": 19.0760, "lng": 72.8777}, timeout=30)
        assert r.status_code == 200, r.text
        places = r.json().get("places", [])
        assert len(places) > 0
        sources = {p.get("_source") for p in places}
        assert "google" in sources, f"expected google nearby results, sources={sources}"
        g = next(p for p in places if p.get("_source") == "google")
        assert g.get("displayName", {}).get("text"), f"google nearby missing name: {g}"
        print(f"nearby mumbai: {len(places)} places, sources={sources}")


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
