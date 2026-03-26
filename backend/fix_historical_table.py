"""
Drop and recreate historical_news table without title index
Run this before loading the dataset
"""

from app.database import engine
from sqlalchemy import text

print("Fixing historical_news table...")

with engine.connect() as conn:
    # Drop the table
    conn.execute(text("DROP TABLE IF EXISTS historical_news CASCADE"))
    conn.commit()
    print("✓ Dropped old table")

# Recreate with new schema
from app.models.historical_news import HistoricalNews
from app.database import Base

Base.metadata.create_all(bind=engine)
print("✓ Created new table without title index")
print("\nNow run: python load_newsum_data.py")