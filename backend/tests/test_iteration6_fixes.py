"""Tests for iteration 6 fixes: photo fallback, nearby dedup+exclusions, curated cap raised."""
import os
import requests

BASE = os.environ.get("REACT_APP_BACKEND_URL", "").rstrip("/")
API = f"{BASE}/api"
STOK = "test_session_1784616648354"


def _get(path, **params):
    params.setdefault("sessionToken", STOK)
    return requests.get(f"{API}{path}", params=params, timeout=30)


# --- FIX 2: Nearby dedup + exclude lodging/tour_operator/travel_agency ---
class TestNearbyFixes:
    def test_nearby_excludes_current_place_id(self):
        r = _get("/places/india_taj_mahal/nearby", lat=27.1751, lng=78.0421)
        assert r.status_code == 200, r.text
        places = r.json().get("places", [])
        ids = [p.get("id") for p in places]
        assert "india_taj_mahal" not in ids, f"Taj Mahal appears in its own nearby list: {ids[:10]}"

    def test_nearby_no_duplicate_ids(self):
        r = _get("/places/india_taj_mahal/nearby", lat=27.1751, lng=78.0421)
        assert r.status_code == 200
        ids = [p.get("id") for p in r.json().get("places", [])]
        assert len(ids) == len(set(ids)), f"duplicates found in nearby: {ids}"

    def test_nearby_excludes_lodging_types(self):
        # Mumbai coords - many hotels/tours nearby
        r = requests.get(f"{API}/places/anything/nearby", params={"lat": 19.076, "lng": 72.877}, timeout=30)
        assert r.status_code == 200
        excluded = {"Lodging", "Tour Operator", "Travel Agency"}
        for p in r.json().get("places", []):
            ptype = p.get("_primary_type", "")
            assert ptype not in excluded, f"place with excluded type surfaced: {p.get('displayName')} type={ptype}"


# --- FIX 3: curated cap raised to 8 -> Kerala should surface many places ---
class TestKeralaAutocomplete:
    def test_kerala_returns_multiple_curated(self):
        r = _get("/places/autocomplete", q="kerala")
        assert r.status_code == 200
        suggestions = r.json().get("suggestions", [])
        curated_names = []
        for s in suggestions:
            p = s.get("placePrediction", {})
            if p.get("curated"):
                curated_names.append((p.get("text", {}) or {}).get("text", ""))
        assert len(curated_names) >= 6, f"expected >=6 curated Kerala places, got {len(curated_names)}: {curated_names}"
        blob = " ".join(curated_names).lower()
        # Kerala-specific keywords - check that multiple appear
        keywords = ["munnar", "alleppey", "varkala", "kovalam", "athirapally", "wayanad", "periyar", "thekkady", "padmanabhaswamy", "kerala"]
        hits = [k for k in keywords if k in blob]
        assert len(hits) >= 4, f"expected >=4 Kerala keywords in curated results, got {hits}: {curated_names}"
        print(f"Kerala curated matches: {curated_names}")


# --- FIX 1: photo endpoint returns 404 instead of Taj fallback when no google key/place has no photo ---
class TestPhotoFallback:
    def test_photo_invalid_google_returns_404(self):
        # Nonexistent google photo name should NOT return a random landmark URL
        r = requests.get(f"{API}/places/photo/places/INVALID_PLACE_ID/photos/FAKEPHOTO",
                         params={"maxWidthPx": 1200}, timeout=20)
        # Must not be 200 with a fallback URL
        if r.status_code == 200:
            body = r.json()
            url = body.get("photoUrl", "")
            assert "taj" not in url.lower() and "pexels" not in url.lower(), \
                f"photo endpoint returned Taj/pexels fallback: {url}"
        else:
            assert r.status_code >= 400, f"unexpected code {r.status_code} - should not return 200 with fallback"

    def test_photo_curated_taj_still_works(self):
        r = requests.get(f"{API}/places/photo/india_curated/india_taj_mahal", timeout=20)
        assert r.status_code == 200, r.text
        url = r.json().get("photoUrl", "")
        assert url, "curated Taj photo URL missing"
        print(f"Curated Taj photo: {url}")


if __name__ == "__main__":
    import pytest
    pytest.main([__file__, "-v", "--tb=short"])
