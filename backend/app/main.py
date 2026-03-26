from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import feed, news, history, chatbot
from app.database import Base, engine

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Historical Lens API",
    description="News aggregation with historical context connections",
    version="1.0.0"
)

# CORS configuration for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change to specific origin in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(feed.router, prefix="/api", tags=["Feed"])
app.include_router(news.router, prefix="/api", tags=["News"])
app.include_router(history.router, prefix="/api", tags=["History"])
app.include_router(chatbot.router, prefix="/api", tags=["Chatbot"])

@app.get("/")
def root():
    return {
        "message": "Historical Lens API",
        "version": "1.0.0",
        "endpoints": {
            "feed": "/api/feed",
            "news_by_category": "/api/news?category=<category>",
            "connect_history": "/api/connect-history/{news_id}",
            "explain_news": "/api/explain (POST)"
        }
    }

@app.get("/health")
def health_check():
    return {"status": "ok"}