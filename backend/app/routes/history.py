from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.models.current_news import CurrentNews
from app.services.history_matcher import find_historical_matches
from app.database import get_db

router = APIRouter()

@router.get("/connect-history/{news_id}")
def connect_history(news_id: str, db: Session = Depends(get_db)):
    """
    Dot Connector: Find historical news related to current news
    
    Uses 2-layer brute search:
    - Layer 1: Filter by category
    - Layer 2: Match keywords (need >= 2 common words)
    
    Args:
        news_id: ID of current news article
        
    Returns:
        {
            "current_news": {...},
            "historical_matches": [
                {
                    "id": 123,
                    "title": "...",
                    "year": 1995,
                    "match_score": 0.75,
                    "overlap_count": 3,
                    "common_keywords": ["space", "satellite", "launch"]
                }
            ]
        }
    """
    # Get current news
    current_news = db.query(CurrentNews).filter(CurrentNews.id == news_id).first()
    
    if not current_news:
        return {"error": "News not found"}
    
    # Find historical matches
    matches = find_historical_matches(
        current_keywords=current_news.keywords,
        category=current_news.category,
        db=db
    )
    
    return {
        "current_news": current_news.to_dict(),
        "historical_matches": matches,
        "match_count": len(matches)
    }