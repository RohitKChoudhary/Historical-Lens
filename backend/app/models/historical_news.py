from sqlalchemy import Column, String, Text, Integer, ARRAY
from app.database import Base

class HistoricalNews(Base):
    __tablename__ = "historical_news"

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(Text, nullable=False)  # Changed to Text, removed index (some titles are VERY long)
    content = Column(Text)
    category = Column(String, index=True)
    year = Column(Integer, index=True)
    image_url = Column(String, nullable=True)
    keywords = Column(ARRAY(String), default=[])
    
    
    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "content": self.content,
            "category": self.category,
            "year": self.year,
            "keywords": self.keywords
        }