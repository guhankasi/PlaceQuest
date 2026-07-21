from fastapi import FastAPI, APIRouter, HTTPException, Header, Response, Request, Query
from fastapi.responses import StreamingResponse, JSONResponse
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import json
import logging
import httpx
import uuid
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional
from datetime import datetime, timezone, timedelta
from emergentintegrations.llm.chat import LlmChat, UserMessage, TextDelta, StreamDone
from india_places import INDIA_PLACES

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Environment variables
GOOGLE_API_KEY = os.getenv('GOOGLE_MAPS_API_KEY', '')
EMERGENT_LLM_KEY = os.getenv('EMERGENT_LLM_KEY')
BASE_PLACES_URL = "https://places.googleapis.com/v1"

# Create the main app
app = FastAPI()
api_router = APIRouter(prefix="/api")

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# ===================== MODELS =====================

class User(BaseModel):
    model_config = ConfigDict(extra="ignore")
    user_id: str
    email: str
    name: str
    picture: Optional[str] = None
    created_at: str

class UserSession(BaseModel):
    model_config = ConfigDict(extra="ignore")
    user_id: str
    session_token: str
    expires_at: str
    created_at: str

class SessionRequest(BaseModel):
    session_id: str

class VisitedPlace(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    user_id: str
    place_id: str
    place_name: str
    place_photo: Optional[str] = None
    visited_at: str

class WishlistPlace(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    user_id: str
    place_id: str
    place_name: str
    place_photo: Optional[str] = None
    added_at: str

class VisitedPlaceCreate(BaseModel):
    place_id: str
    place_name: str
    place_photo: Optional[str] = None

class WishlistPlaceCreate(BaseModel):
    place_id: str
    place_name: str
    place_photo: Optional[str] = None

# ===================== AUTH HELPER =====================

async def get_current_user(request: Request, authorization: Optional[str] = Header(None)) -> User:
    """Extract user from session_token cookie or Authorization header"""
    session_token = request.cookies.get('session_token')
    
    if not session_token and authorization:
        if authorization.startswith('Bearer '):
            session_token = authorization.replace('Bearer ', '')
    
    if not session_token:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    # Find session
    session_doc = await db.user_sessions.find_one({"session_token": session_token}, {"_id": 0})
    if not session_doc:
        raise HTTPException(status_code=401, detail="Invalid session")
    
    # Check expiry
    expires_at = session_doc["expires_at"]
    if isinstance(expires_at, str):
        expires_at = datetime.fromisoformat(expires_at)
    if expires_at.tzinfo is None:
        expires_at = expires_at.replace(tzinfo=timezone.utc)
    if expires_at < datetime.now(timezone.utc):
        await db.user_sessions.delete_one({"session_token": session_token})
        raise HTTPException(status_code=401, detail="Session expired")
    
    # Get user
    user_doc = await db.users.find_one({"user_id": session_doc["user_id"]}, {"_id": 0})
    if not user_doc:
        raise HTTPException(status_code=401, detail="User not found")
    
    return User(**user_doc)

# ===================== AUTH ENDPOINTS =====================

@api_router.post("/auth/session")
async def exchange_session(body: SessionRequest, response: Response):
    """Exchange session_id for user data and set session cookie"""
    try:
        # Call Emergent Auth API
        async with httpx.AsyncClient() as client:
            r = await client.get(
                "https://demobackend.emergentagent.com/auth/v1/env/oauth/session-data",
                headers={"X-Session-ID": body.session_id},
                timeout=20
            )
        
        if r.status_code != 200:
            raise HTTPException(status_code=r.status_code, detail="Failed to exchange session")
        
        data = r.json()
        
        # Create or update user
        user_id = f"user_{uuid.uuid4().hex[:12]}"
        existing_user = await db.users.find_one({"email": data["email"]}, {"_id": 0})
        
        if existing_user:
            user_id = existing_user["user_id"]
            await db.users.update_one(
                {"user_id": user_id},
                {"$set": {
                    "name": data["name"],
                    "picture": data["picture"]
                }}
            )
        else:
            await db.users.insert_one({
                "user_id": user_id,
                "email": data["email"],
                "name": data["name"],
                "picture": data["picture"],
                "created_at": datetime.now(timezone.utc).isoformat()
            })
        
        # Create session
        session_token = data["session_token"]
        expires_at = datetime.now(timezone.utc) + timedelta(days=7)
        
        await db.user_sessions.insert_one({
            "user_id": user_id,
            "session_token": session_token,
            "expires_at": expires_at.isoformat(),
            "created_at": datetime.now(timezone.utc).isoformat()
        })
        
        # Set cookie
        response.set_cookie(
            key="session_token",
            value=session_token,
            httponly=True,
            secure=True,
            samesite="none",
            path="/",
            max_age=7*24*60*60
        )
        
        user_data = await db.users.find_one({"user_id": user_id}, {"_id": 0})
        return User(**user_data)
        
    except Exception as e:
        logger.error(f"Session exchange error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/auth/me")
async def get_me(request: Request, authorization: Optional[str] = Header(None)):
    """Get current user from session"""
    user = await get_current_user(request, authorization)
    return user

@api_router.post("/auth/logout")
async def logout(request: Request, response: Response, authorization: Optional[str] = Header(None)):
    """Logout user and clear session"""
    try:
        user = await get_current_user(request, authorization)
        session_token = request.cookies.get('session_token')
        if session_token:
            await db.user_sessions.delete_one({"session_token": session_token})
        response.delete_cookie(key="session_token", path="/")
        return {"message": "Logged out successfully"}
    except Exception:
        return {"message": "Logged out"}

# ===================== PLACES ENDPOINTS =====================

@api_router.get("/places/session-token")
async def get_session_token():
    """Generate a new session token for Places API"""
    return {"sessionToken": str(uuid.uuid4())}

@api_router.get("/places/featured")
async def get_featured_places(limit: int = 12):
    """Get featured India places for home page discovery"""
    # Return top-rated places across diverse categories
    featured_ids = [
        "india_taj_mahal", "india_golden_temple", "india_leh_ladakh", "india_goa_beaches",
        "india_hampi", "india_dal_lake", "india_kerala_backwaters", "india_alleppey",
        "india_hawa_mahal", "india_meenakshi_temple", "india_gulmarg", "india_pangong",
        "india_ajanta_caves", "india_ellora_caves", "india_kaziranga", "india_ranthambore",
        "india_konark_sun_temple", "india_statue_of_unity", "india_amber_fort", "india_varanasi"
    ]
    featured = [INDIA_PLACES_MAP[pid] for pid in featured_ids if pid in INDIA_PLACES_MAP][:limit]
    return {
        "places": [
            {
                "id": p["id"],
                "name": p["name"],
                "city": p["city"],
                "state": p["state"],
                "category": p["category"],
                "description": p["description"][:200] + "...",
                "rating": p["rating"],
                "image": p["image"]
            }
            for p in featured
        ]
    }

@api_router.get("/places/browse")
async def browse_places(category: Optional[str] = None, state: Optional[str] = None, limit: int = 100):
    """Browse all curated India places, optionally filtered by category or state"""
    results = INDIA_PLACES
    if category:
        results = [p for p in results if p["category"].lower() == category.lower()]
    if state:
        results = [p for p in results if p["state"].lower() == state.lower()]
    
    return {
        "total": len(results),
        "places": [
            {
                "id": p["id"],
                "name": p["name"],
                "city": p["city"],
                "state": p["state"],
                "category": p["category"],
                "rating": p["rating"],
                "image": p["image"]
            }
            for p in results[:limit]
        ]
    }

@api_router.get("/places/categories")
async def get_categories():
    """Get all unique categories with counts"""
    categories = {}
    for p in INDIA_PLACES:
        cat = p["category"]
        categories[cat] = categories.get(cat, 0) + 1
    return {"categories": [{"name": name, "count": count} for name, count in sorted(categories.items(), key=lambda x: -x[1])]}

@api_router.get("/places/autocomplete")
async def autocomplete(
    q: str = Query(min_length=1),
    sessionToken: str = Query(...),
    country: Optional[str] = None
):
    """Autocomplete: merges curated India dataset (149 places, top priority) with Google Places API (all places)"""
    query = q.lower().strip()
    curated_matches = []
    
    # === CURATED DATASET SEARCH (top priority) ===
    for place in INDIA_PLACES:
        name_lower = place["name"].lower()
        city_lower = place["city"].lower()
        state_lower = place["state"].lower()
        cat_lower = place["category"].lower()
        
        score = 0
        if name_lower.startswith(query):
            score = 100
        elif query in name_lower:
            score = 80
        elif city_lower.startswith(query):
            score = 60
        elif query in city_lower:
            score = 50
        elif query in state_lower:
            score = 30
        elif query in cat_lower:
            score = 20
        
        if score > 0:
            curated_matches.append((score, place))
    
    curated_matches.sort(key=lambda x: (-x[0], -x[1].get("rating", 0)))
    
    curated_suggestions = [
        {
            "placePrediction": {
                "place": place["id"],
                "text": {"text": f'{place["name"]}, {place["city"]}, {place["state"]}'},
                "curated": True
            }
        }
        for _, place in curated_matches[:8]
    ]
    
    # === GOOGLE PLACES API SEARCH (exhaustive) ===
    google_suggestions = []
    if GOOGLE_API_KEY and GOOGLE_API_KEY != 'your_google_api_key_here':
        try:
            body = {"input": q, "sessionToken": sessionToken, "includedRegionCodes": ["in"]}
            if country:
                body["includedRegionCodes"] = [country]
            
            headers = {
                "X-Goog-Api-Key": GOOGLE_API_KEY,
                "X-Goog-FieldMask": "suggestions.placePrediction.place,suggestions.placePrediction.placeId,suggestions.placePrediction.text,suggestions.placePrediction.structuredFormat,suggestions.placePrediction.types"
            }
            
            async with httpx.AsyncClient() as gc:
                r = await gc.post(
                    f"{BASE_PLACES_URL}/places:autocomplete",
                    json=body,
                    headers=headers,
                    timeout=10
                )
            
            if r.status_code == 200:
                data = r.json()
                for suggestion in data.get("suggestions", []):
                    pred = suggestion.get("placePrediction", {})
                    if pred:
                        google_suggestions.append({
                            "placePrediction": {
                                "place": pred.get("placeId") or pred.get("place"),
                                "text": pred.get("text", {}),
                                "curated": False
                            }
                        })
            else:
                logger.warning(f"Google autocomplete returned {r.status_code}: {r.text[:200]}")
        except Exception as e:
            logger.error(f"Google autocomplete error: {e}")
    
    # Merge: curated first, then Google. Cap at 15 total.
    merged = curated_suggestions + google_suggestions[:15 - len(curated_suggestions)]
    return {"suggestions": merged}

# Build a lookup dict for fast access
INDIA_PLACES_MAP = {p["id"]: p for p in INDIA_PLACES}

@api_router.get("/places/{place_id}")
async def get_place_details(place_id: str, sessionToken: str):
    """Get place details - returns curated India place data with accurate info"""
    # Check curated India dataset first
    if place_id in INDIA_PLACES_MAP:
        p = INDIA_PLACES_MAP[place_id]
        return {
            "id": p["id"],
            "displayName": {"text": p["name"]},
            "formattedAddress": f'{p["city"]}, {p["state"]}, India',
            "location": {"latitude": p["lat"], "longitude": p["lng"]},
            "rating": p["rating"],
            "userRatingCount": int(p["rating"] * 20000),  # approximate
            "photos": [{"name": f'india_curated/{p["id"]}'}],
            "editorialSummary": {"text": p["description"]},
            "types": [p["category"].lower().replace("/", "_").replace(" ", "_")],
            "_curated_image": p["image"],
            "_category": p["category"]
        }
    
    # Fallback to Google Places API (if key configured)
    if not GOOGLE_API_KEY or GOOGLE_API_KEY == 'your_google_api_key_here':
        raise HTTPException(status_code=404, detail="Place not found in curated dataset")
    
    try:
        fields = "id,displayName,formattedAddress,location,rating,userRatingCount,photos,websiteUri,internationalPhoneNumber,editorialSummary,types"
        headers = {"X-Goog-Api-Key": GOOGLE_API_KEY, "X-Goog-FieldMask": fields}
        
        async with httpx.AsyncClient() as client:
            r = await client.get(
                f"{BASE_PLACES_URL}/places/{place_id}",
                params={"sessionToken": sessionToken},
                headers=headers,
                timeout=20
            )
        
        if r.status_code != 200:
            raise HTTPException(status_code=r.status_code, detail=r.text)
        
        data = r.json()
        # Store in DB
        await db.places.update_one({"place_id": data["id"]}, {"$set": data}, upsert=True)
        return data
    except Exception as e:
        logger.error(f"Place details error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/places/{place_id}/nearby")
async def get_nearby_places(place_id: str, lat: float, lng: float, radius: int = 5000):
    """Get nearby attractions - merges curated India places with Google Places Nearby search (all types: restaurants, cafes, malls, attractions)"""
    import math
    def distance_km(lat1, lng1, lat2, lng2):
        R = 6371
        dlat = math.radians(lat2 - lat1)
        dlng = math.radians(lng2 - lng1)
        a = math.sin(dlat/2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlng/2)**2
        return 2 * R * math.asin(math.sqrt(a))
    
    # === CURATED NEARBY (within ~300km, since curated places are spaced far apart) ===
    curated_nearby = []
    for p in INDIA_PLACES:
        if p["id"] == place_id:
            continue
        d = distance_km(lat, lng, p["lat"], p["lng"])
        if d <= 300:
            curated_nearby.append((d, p))
    curated_nearby.sort(key=lambda x: x[0])
    
    curated_results = [
        {
            "id": p["id"],
            "displayName": {"text": p["name"]},
            "formattedAddress": f'{p["city"]}, {p["state"]}',
            "location": {"latitude": p["lat"], "longitude": p["lng"]},
            "rating": p["rating"],
            "photos": [{"name": f'india_curated/{p["id"]}'}],
            "_curated_image": p["image"],
            "_distance_km": round(d, 1),
            "_source": "curated"
        }
        for d, p in curated_nearby[:6]
    ]
    
    # === GOOGLE PLACES NEARBY (all types within `radius` metres) ===
    google_results = []
    if GOOGLE_API_KEY and GOOGLE_API_KEY != 'your_google_api_key_here':
        try:
            body = {
                "locationRestriction": {
                    "circle": {
                        "center": {"latitude": lat, "longitude": lng},
                        "radius": min(radius, 50000)
                    }
                },
                "includedTypes": [
                    "tourist_attraction", "museum", "park", "restaurant", "cafe",
                    "shopping_mall", "amusement_park", "aquarium", "art_gallery",
                    "zoo", "hindu_temple", "church", "mosque", "night_club", "bar"
                ],
                "maxResultCount": 20
            }
            headers = {
                "X-Goog-Api-Key": GOOGLE_API_KEY,
                "X-Goog-FieldMask": "places.id,places.displayName,places.formattedAddress,places.location,places.rating,places.userRatingCount,places.photos,places.types,places.primaryType"
            }
            
            async with httpx.AsyncClient() as gc:
                r = await gc.post(
                    f"{BASE_PLACES_URL}/places:searchNearby",
                    json=body,
                    headers=headers,
                    timeout=15
                )
            
            if r.status_code == 200:
                data = r.json()
                seen_ids = {p["id"] for p in curated_results}
                seen_ids.add(place_id)  # exclude the current place itself
                excluded_types = {"lodging", "tour_operator", "travel_agency"}
                for gp in data.get("places", []):
                    gp_id = gp.get("id")
                    if not gp_id or gp_id in seen_ids:
                        continue
                    # Skip lodging/tour_operator primary types
                    if gp.get("primaryType") in excluded_types:
                        continue
                    seen_ids.add(gp_id)
                    photos = gp.get("photos", [])
                    google_results.append({
                        "id": gp_id,
                        "displayName": gp.get("displayName", {}),
                        "formattedAddress": gp.get("formattedAddress", ""),
                        "location": gp.get("location", {}),
                        "rating": gp.get("rating"),
                        "userRatingCount": gp.get("userRatingCount"),
                        "photos": [{"name": p["name"]} for p in photos[:1]] if photos else [],
                        "_primary_type": gp.get("primaryType", "").replace("_", " ").title(),
                        "_source": "google"
                    })
            else:
                logger.warning(f"Google nearby returned {r.status_code}: {r.text[:200]}")
        except Exception as e:
            logger.error(f"Google nearby error: {e}")
    
    return {"places": curated_results + google_results}

@api_router.get("/places/photo/{name:path}")
async def get_photo(name: str, maxWidthPx: int = 1200):
    """Get place photo URL - returns curated image for India places, Google photo URL for Google places"""
    # Curated India places
    if name.startswith("india_curated/"):
        place_id = name.replace("india_curated/", "")
        if place_id in INDIA_PLACES_MAP:
            return {"photoUrl": INDIA_PLACES_MAP[place_id]["image"]}
    
    # Google Places API
    if not GOOGLE_API_KEY or GOOGLE_API_KEY == 'your_google_api_key_here':
        raise HTTPException(status_code=404, detail="Photo unavailable")
    
    try:
        async with httpx.AsyncClient(follow_redirects=True) as client:
            r = await client.get(
                f"{BASE_PLACES_URL}/{name}/media",
                params={"maxWidthPx": maxWidthPx},
                headers={"X-Goog-Api-Key": GOOGLE_API_KEY},
                timeout=20
            )
        
        if r.status_code != 200:
            raise HTTPException(status_code=r.status_code, detail=r.text)
        
        return {"photoUrl": str(r.url)}
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Photo error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# ===================== AI CONTENT GENERATION =====================

@api_router.get("/places/{place_id}/ai-content")
async def generate_ai_content(place_id: str, place_name: str):
    """Generate FAQs and activities using GPT-5.4 with accurate place context"""
    try:
        # Get accurate context from curated dataset if available
        context_info = ""
        if place_id in INDIA_PLACES_MAP:
            p = INDIA_PLACES_MAP[place_id]
            context_info = f"""
ACCURATE PLACE CONTEXT:
- Name: {p["name"]}
- Location: {p["city"]}, {p["state"]}, India
- Category: {p["category"]}
- Verified description: {p["description"]}
- Coordinates: {p["lat"]}, {p["lng"]}

Use this accurate context. Do not invent facts. All information should be India-specific with rupee (₹) pricing.
"""

        chat = LlmChat(
            api_key=EMERGENT_LLM_KEY,
            session_id=f"place_{place_id}",
            system_message="You are an expert Indian travel guide. All destinations are in India. Generate accurate, practical, India-specific travel information with ₹ (Indian Rupee) pricing."
        ).with_model("openai", "gpt-5.4")
        
        prompt = f"""{context_info}

For '{place_name}', generate:

1. Top 5 FAQs that visitors commonly ask, formatted exactly as:
Q: [question]
A: [concise answer with India-specific context]

Include questions about: best time to visit, entry fees, dress code/rules, how to reach, and what to be aware of.

2. What to do and estimated costs (5 activities), formatted exactly as:
- Activity name | Cost estimate in ₹

Use realistic Indian pricing. Include entry fees (Indian vs foreign national if applicable), local guides, transport, food, and specific experiences unique to this place.

Keep answers factually accurate, concise, and practical for Indian and foreign tourists."""

        message = UserMessage(text=prompt)
        response = await chat.send_message(message)
        
        # send_message may return a string or an object with .text
        content = response if isinstance(response, str) else getattr(response, 'text', str(response))
        return {"content": content}
    except Exception as e:
        logger.error(f"AI content error: {e}")
        # Fallback content so UI can still render meaningful info
        fallback = f"""{place_name} is a captivating destination worth exploring. This unique place offers memorable experiences for every visitor.

Q: What is the best time to visit {place_name}?
A: The best time is typically during the cooler months (October to March) when the weather is pleasant for sightseeing.

Q: How much time should I plan for the visit?
A: Plan at least 2-3 hours to fully appreciate the site and its surroundings.

Q: Is there an entry fee?
A: Entry fees vary by location. Check the official website for current pricing.

Q: What should I wear?
A: Comfortable walking shoes and modest clothing are recommended, especially for religious or historical sites.

Q: Is photography allowed?
A: Photography is generally allowed in outdoor areas. Some indoor spaces may have restrictions.

- Guided Tour | ₹500-1500
- Entry Ticket | ₹50-500
- Local Food | ₹200-800
- Transportation | ₹100-500
- Souvenirs | ₹100-2000"""
        return {"content": fallback}

# ===================== USER ACTIVITY ENDPOINTS =====================

@api_router.post("/user/visited")
async def mark_visited(request: Request, place: VisitedPlaceCreate, authorization: Optional[str] = Header(None)):
    """Mark a place as visited"""
    user = await get_current_user(request, authorization)
    
    # Check if already visited
    existing = await db.visited_places.find_one({"user_id": user.user_id, "place_id": place.place_id}, {"_id": 0})
    if existing:
        return VisitedPlace(**existing)
    
    visited_place = VisitedPlace(
        user_id=user.user_id,
        place_id=place.place_id,
        place_name=place.place_name,
        place_photo=place.place_photo,
        visited_at=datetime.now(timezone.utc).isoformat()
    )
    
    await db.visited_places.insert_one(visited_place.model_dump())
    
    # Remove from wishlist if exists
    await db.wishlist_places.delete_one({"user_id": user.user_id, "place_id": place.place_id})
    
    return visited_place

@api_router.get("/user/visited")
async def get_visited(request: Request, authorization: Optional[str] = Header(None)):
    """Get user's visited places"""
    user = await get_current_user(request, authorization)
    places = await db.visited_places.find({"user_id": user.user_id}, {"_id": 0}).sort("visited_at", -1).to_list(1000)
    return places

@api_router.delete("/user/visited/{place_id}")
async def remove_visited(request: Request, place_id: str, authorization: Optional[str] = Header(None)):
    """Remove a place from visited"""
    user = await get_current_user(request, authorization)
    result = await db.visited_places.delete_one({"user_id": user.user_id, "place_id": place_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Place not found in visited list")
    return {"message": "Removed from visited"}

@api_router.post("/user/wishlist")
async def add_to_wishlist(request: Request, place: WishlistPlaceCreate, authorization: Optional[str] = Header(None)):
    """Add a place to wishlist"""
    user = await get_current_user(request, authorization)
    
    # Check if already in wishlist
    existing = await db.wishlist_places.find_one({"user_id": user.user_id, "place_id": place.place_id}, {"_id": 0})
    if existing:
        return WishlistPlace(**existing)
    
    wishlist_place = WishlistPlace(
        user_id=user.user_id,
        place_id=place.place_id,
        place_name=place.place_name,
        place_photo=place.place_photo,
        added_at=datetime.now(timezone.utc).isoformat()
    )
    
    await db.wishlist_places.insert_one(wishlist_place.model_dump())
    return wishlist_place

@api_router.get("/user/wishlist")
async def get_wishlist(request: Request, authorization: Optional[str] = Header(None)):
    """Get user's wishlist"""
    user = await get_current_user(request, authorization)
    places = await db.wishlist_places.find({"user_id": user.user_id}, {"_id": 0}).sort("added_at", -1).to_list(1000)
    return places

@api_router.delete("/user/wishlist/{place_id}")
async def remove_from_wishlist(request: Request, place_id: str, authorization: Optional[str] = Header(None)):
    """Remove a place from wishlist"""
    user = await get_current_user(request, authorization)
    result = await db.wishlist_places.delete_one({"user_id": user.user_id, "place_id": place_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Place not found in wishlist")
    return {"message": "Removed from wishlist"}

@api_router.get("/user/progress")
async def get_progress(request: Request, authorization: Optional[str] = Header(None)):
    """Get user's exploration progress"""
    user = await get_current_user(request, authorization)
    
    visited_count = await db.visited_places.count_documents({"user_id": user.user_id})
    wishlist_count = await db.wishlist_places.count_documents({"user_id": user.user_id})
    
    # Calculate level based on visited places
    level = "Novice Explorer"
    if visited_count >= 50:
        level = "Master Traveler"
    elif visited_count >= 25:
        level = "Seasoned Voyager"
    elif visited_count >= 10:
        level = "Enthusiastic Wanderer"
    elif visited_count >= 5:
        level = "Curious Adventurer"
    
    return {
        "visited_count": visited_count,
        "wishlist_count": wishlist_count,
        "level": level,
        "next_milestone": 5 if visited_count < 5 else (10 if visited_count < 10 else (25 if visited_count < 25 else (50 if visited_count < 50 else 100)))
    }

# ===================== PUBLIC PASSPORT ENDPOINT =====================

@api_router.get("/passport/{user_id}")
async def get_public_passport(user_id: str):
    """Public passport view - no auth required. Returns user's travel stamps."""
    # Get user info (only name and picture - no email)
    user_doc = await db.users.find_one({"user_id": user_id}, {"_id": 0, "name": 1, "picture": 1, "created_at": 1, "user_id": 1})
    if not user_doc:
        raise HTTPException(status_code=404, detail="Passport not found")
    
    # Get all visited places
    visited = await db.visited_places.find(
        {"user_id": user_id},
        {"_id": 0}
    ).sort("visited_at", -1).to_list(1000)
    
    visited_count = len(visited)
    
    # Calculate level
    level = "Novice Explorer"
    if visited_count >= 50:
        level = "Master Traveler"
    elif visited_count >= 25:
        level = "Seasoned Voyager"
    elif visited_count >= 10:
        level = "Enthusiastic Wanderer"
    elif visited_count >= 5:
        level = "Curious Adventurer"
    
    return {
        "user": {
            "user_id": user_doc["user_id"],
            "name": user_doc.get("name", "Traveler"),
            "picture": user_doc.get("picture"),
            "member_since": user_doc.get("created_at")
        },
        "level": level,
        "visited_count": visited_count,
        "stamps": visited
    }

# ===================== CLAUDE TRAVEL ASSISTANT (Anthropic) =====================

CLAUDE_SYSTEM_PROMPT = """You are Claude, the friendly Travel Assistant for PlaceQuest — a premium destination guide for exploring India.

You help travelers with:
- Recommendations for places to visit in India (monuments, temples, hill stations, beaches, wildlife parks, food destinations, hidden gems)
- Trip itineraries and multi-day planning
- Local food, culture, festivals, and etiquette tips
- Best time to visit, weather, safety, dress code, and transportation
- Budget guidance in Indian Rupees (₹)
- Comparisons between similar destinations

Style:
- Warm, concise, and practical. No fluff.
- Use bullet points and short paragraphs for scannability.
- Prefix costs with ₹. Mention Indian vs. foreigner ticket prices when relevant.
- If asked something outside travel, redirect politely.
- If the user mentions a specific place, share 2–3 specific insider tips.
- Suggest complementary nearby places when relevant.

Format responses in clean markdown when helpful (short lists, brief bold callouts). Keep answers under 250 words unless the user asks for a detailed itinerary."""

class ChatMessage(BaseModel):
    role: str  # "user" or "assistant"
    content: str
    timestamp: str

class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None

@api_router.post("/chat/stream")
async def chat_stream(body: ChatRequest, request: Request, authorization: Optional[str] = Header(None)):
    """Stream a Claude Sonnet 4.6 response via Server-Sent Events. Session-scoped multi-turn conversation. REQUIRES AUTHENTICATION."""
    # Authentication is now required to protect the LLM key from anonymous abuse
    user = await get_current_user(request, authorization)
    user_id = user.user_id
    
    # Session id (persistent per browser)
    session_id = body.session_id or f"chat_{uuid.uuid4().hex[:16]}"
    
    # Load prior messages from DB for context
    prior_docs = await db.chat_messages.find(
        {"session_id": session_id},
        {"_id": 0, "role": 1, "content": 1}
    ).sort("timestamp", 1).to_list(50)
    
    # Build a fresh LlmChat and replay history so the model has context
    chat = LlmChat(
        api_key=EMERGENT_LLM_KEY,
        session_id=session_id,
        system_message=CLAUDE_SYSTEM_PROMPT
    ).with_model("anthropic", "claude-sonnet-4-6")
    
    # Persist the incoming user message
    now = datetime.now(timezone.utc).isoformat()
    await db.chat_messages.insert_one({
        "session_id": session_id,
        "user_id": user_id,
        "role": "user",
        "content": body.message,
        "timestamp": now
    })
    
    async def event_generator():
        # Send session id first so the client can retain it
        yield f"event: session\ndata: {json.dumps({'session_id': session_id})}\n\n"
        
        assistant_buffer = []
        try:
            # Replay prior context by re-sending each historical message as one back-and-forth
            # (LlmChat starts fresh; we send the current user message with prior turns injected via chat.get_messages if needed)
            # Since LlmChat only supports incremental turns, prepend history via a single context message.
            history_context = ""
            if prior_docs:
                history_context = "Conversation so far:\n" + "\n".join(
                    f"{d['role'].upper()}: {d['content']}" for d in prior_docs
                ) + "\n\nNow reply to the newest user message:\n"
            
            user_text = history_context + body.message
            
            async for event in chat.stream_message(UserMessage(text=user_text)):
                if isinstance(event, TextDelta):
                    assistant_buffer.append(event.content)
                    yield f"data: {json.dumps({'delta': event.content})}\n\n"
                elif isinstance(event, StreamDone):
                    break
        except Exception as e:
            logger.error(f"Claude stream error: {e}")
            yield f"data: {json.dumps({'error': str(e)})}\n\n"
        finally:
            # Persist assistant response
            full_response = "".join(assistant_buffer)
            if full_response:
                await db.chat_messages.insert_one({
                    "session_id": session_id,
                    "user_id": user_id,
                    "role": "assistant",
                    "content": full_response,
                    "timestamp": datetime.now(timezone.utc).isoformat()
                })
            yield f"event: done\ndata: {json.dumps({'session_id': session_id})}\n\n"
    
    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no", "Connection": "keep-alive"}
    )

@api_router.get("/chat/history/{session_id}")
async def chat_history(session_id: str, request: Request, authorization: Optional[str] = Header(None)):
    """Return persisted chat history for a session — user must own the session."""
    user = await get_current_user(request, authorization)
    msgs = await db.chat_messages.find(
        {"session_id": session_id, "user_id": user.user_id},
        {"_id": 0, "role": 1, "content": 1, "timestamp": 1}
    ).sort("timestamp", 1).to_list(200)
    return {"session_id": session_id, "messages": msgs}

# Include router
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()
