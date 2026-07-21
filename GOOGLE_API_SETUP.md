# Google Places API Key Setup Guide

## How to Get Your Google Places API Key

### Step 1: Go to Google Cloud Console
Visit: https://console.cloud.google.com/

### Step 2: Create a New Project (or select existing)
1. Click on the project dropdown at the top
2. Click "New Project"
3. Name it (e.g., "PlaceQuest")
4. Click "Create"

### Step 3: Enable Places API (New)
1. Go to "APIs & Services" > "Library"
2. Search for "Places API (New)"
3. Click on it and click "Enable"

### Step 4: Enable Billing
Google requires billing to be enabled (they provide free credits):
1. Go to "Billing" in the left menu
2. Link a billing account
3. Note: First $200/month is free

### Step 5: Create API Key
1. Go to "APIs & Services" > "Credentials"
2. Click "Create Credentials" > "API Key"
3. Copy the API key

### Step 6: Restrict the API Key (Recommended)
1. Click on the key you just created
2. Under "API restrictions", select "Restrict key"
3. Check only "Places API (New)"
4. Under "Application restrictions", choose "HTTP referrers"
5. Add your domain: `place-quest.preview.emergentagent.com`
6. Save

### Step 7: Add Key to Your App
1. Open `/app/backend/.env`
2. Replace `your_google_api_key_here` with your actual API key
3. Restart the backend: `sudo supervisorctl restart backend`

## Current Status
✅ The app is running with mock data for Indian landmarks (Taj Mahal, India Gate, etc.)
⚠️ To enable real-time global place search, add your Google API key

## Mock Places Available (Without API Key)
- Taj Mahal, Agra
- India Gate, New Delhi
- Chennai, Tamil Nadu
- Gateway of India, Mumbai

These will work for testing the app functionality!
