import os
import requests
import time
from dotenv import load_dotenv

load_dotenv()

NEWS_API_KEY = os.getenv("NEWS_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# ============================================
# FIX 1: NewsAPI India (Using Search instead of Country Filter)
# ============================================
print("\n[TEST 1] Testing NewsAPI (India Search)...")
# We use /everything instead of /top-headlines for better results in India
news_url = "https://newsapi.org/v2/everything"
params = {
    "q": "India", 
    "language": "en",
    "sortBy": "publishedAt",
    "pageSize": 3,
    "apiKey": NEWS_API_KEY
}

try:
    response = requests.get(news_url, params=params)
    data = response.json()
    if data.get("status") == "ok" and data.get("totalResults", 0) > 0:
        print(f"✅ NewsAPI India Success! Found {data['totalResults']} articles.")
        print(f"Sample: {data['articles'][0]['title']}")
    else:
        print(f"❌ NewsAPI India search failed: {data.get('message', 'No articles found')}")
except Exception as e:
    print(f"❌ NewsAPI Exception: {e}")

# ============================================
# FIX 2: Gemini 2.0 Flash (Using Experimental name)
# ============================================
print("\n[TEST 2] Testing Gemini 2.0 Flash...")

# Try the experimental name if the standard one has a '0' limit for you
MODEL_NAME = "gemini-2.0-flash-lite" 
gemini_url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL_NAME}:generateContent"

payload = {
    "contents": [{"parts": [{"text": "Say 'System Online' if you can hear me."}]}]
}

try:
    # Add a small sleep to avoid instant rate limiting if you just ran the script
    time.sleep(2) 
    
    response = requests.post(
        gemini_url,
        params={"key": GEMINI_API_KEY},
        json=payload,
        headers={"Content-Type": "application/json"}
    )
    
    if response.status_code == 200:
        answer = response.json()['candidates'][0]['content']['parts'][0]['text']
        print(f"✅ GEMINI 2.0 WORKS!")
        print(f"Response: {answer.strip()}")
    elif response.status_code == 429:
        print("⚠️ Rate Limit Hit (429). The free tier is busy. Wait 10 seconds and try again.")
    else:
        print(f"❌ Gemini Error {response.status_code}: {response.text}")

except Exception as e:
    print(f"❌ Gemini Exception: {e}")