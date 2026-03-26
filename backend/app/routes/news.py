from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.models.current_news import CurrentNews
from app.database import get_db

router = APIRouter()

@router.get("/news")
def get_news_by_category(
    category: str = Query(..., description="Category to filter by"),
    limit: int = Query(10, ge=1, le=50, description="Number of news items to return"),
    db: Session = Depends(get_db)
):
    """
    Get news articles by category
    
    Query params:
        - category: Category name (technology, sports, etc.)
        - limit: Max number of results (default: 10)
        
    Returns:
        List of news articles for the specified category
    """
    news = db.query(CurrentNews).filter(
        CurrentNews.category == category
    ).order_by(
        CurrentNews.published_at.desc()
    ).limit(limit).all()
    
    return {
        "category": category,
        "count": len(news),
        "news": [item.to_dict() for item in news]
    }

@router.get("/news/{news_id}")
def get_news_by_id(news_id: str, db: Session = Depends(get_db)):
    """
    Get a specific news article by ID
    
    Args:
        news_id: UUID of the news article
        
    Returns:
        Full news article details
    """
    news = db.query(CurrentNews).filter(CurrentNews.id == news_id).first()
    
    if not news:
        return {"error": "News not found"}
    
    return news.to_dict()