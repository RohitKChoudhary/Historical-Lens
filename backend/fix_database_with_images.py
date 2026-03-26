"""
Drop and recreate current_news table with image_url column
"""

from app.database import engine
from sqlalchemy import text

print("Fixing database tables...")

with engine.connect() as conn:
    # Drop the current_news table
    conn.execute(text("DROP TABLE IF EXISTS current_news CASCADE"))
    conn.commit()
    print("✓ Dropped current_news table")

# Recreate with new schema (including image_url)
from app.models.current_news import CurrentNews
from app.database import Base

Base.metadata.create_all(bind=engine)
print("✓ Created current_news table with image_url column")

print("\n✅ Database fixed!")
print("\nNow restart backend:")
print("  uvicorn app.main:app --reload")
print("\nThen test again:")
print("  python test_backend_images.py")