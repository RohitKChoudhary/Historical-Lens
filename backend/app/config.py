import os
from dotenv import load_dotenv

load_dotenv()

NEWS_API_KEY = os.getenv("NEWS_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:password@localhost:5432/historical_lens"
)

# Categories for news feed (Indian news focused)
CATEGORIES = [
    "general",
    "business",
    "technology",
    "sports",
    "science",
    "health",
    "entertainment"
]

# NewsAPI configuration
NEWS_FETCH_LIMIT = 10  # Articles per category

# Keyword matching configuration
MIN_KEYWORD_OVERLAP = 2
MAX_HISTORICAL_MATCHES = 5