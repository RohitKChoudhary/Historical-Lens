import requests
from app.config import NEWS_API_KEY
from datetime import datetime

# Use /everything endpoint with India search for better results
BASE_URL = "https://newsapi.org/v2/everything"

def fetch_news(category: str, limit: int = 10):
    """
    Fetch news from NewsAPI - India focused
    
    Uses /everything endpoint with India + category search
    More reliable than /top-headlines for India
    
    Args:
        category: News category (business, technology, sports, etc.)
        limit: Number of articles to fetch
        
    Returns:
        List of news articles
    """
    # Build search query: "India" + category keywords
    category_keywords = {
        "general": "India news",
        "business": "India business economy",
        "technology": "India technology tech startup",
        "sports": "India sports cricket",
        "science": "India science research",
        "health": "India health medical",
        "entertainment": "India entertainment bollywood"
    }
    
    search_query = category_keywords.get(category, f"India {category}")
    
    params = {
        "q": search_query,
        "language": "en",
        "sortBy": "publishedAt",
        "pageSize": limit,
        "apiKey": NEWS_API_KEY
    }

    try:
        res = requests.get(BASE_URL, params=params, timeout=10)
        res.raise_for_status()
        
        data = res.json()
        
        if data.get("status") != "ok":
            print(f"NewsAPI error: {data.get('message', 'Unknown error')}")
            return []
        
        articles = data.get("articles", [])
        
        # Clean and structure the data
        cleaned_articles = []
        for article in articles:
            # Skip removed articles
            if article.get("title") == "[Removed]":
                continue
            
            # Skip if title or description is None
            if not article.get("title") or not article.get("description"):
                continue
                
            cleaned_articles.append({
                "title": article.get("title", ""),
                "summary": article.get("description", ""),
                "content": article.get("content", ""),
                "category": category,
                "source": article.get("source", {}).get("name", "Unknown"),
                "published_at": article.get("publishedAt"),
                "url": article.get("url", ""),
                "image": article.get("urlToImage")
            })
        
        return cleaned_articles[:limit]  # Ensure we don't exceed limit
    
    except requests.exceptions.RequestException as e:
        print(f"Error fetching news for {category}: {e}")
        return []