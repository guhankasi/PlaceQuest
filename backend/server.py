from fastapi import FastAPI, APIRouter, HTTPException, Header, Response, Request, Query
from fastapi.responses import StreamingResponse, JSONResponse
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
import httpx
import uuid
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional
from datetime import datetime, timezone, timedelta
from emergentintegrations.llm.chat import LlmChat, UserMessage, TextDelta, StreamDone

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

@api_router.get("/places/autocomplete")
async def autocomplete(
    q: str = Query(min_length=1),
    sessionToken: str = Query(...),
    country: Optional[str] = None
):
    """Autocomplete places search"""
    if not GOOGLE_API_KEY or GOOGLE_API_KEY == 'your_google_api_key_here':
        # Return mock data for India landmarks
        mock_data = [
            {"placePrediction": {"place": "ChIJbU60yXAWrjsR4E9-UejD3_g", "text": {"text": "Taj Mahal, Agra"}}},
            {"placePrediction": {"place": "ChIJjU0idKHrDDkRXmX0VQMx_SU", "text": {"text": "India Gate, New Delhi"}}},
            {"placePrediction": {"place": "ChIJwe1EZjDG5zsRaYxkjY_tpF0", "text": {"text": "Chennai, Tamil Nadu"}}},
            {"placePrediction": {"place": "ChIJlfcOXx1UWjkRLlJU7YYkRcI", "text": {"text": "Gateway of India, Mumbai"}}},
        ]
        filtered = [item for item in mock_data if q.lower() in item["placePrediction"]["text"]["text"].lower()]
        return {"suggestions": filtered[:5]}
    
    try:
        body = {"input": q, "sessionToken": sessionToken}
        if country:
            body["includedRegionCodes"] = [country]
        
        headers = {
            "X-Goog-Api-Key": GOOGLE_API_KEY,
            "X-Goog-FieldMask": "suggestions.placePrediction.place,suggestions.placePrediction.text"
        }
        
        async with httpx.AsyncClient() as client:
            r = await client.post(
                f"{BASE_PLACES_URL}/places:autocomplete",
                json=body,
                headers=headers,
                timeout=20
            )
        
        if r.status_code != 200:
            raise HTTPException(status_code=r.status_code, detail=r.text)
        
        return r.json()
    except Exception as e:
        logger.error(f"Autocomplete error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/places/{place_id}")
async def get_place_details(place_id: str, sessionToken: str):
    """Get place details"""
    if not GOOGLE_API_KEY or GOOGLE_API_KEY == 'your_google_api_key_here':
        # Return mock place data
        return {
            "id": place_id,
            "displayName": {"text": "Taj Mahal"},
            "formattedAddress": "Dharmapuri, Forest Colony, Tajganj, Agra, Uttar Pradesh 282001, India",
            "location": {"latitude": 27.1751, "longitude": 78.0421},
            "rating": 4.6,
            "userRatingCount": 125000,
            "photos": [{"name": "places/mock/photo1"}],
            "websiteUri": "https://example.com",
            "internationalPhoneNumber": "+91 1234567890",
            "editorialSummary": {"text": "Iconic white marble mausoleum built by Mughal emperor Shah Jahan in memory of his wife Mumtaz Mahal."}
        }
    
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
async def get_nearby_places(place_id: str, lat: float, lng: float, radius: int = 3000):
    """Get nearby attractions"""
    if not GOOGLE_API_KEY or GOOGLE_API_KEY == 'your_google_api_key_here':
        return {"places": []}
    
    try:
        body = {
            "locationRestriction": {
                "circle": {
                    "center": {"latitude": lat, "longitude": lng},
                    "radius": radius
                }
            },
            "includedTypes": ["tourist_attraction", "museum", "park", "restaurant"]
        }
        headers = {
            "X-Goog-Api-Key": GOOGLE_API_KEY,
            "X-Goog-FieldMask": "places.id,places.displayName,places.formattedAddress,places.location,places.rating,places.photos"
        }
        
        async with httpx.AsyncClient() as client:
            r = await client.post(
                f"{BASE_PLACES_URL}/places:searchNearby",
                json=body,
                headers=headers,
                timeout=20
            )
        
        if r.status_code != 200:
            raise HTTPException(status_code=r.status_code, detail=r.text)
        
        return r.json()
    except Exception as e:
        logger.error(f"Nearby places error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/places/photo/{name:path}")
async def get_photo(name: str, maxWidthPx: int = 1200):
    """Get place photo URL"""
    if not GOOGLE_API_KEY or GOOGLE_API_KEY == 'your_google_api_key_here':
        return {"photoUrl": "https://images.pexels.com/photos/16497359/pexels-photo-16497359.jpeg?auto=compress&cs=tinysrgb&dpr=2&h=650&w=940"}
    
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
    except Exception as e:
        logger.error(f"Photo error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# ===================== AI CONTENT GENERATION =====================

@api_router.get("/places/{place_id}/ai-content")
async def generate_ai_content(place_id: str, place_name: str):
    """Generate FAQs and activities using GPT-5.2"""
    try:
        chat = LlmChat(
            api_key=EMERGENT_LLM_KEY,
            session_id=f"place_{place_id}",
            system_message="You are a travel guide expert. Generate helpful, accurate information about tourist destinations."
        ).with_model("openai", "gpt-5.4")
        
        prompt = f"""For the destination '{place_name}', generate:

1. A brief engaging description (2-3 sentences) highlighting what makes this place special.

2. Top 5 FAQs that visitors commonly ask, formatted as:
Q: [question]
A: [concise answer]

3. What to do and estimated costs (5 activities), formatted as:
- Activity name | Cost estimate

Keep it concise, practical, and visitor-focused."""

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
