"""Tests for Anthropic Claude Sonnet 4.6 Chat integration (SSE streaming, history, multi-turn)."""
import os
import json
import time
import pytest
import requests

BASE_URL = os.environ.get('REACT_APP_BACKEND_URL', 'https://place-quest.preview.emergentagent.com').rstrip('/')
CHAT_STREAM = f"{BASE_URL}/api/chat/stream"
CHAT_HISTORY = f"{BASE_URL}/api/chat/history"


def parse_sse_stream(response, max_seconds=90):
    """Yield (event_name, data_dict) tuples from an SSE response."""
    buffer = ""
    start = time.time()
    for chunk in response.iter_content(chunk_size=None, decode_unicode=True):
        if time.time() - start > max_seconds:
            break
        if not chunk:
            continue
        buffer += chunk if isinstance(chunk, str) else chunk.decode("utf-8", errors="ignore")
        while "\n\n" in buffer:
            raw, buffer = buffer.split("\n\n", 1)
            event_name = "message"
            data_str = ""
            for line in raw.split("\n"):
                if line.startswith("event:"):
                    event_name = line[6:].strip()
                elif line.startswith("data:"):
                    data_str += line[5:].strip()
            if not data_str:
                continue
            try:
                yield event_name, json.loads(data_str)
            except Exception:
                yield event_name, {"_raw": data_str}


def stream_chat(message, session_id=None, max_seconds=90):
    """POST to /api/chat/stream and collect events + concatenated text."""
    r = requests.post(
        CHAT_STREAM,
        json={"message": message, "session_id": session_id},
        stream=True,
        timeout=(10, 90),
    )
    assert r.status_code == 200, f"stream endpoint returned {r.status_code}: {r.text[:300]}"
    ct = r.headers.get("content-type", "")
    assert "text/event-stream" in ct, f"unexpected content-type: {ct}"

    events = []
    text = []
    sid = None
    done = False
    for name, data in parse_sse_stream(r, max_seconds=max_seconds):
        events.append((name, data))
        if name == "session":
            sid = data.get("session_id")
        elif name == "done":
            done = True
            sid = sid or data.get("session_id")
            break
        elif data.get("delta"):
            text.append(data["delta"])
        elif data.get("error"):
            pytest.fail(f"Stream errored: {data['error']}")
    r.close()
    return {"events": events, "text": "".join(text), "session_id": sid, "done": done}


class TestChatStream:
    def test_streaming_basic_and_session(self):
        """SSE returns session event first, deltas, and done event."""
        res = stream_chat("Hello! In one short sentence, say hi.")
        assert res["session_id"], "no session_id received"
        assert res["done"], "no done event received"
        # First event must be 'session'
        assert res["events"][0][0] == "session", f"first event was {res['events'][0][0]}"
        # At least some deltas
        deltas = [e for e in res["events"] if e[1].get("delta")]
        assert len(deltas) > 0, "no delta events streamed"
        assert len(res["text"]) > 0, "empty assistant response"

    def test_claude_model_identity(self):
        """Ask the assistant about its model — Claude should identify itself."""
        res = stream_chat("In one word, which AI model are you? Just say the name.")
        text = res["text"].lower()
        assert "claude" in text, f"model didn't identify as Claude. Response: {res['text']!r}"

    def test_india_rupee_content(self):
        """Response must be India-focused and contain ₹ pricing for a Kerala trip prompt."""
        res = stream_chat("Plan a 3-day Kerala trip with budget estimates.")
        text = res["text"]
        assert "₹" in text or "rupee" in text.lower() or "inr" in text.lower(), \
            f"no rupee/INR reference. Response: {text[:400]!r}"
        assert "kerala" in text.lower(), "response not about Kerala"

    def test_multi_turn_memory(self):
        """Second message with same session_id should show contextual awareness."""
        first = stream_chat("I love mountains and cold weather. Suggest 3 Indian destinations.")
        sid = first["session_id"]
        assert sid, "first turn had no session_id"
        # Extract at least one place name from first response for follow-up check
        time.sleep(1)
        second = stream_chat(
            "Of the places you just mentioned, which is best in December?",
            session_id=sid,
        )
        assert second["session_id"] == sid, "session_id changed across turns"
        text = second["text"].lower()
        # The assistant should reference something contextually (December, mountain, or a place name)
        assert any(k in text for k in ["december", "mountain", "snow", "hill", "cold"]), \
            f"no contextual reference to prior turn. Response: {second['text'][:400]!r}"


class TestChatHistory:
    def test_history_after_stream(self):
        """After a stream call, /chat/history/{sid} returns user+assistant messages in order."""
        res = stream_chat("Give me one quick tip about visiting Jaipur.")
        sid = res["session_id"]
        assert sid
        # small delay to ensure assistant persist finished
        time.sleep(1)
        h = requests.get(f"{CHAT_HISTORY}/{sid}", timeout=15)
        assert h.status_code == 200
        data = h.json()
        assert data["session_id"] == sid
        msgs = data["messages"]
        assert len(msgs) >= 2, f"expected >=2 messages, got {len(msgs)}"
        roles = [m["role"] for m in msgs]
        assert "user" in roles and "assistant" in roles
        # Chronological — timestamps monotonically non-decreasing
        ts = [m["timestamp"] for m in msgs]
        assert ts == sorted(ts), "history not in chronological order"
        # Each has required fields
        for m in msgs:
            assert "role" in m and "content" in m and "timestamp" in m
            assert "_id" not in m, "MongoDB _id leaked"

    def test_history_unknown_session(self):
        r = requests.get(f"{CHAT_HISTORY}/nonexistent_session_xyz", timeout=10)
        assert r.status_code == 200
        assert r.json()["messages"] == []


class TestRegression:
    def test_featured_places(self):
        r = requests.get(f"{BASE_URL}/api/places/featured?limit=5", timeout=10)
        assert r.status_code == 200
        assert len(r.json()["places"]) == 5

    def test_categories(self):
        r = requests.get(f"{BASE_URL}/api/places/categories", timeout=10)
        assert r.status_code == 200
        assert len(r.json()["categories"]) > 0

    def test_place_details_curated(self):
        r = requests.get(
            f"{BASE_URL}/api/places/india_taj_mahal",
            params={"sessionToken": "test"}, timeout=10,
        )
        assert r.status_code == 200
        d = r.json()
        assert d["id"] == "india_taj_mahal"

    def test_autocomplete(self):
        r = requests.get(
            f"{BASE_URL}/api/places/autocomplete",
            params={"q": "taj", "sessionToken": "test"}, timeout=15,
        )
        assert r.status_code == 200
        assert len(r.json()["suggestions"]) > 0
