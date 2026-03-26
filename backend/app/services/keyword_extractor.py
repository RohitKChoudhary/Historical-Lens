import re
from app.utils.stopwords import STOPWORDS

def extract_keywords(text: str, min_length: int = 3) -> list:
    """
    Extract meaningful keywords from text
    
    Args:
        text: Input text to extract keywords from
        min_length: Minimum length of keywords to keep
        
    Returns:
        List of lowercase keywords
    """
    if not text:
        return []
    
    # Convert to lowercase
    text = text.lower()
    
    # Remove special characters, keep only alphanumeric and spaces
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    
    # Split into words
    words = text.split()
    
    # Filter out stopwords and short words
    keywords = [
        word for word in words 
        if word not in STOPWORDS and len(word) >= min_length
    ]
    
    # Remove duplicates while preserving order
    seen = set()
    unique_keywords = []
    for kw in keywords:
        if kw not in seen:
            seen.add(kw)
            unique_keywords.append(kw)
    
    return unique_keywords