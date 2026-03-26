"""
Test script to verify history connector is working
"""

import requests

BASE_URL = "http://localhost:8000/api"

print("="*60)
print("TESTING HISTORY CONNECTOR")
print("="*60)

# Step 1: Get feed to get a news_id
print("\n[Step 1] Fetching news feed...")
response = requests.get(f"{BASE_URL}/feed")

if response.status_code == 200:
    data = response.json()
    categories = data.get("categories", {})
    
    # Find first news item with valid ID
    test_news = None
    test_category = None
    
    for category, articles in categories.items():
        if articles and len(articles) > 0:
            test_news = articles[0]
            test_category = category
            break
    
    if test_news:
        print(f"✓ Found test news from {test_category}")
        print(f"  ID: {test_news['id']}")
        print(f"  Title: {test_news['title'][:60]}...")
        print(f"  Keywords: {test_news.get('keywords', [])[:5]}")
        
        # Step 2: Test history connector
        print(f"\n[Step 2] Testing history connector...")
        news_id = test_news['id']
        
        response = requests.get(f"{BASE_URL}/connect-history/{news_id}")
        
        if response.status_code == 200:
            result = response.json()
            matches = result.get("historical_matches", [])
            
            if matches:
                print(f"✅ HISTORY CONNECTOR WORKS!")
                print(f"   Found {len(matches)} historical matches\n")
                
                for i, match in enumerate(matches[:3], 1):
                    print(f"{i}. {match['title'][:50]}...")
                    print(f"   Year: {match['year']}")
                    print(f"   Score: {match['match_score']}")
                    print(f"   Keywords: {match['common_keywords'][:3]}")
                    print()
            else:
                print("⚠️  No historical matches found")
                print("   Possible reasons:")
                print("   - No historical data in that category")
                print("   - Keywords don't overlap enough (need 2+ common)")
                print(f"   - Current news keywords: {test_news.get('keywords', [])}")
        else:
            print(f"❌ Error: {response.status_code}")
            print(response.text)
    else:
        print("❌ No news found in feed")
else:
    print(f"❌ Feed request failed: {response.status_code}")

print("\n" + "="*60)
print("If no matches found, load the historical dataset:")
print("  python load_newsum_data.py <path_to_csv>")
print("="*60)