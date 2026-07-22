"""Iteration 8: verify chat endpoints require authentication."""
import os
import json
import pytest
import requests

BASE_URL = os.environ.get('REACT_APP_BACKEND_URL', 'https://place-quest.preview.emergentagent.com').rstrip('/')
SESSION_TOKEN = os.environ.get('TEST_SESSION_TOKEN', 'test_session_1784616648354')
USER_ID = os.environ.get('TEST_USER_ID', 'test-user-1784616648354')

AUTH_HEADERS = {'Authorization': f'Bearer {SESSION_TOKEN}'}


# ---- Chat stream auth gate ----
class TestChatStreamAuth:
    def test_stream_no_auth_returns_401(self):
        r = requests.post(f"{BASE_URL}/api/chat/stream",
                          json={"message": "hi", "session_id": None}, timeout=15)
        assert r.status_code == 401

    def test_stream_invalid_token_returns_401(self):
        r = requests.post(f"{BASE_URL}/api/chat/stream",
                          json={"message": "hi", "session_id": None},
                          headers={'Authorization': 'Bearer invalid_token_xyz'}, timeout=15)
        assert r.status_code == 401

    def test_stream_valid_auth_streams_sse(self):
        session_id = f"itest_{os.urandom(4).hex()}"
        with requests.post(
            f"{BASE_URL}/api/chat/stream",
            json={"message": "Say hello in 3 words", "session_id": session_id},
            headers=AUTH_HEADERS, stream=True, timeout=60,
        ) as r:
            assert r.status_code == 200
            ct = r.headers.get('content-type', '')
            assert 'text/event-stream' in ct
            got_session = False
            got_delta = False
            got_done = False
            buf = ''
            for chunk in r.iter_content(chunk_size=None, decode_unicode=True):
                if not chunk:
                    continue
                buf += chunk
                # Split by SSE event boundary
                while '\n\n' in buf:
                    evt, buf = buf.split('\n\n', 1)
                    event_name = 'message'
                    data_str = ''
                    for line in evt.split('\n'):
                        if line.startswith('event:'):
                            event_name = line[6:].strip()
                        elif line.startswith('data:'):
                            data_str += line[5:].strip()
                    if not data_str:
                        continue
                    try:
                        payload = json.loads(data_str)
                    except Exception:
                        continue
                    if event_name == 'session' and 'session_id' in payload:
                        got_session = True
                    elif event_name == 'done':
                        got_done = True
                        break
                    elif 'delta' in payload and payload['delta']:
                        got_delta = True
                if got_done:
                    break
            assert got_session, "did not receive session event"
            assert got_delta, "did not receive any delta chunks"
            assert got_done, "did not receive done event"
        # Return session id for later tests
        TestChatStreamAuth.created_session_id = session_id


# ---- Chat history auth gate ----
class TestChatHistoryAuth:
    def test_history_no_auth_returns_401(self):
        r = requests.get(f"{BASE_URL}/api/chat/history/anysession", timeout=15)
        assert r.status_code == 401

    def test_history_valid_auth_returns_own_messages(self):
        # Use the session created in stream test if available, else create quick one
        session_id = getattr(TestChatStreamAuth, 'created_session_id', None)
        if not session_id:
            pytest.skip("stream test did not run first")
        r = requests.get(f"{BASE_URL}/api/chat/history/{session_id}", headers=AUTH_HEADERS, timeout=15)
        assert r.status_code == 200
        data = r.json()
        assert data['session_id'] == session_id
        assert isinstance(data['messages'], list)
        # We sent 1 user message and got 1 assistant response -> at least 2
        assert len(data['messages']) >= 2
        roles = [m['role'] for m in data['messages']]
        assert 'user' in roles and 'assistant' in roles

    def test_history_other_session_returns_empty_for_this_user(self):
        # A random session ID not owned by this user
        r = requests.get(f"{BASE_URL}/api/chat/history/not-my-session-xyz-999",
                         headers=AUTH_HEADERS, timeout=15)
        assert r.status_code == 200
        data = r.json()
        assert data['messages'] == []


# ---- Verify user_id persisted in DB (no 'anon') ----
class TestChatMessagePersistence:
    def test_messages_have_authenticated_user_id(self):
        session_id = getattr(TestChatStreamAuth, 'created_session_id', None)
        if not session_id:
            pytest.skip("stream test did not run first")
        # Directly check via mongo
        from motor.motor_asyncio import AsyncIOMotorClient
        from dotenv import load_dotenv
        import asyncio
        load_dotenv('/app/backend/.env')

        async def check():
            c = AsyncIOMotorClient(os.environ['MONGO_URL'])
            db = c[os.environ['DB_NAME']]
            docs = await db.chat_messages.find({"session_id": session_id}, {"_id": 0}).to_list(50)
            return docs
        docs = asyncio.get_event_loop().run_until_complete(check()) if False else asyncio.run(check())
        assert len(docs) >= 2
        for d in docs:
            assert d.get('user_id') == USER_ID, f"expected user_id={USER_ID}, got {d.get('user_id')}"


# ---- Regression tests ----
class TestRegression:
    def test_featured_places(self):
        r = requests.get(f"{BASE_URL}/api/places/featured?limit=12", timeout=15)
        assert r.status_code == 200
        assert len(r.json()['places']) > 0

    def test_place_details_curated(self):
        r = requests.get(f"{BASE_URL}/api/places/india_taj_mahal", params={'sessionToken': 'abc'}, timeout=15)
        assert r.status_code == 200
        assert r.json()['displayName']['text'].lower().startswith('taj')

    def test_autocomplete_merges(self):
        r = requests.get(f"{BASE_URL}/api/places/autocomplete",
                         params={'q': 'goa', 'sessionToken': 'abc'}, timeout=15)
        assert r.status_code == 200
        sugs = r.json()['suggestions']
        assert len(sugs) > 0

    def test_nearby(self):
        r = requests.get(f"{BASE_URL}/api/places/india_taj_mahal/nearby",
                         params={'lat': 27.1751, 'lng': 78.0421, 'radius': 5000}, timeout=20)
        assert r.status_code == 200
        assert 'places' in r.json()

    def test_auth_me_with_token(self):
        r = requests.get(f"{BASE_URL}/api/auth/me", headers=AUTH_HEADERS, timeout=15)
        assert r.status_code == 200
        assert r.json()['user_id'] == USER_ID
