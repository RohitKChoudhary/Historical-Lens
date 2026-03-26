from sqlalchemy.orm import Session
from app.models.historical_news import HistoricalNews
from app.config import MIN_KEYWORD_OVERLAP, MAX_HISTORICAL_MATCHES

def find_historical_matches(current_keywords: list, category: str, db: Session):
    """
    Find historical news that matches current news using keyword overlap
    
    Two-layer brute search:
    Layer 1: Filter by category
    Layer 2: Match keywords (need at least MIN_KEYWORD_OVERLAP common words)
    
    Args:
        current_keywords: List of keywords from current news
        category: Category to search within
        db: Database session
        
    Returns:
        List of matching historical news with match scores
    """
    if not current_keywords or len(current_keywords) == 0:
        return []
    
    current_keywords_set = set(current_keywords)
    
    # Layer 1: Filter by category
    historical_news = db.query(HistoricalNews).filter(
        HistoricalNews.category == category
    ).all()
    
    matches = []
    
    # Layer 2: Keyword overlap matching
    for hist in historical_news:
        if not hist.keywords:
            continue
            
        hist_keywords_set = set(hist.keywords)
        overlap = current_keywords_set.intersection(hist_keywords_set)
        overlap_count = len(overlap)
        
        # Match rule: need at least MIN_KEYWORD_OVERLAP common words
        if overlap_count >= MIN_KEYWORD_OVERLAP:
            # Calculate match score
            match_score = overlap_count / len(current_keywords_set) if current_keywords_set else 0
            
            matches.append({
                "id": hist.id,
                "title": hist.title,
                "year": hist.year,
                "category": hist.category,
                "match_score": round(match_score, 2),
                "overlap_count": overlap_count,
                "common_keywords": list(overlap)[:5]  # Show first 5 common keywords
            })
    
    # Sort by match score (highest first) and limit results
    matches.sort(key=lambda x: x["match_score"], reverse=True)
    return matches[:MAX_HISTORICAL_MATCHES]