from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.services.newsapi_client import fetch_news
from app.services.keyword_extractor import extract_keywords
from app.models.current_news import CurrentNews
from app.database import get_db
from app.config import CATEGORIES
from datetime import datetime
from app.services.groq_client import explain_news

router = APIRouter()

@router.get("/feed")
def get_feed(db: Session = Depends(get_db)):
    """
    Get news feed with headlines from all categories
    Fetches fresh news from NewsAPI and stores in database
    
    Returns:
        {
            "categories": {
                "technology": [...10 news items],
                "sports": [...10 news items],
                ...
            }
        }
    """
    feed = {}
    
    for category in CATEGORIES:
        try:
            # Fetch fresh news from NewsAPI
            articles = fetch_news(category, limit=10)
            
            category_news = []
            
            for article in articles:
                # Extract keywords from title for dot connector
                keywords = extract_keywords(article["title"])
                
                # Check if news already exists (by title)
                existing = db.query(CurrentNews).filter(
                    CurrentNews.title == article["title"]
                ).first()
                
                if not existing:
                    # Store in database
                    news = CurrentNews(
                        title=article["title"],
                        summary=article["summary"],
                        content=article["content"],
                        category=category,
                        source=article["source"],
                        url=article["url"],
                        image_url=article.get("image"),
                        keywords=keywords
                    )
                    db.add(news)
                    db.commit()
                    db.refresh(news)
                    category_news.append(news.to_dict())
                else:
                    category_news.append(existing.to_dict())
            
            feed[category] = category_news
            
        except Exception as e:
            print(f"Error processing {category}: {e}")
            feed[category] = []
    
    return {"categories": feed} 