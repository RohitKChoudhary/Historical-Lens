"""
Test what YOUR backend is actually returning
This checks if images are in your database/API responses
"""

import requests

print("=" * 60)
print("TESTING YOUR BACKEND API")
print("=" * 60)

# Test your local backend
url = "http://localhost:8000/api/feed"

try:
    response = requests.get(url, timeout=50)
    
    if response.status_code == 200:
        data = response.json()
        categories = data.get("categories", {})
        
        found_images = 0
        missing_images = 0
        
        for category, articles in categories.items():
            if articles:
                print(f"\n📁 Category: {category.upper()}")
                
                for i, article in enumerate(articles[:2], 1):  # Check first 2 per category
                    title = article.get('title', 'N/A')[:50]
                    image = article.get('image') or article.get('image_url') or article.get('urlToImage')
                    
                    print(f"  {i}. {title}...")
                    
                    if image:
                        print(f"     ✅ IMAGE: {image[:60]}...")
                        found_images += 1
                    else:
                        print(f"     ❌ NO IMAGE")
                        missing_images += 1
        
        print("\n" + "=" * 60)
        print(f"RESULTS:")
        print(f"  ✅ Articles WITH images: {found_images}")
        print(f"  ❌ Articles WITHOUT images: {missing_images}")
        print("=" * 60)
        
        if found_images == 0:
            print("\n⚠️  NO IMAGES FOUND IN BACKEND RESPONSE")
            print("\nPossible reasons:")
            print("1. Backend is not storing 'image' field from NewsAPI")
            print("2. NewsAPI is not returning images")
            print("3. Database column doesn't exist yet")
            
            print("\n💡 SOLUTION:")
            print("1. Check if NewsAPI is working (internet connection)")
            print("2. Update backend/app/models/current_news.py to add image_url column")
            print("3. Update backend/app/services/newsapi_client.py to store images")
            print("4. Restart backend and fetch fresh news")
        else:
            print("\n✅ Images are being returned! Frontend should show them.")
    
    else:
        print(f"❌ Backend returned status code: {response.status_code}")
        print("Make sure backend is running: uvicorn app.main:app --reload")

except requests.exceptions.ConnectionError:
    print("❌ Cannot connect to backend!")
    print("\nMake sure backend is running:")
    print("  cd backend")
    print("  uvicorn app.main:app --reload")
except Exception as e:
    print(f"❌ Error: {e}")

print("=" * 60)