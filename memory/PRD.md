# PlaceQuest - Product Requirements Document

## Original Problem Statement
Build a premium, comprehensive destination guide full-stack web application. The objective is to create the ultimate companion app for exploring any location on Earth (especially optimized for India) including architectural sites, sightseeing spots, malls, and restaurants. The app must include secure user authentication, real-time search, gamified progress tracking, and a sleek, classy UI.

## Architecture

### Tech Stack
- **Frontend**: React 19, React Router v7, Tailwind CSS, Shadcn UI, Framer Motion, Leaflet/React-Leaflet
- **Backend**: FastAPI, Motor (MongoDB), httpx, emergentintegrations
- **Database**: MongoDB
- **Auth**: Emergent-managed Google OAuth
- **AI**: GPT-5.4 via Emergent LLM key (with graceful fallback content)
- **Maps**: Google Places API (falls back to mock data for Indian landmarks)
- **Map Display**: Leaflet + OpenStreetMap tiles

### Design System
- **Typography**: Playfair Display (headings) + Outfit (body)
- **Colors**: Organic & Earthy light mode (#FDFBF7 bg, emerald-800 accent), Luxury Deep Slate dark mode (#0A0A0A bg, #D4AF37 gold accent)
- **Effects**: Crystal Glass glassmorphism, hero gradient overlays

## User Personas
1. **The Traveler**: Wants to discover new destinations and track visits
2. **The Explorer**: Uses the app to plan trips and build a wishlist
3. **The Achiever**: Motivated by gamification (level system, progress bar)

## Core Features Implemented (2026-07-21)

### ✅ Authentication
- Emergent-managed Google OAuth flow with session_id exchange
- HTTP-only session_token cookie (7-day expiry)
- Session verification via `/api/auth/me`
- Logout with cookie clearing

### ✅ Search & Discovery
- Large hero search bar on Home page
- Real-time autocomplete with debounced Places API queries
- Session token management for Google Places billing
- Mock data fallback for Indian landmarks (Taj Mahal, India Gate, Chennai, Gateway of India)

### ✅ Place Details Page
- Hero section with high-quality image, title, rating, address
- About This Place description (Google editorialSummary + AI fallback)
- Interactive Leaflet map with pin location and "Get Directions" button
- "What To Do & Costs" card with itemized AI-generated activities
- FAQ Accordion with 5+ AI-generated questions
- Contact information (phone, website)
- Non-blocking parallel data fetching for smooth UX

### ✅ Gamification & Tracking
- Mark as Visited / Add to Wishlist buttons
- Level system: Novice Explorer → Curious Adventurer → Enthusiastic Wanderer → Seasoned Voyager → Master Traveler
- Progress bar showing next milestone
- Visited/Wishlist counts on dashboard

### ✅ Dashboard
- Welcome header with user avatar
- Progress card with level badge and stats
- Tabs for Visited Places and Wishlist
- Remove functionality for both lists
- Empty states with helpful prompts

## Backend API Endpoints
- `POST /api/auth/session` - Exchange session_id for user session
- `GET /api/auth/me` - Get current user
- `POST /api/auth/logout` - Logout
- `GET /api/places/session-token` - Get new Places API session token
- `GET /api/places/autocomplete` - Autocomplete places search
- `GET /api/places/{place_id}` - Get place details
- `GET /api/places/{place_id}/nearby` - Get nearby attractions
- `GET /api/places/photo/{name}` - Get place photo URL
- `GET /api/places/{place_id}/ai-content` - Generate AI FAQs and activities
- `POST /api/user/visited` - Mark place as visited
- `GET /api/user/visited` - Get visited places
- `DELETE /api/user/visited/{place_id}` - Remove from visited
- `POST /api/user/wishlist` - Add to wishlist
- `GET /api/user/wishlist` - Get wishlist
- `DELETE /api/user/wishlist/{place_id}` - Remove from wishlist
- `GET /api/user/progress` - Get exploration progress

## Database Collections
- `users` - user_id, email, name, picture, created_at
- `user_sessions` - user_id, session_token, expires_at
- `places` - Cached place details from Google Places API
- `visited_places` - user_id, place_id, place_name, place_photo, visited_at
- `wishlist_places` - user_id, place_id, place_name, place_photo, added_at

## Prioritized Backlog

### P0 (Blocking)
- ✅ All P0 items completed for MVP

### P1 (Post-MVP Enhancements)
- Real Google Places API key integration (user needs to provide)
- Nearby places clickable navigation
- User photo uploads for visited places
- Trip planning: multi-place itineraries
- Social sharing of visited places
- Search filters (category, rating, distance)

### P2 (Future Nice-to-Haves)
- Dark mode toggle in header
- Offline PWA support for travelers
- Reviews and personal notes for visited places
- Travel companion suggestions based on visited places
- Achievements/badges system beyond level
- Export travel history as PDF

## Setup Notes
1. Backend `.env` requires:
   - `MONGO_URL`, `DB_NAME` (pre-configured)
   - `EMERGENT_LLM_KEY` (pre-configured)
   - `GOOGLE_MAPS_API_KEY` (user needs to provide - see `/app/GOOGLE_API_SETUP.md`)

## Known Limitations
- Without Google Places API key, only 4 mock Indian landmarks searchable
- AI content generation has graceful fallback if LLM call fails
