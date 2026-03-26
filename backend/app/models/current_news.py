from sqlalchemy import Column, String, DateTime, Text, ARRAY
from app.database import Base
import uuid
from datetime import datetime

class CurrentNews(Base):
    __tablename__ = "current_news"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    title = Column(String, nullable=False, index=True)
    summary = Column(Text)
    content = Column(Text)
    category = Column(String, index=True)
    source = Column(String)
    published_at = Column(DateTime, default=datetime.utcnow)
    url = Column(String)
    image_url = Column(String)
    keywords = Column(ARRAY(String), default=[])
    
    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "summary": self.summary,
            "content": self.content,
            "category": self.category,
            "source": self.source,
            "published_at": self.published_at.isoformat() if self.published_at else None,
            "url": self.url,
            "image": self.image_url,
            "keywords": self.keywords
        }