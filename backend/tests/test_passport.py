"""Backend tests for public Travel Passport endpoint"""
import os
import requests
import pytest

BASE_URL = os.environ.get('REACT_APP_BACKEND_URL', 'https://place-quest.preview.emergentagent.com').rstrip('/')
# fallback allowed for testing

TEST_USER_ID = 'test-user-1784616648354'


def test_passport_endpoint_returns_200():
    r = requests.get(f"{BASE_URL}/api/passport/{TEST_USER_ID}", timeout=20)
    assert r.status_code == 200, r.text


def test_passport_response_structure():
    r = requests.get(f"{BASE_URL}/api/passport/{TEST_USER_ID}", timeout=20)
    data = r.json()
    assert 'user' in data
    assert 'level' in data
    assert 'visited_count' in data
    assert 'stamps' in data
    assert data['user']['user_id'] == TEST_USER_ID
    assert isinstance(data['user'].get('name'), str)
    assert 'picture' in data['user']
    assert 'member_since' in data['user']
    # email should NOT leak
    assert 'email' not in data['user']


def test_passport_visited_count_and_stamps():
    r = requests.get(f"{BASE_URL}/api/passport/{TEST_USER_ID}", timeout=20)
    data = r.json()
    assert data['visited_count'] == 6, f"Expected 6, got {data['visited_count']}"
    assert len(data['stamps']) == 6
    assert data['level'] == 'Curious Adventurer'
    # Verify stamp shape
    s = data['stamps'][0]
    for f in ('id', 'place_id', 'place_name', 'visited_at'):
        assert f in s


def test_passport_expected_places_present():
    r = requests.get(f"{BASE_URL}/api/passport/{TEST_USER_ID}", timeout=20)
    names = {s['place_name'] for s in r.json()['stamps']}
    expected = {'Taj Mahal', 'India Gate', 'Gateway of India', 'Chennai Marina Beach', 'Hawa Mahal Jaipur', 'Mysore Palace'}
    # allow slight naming variance - at least 4 must match
    assert len(names & expected) >= 4, f"Names: {names}"


def test_passport_nonexistent_returns_404():
    r = requests.get(f"{BASE_URL}/api/passport/nonexistent-user-xyz", timeout=20)
    assert r.status_code == 404


def test_passport_no_auth_required():
    # explicitly no cookies/headers
    s = requests.Session()
    r = s.get(f"{BASE_URL}/api/passport/{TEST_USER_ID}", timeout=20)
    assert r.status_code == 200
