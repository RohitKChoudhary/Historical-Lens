"""
Script to load Newsum dataset into historical_news table
Handles CSV parsing, keyword extraction, and bulk insertion
"""

import pandas as pd
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app.models.historical_news import HistoricalNews
from app.services.keyword_extractor import extract_keywords
from datetime import datetime

# Category mapping for Newsum dataset
CATEGORY_MAPPING = {
    "National News": "general",
    "Politics": "general",
    "Business and Finance": "business",
    "International News": "general",
    "Sports": "sports",
    "Science and Technology": "technology",
    "Entertainment": "entertainment",
    "Health": "health"
}

def parse_date(date_str):
    """Parse date from format DD-MM-YYYY"""
    try:
        return datetime.strptime(date_str.strip(), "%d-%m-%Y").year
    except:
        return None

def load_newsum_csv(csv_path: str, batch_size: int = 1000):
    """
    Load Newsum dataset from CSV into database
    
    Args:
        csv_path: Path to newsum CSV file
        batch_size: Number of records to insert at once
    """
    print(f"Loading Newsum dataset from: {csv_path}")
    
    # Read CSV with latin1 encoding (handles special characters in Indian news)
    try:
        df = pd.read_csv(csv_path, encoding='latin1')
        print(f"✓ Found {len(df)} rows in CSV")
        
        # Clean column names (remove whitespace and newlines)
        df.columns = df.columns.str.strip()
        print(f"✓ Cleaned column names: {df.columns.tolist()[:6]}...")
        
    except Exception as e:
        print(f"❌ Error reading CSV: {e}")
        return
    
    # Check required columns
    required_cols = ['headline', 'news_category', 'published_date']
    if not all(col in df.columns for col in required_cols):
        print(f"❌ Missing required columns.")
        print(f"   Required: {required_cols}")
        print(f"   Found: {[col for col in df.columns if not col.startswith('Unnamed')]}")
        return
    
    db = SessionLocal()
    
    try:
        # Clear existing historical data (optional)
        print("\nClearing existing historical news...")
        db.query(HistoricalNews).delete()
        db.commit()
        
        records = []
        processed = 0
        skipped = 0
        
        print("\nProcessing records...")
        
        for idx, row in df.iterrows():
            # Skip if headline is missing
            if pd.isna(row['headline']) or not str(row['headline']).strip():
                skipped += 1
                continue
            
            headline = str(row['headline']).strip()
            
            # Extract keywords from headline
            keywords = extract_keywords(headline)
            
            # Skip if no meaningful keywords
            if len(keywords) < 2:
                skipped += 1
                continue
            
            # Map category
            original_category = str(row.get('news_category', 'general')).strip()
            category = CATEGORY_MAPPING.get(original_category, 'general')
            
            # Parse year
            date_str = str(row.get('published_date', ''))
            year = parse_date(date_str)
            
            # Get content (try article_text or human_summary)
            content = ""
            if 'article_text' in row and not pd.isna(row['article_text']):
                content = str(row['article_text']).strip()
            elif 'human_summary' in row and not pd.isna(row['human_summary']):
                content = str(row['human_summary']).strip()
            
            record = HistoricalNews(
                title=headline,
                content=content,
                category=category,
                year=year,
                keywords=keywords,
                image_url=str(row.get('image_url')).strip() if 'image_url' in row and not pd.isna(row['image_url']) else None
            )
            
            records.append(record)
            processed += 1
            
            # Bulk insert in batches
            if len(records) >= batch_size:
                db.bulk_save_objects(records)
                db.commit()
                print(f"  Inserted {processed} records...")
                records = []
        
        # Insert remaining records
        if records:
            db.bulk_save_objects(records)
            db.commit()
        
        print(f"\n✅ Successfully loaded {processed} historical news articles")
        print(f"   Skipped: {skipped} records (no headline or keywords)")
        
        # Show category distribution
        print("\nCategory distribution:")
        for cat in ['general', 'business', 'technology', 'sports', 'health', 'entertainment']:
            count = db.query(HistoricalNews).filter(HistoricalNews.category == cat).count()
            if count > 0:
                print(f"  {cat}: {count}")
    
    except Exception as e:
        print(f"❌ Error during insertion: {e}")
        db.rollback()
    
    finally:
        db.close()

if __name__ == "__main__":
    import sys
    import os
    
    # Default to data/newsum.csv if no argument provided
    if len(sys.argv) < 2:
        csv_path = os.path.join("data", "newsum.csv")
        print(f"No CSV path provided, using default: {csv_path}")
    else:
        csv_path = sys.argv[1]
    
    # Check if file exists
    if not os.path.exists(csv_path):
        print(f"❌ File not found: {csv_path}")
        print("\nUsage: python load_newsum_data.py [path_to_csv]")
        print("Default: python load_newsum_data.py  (looks for data/newsum.csv)")
        print("Custom:  python load_newsum_data.py data/my_dataset.csv")
        sys.exit(1)
    
    load_newsum_csv(csv_path)
    
    print("\n" + "="*60)
    print("Dataset loaded! Now test the history connector:")
    print("  1. Start backend: uvicorn app.main:app --reload")
    print("  2. Get a news_id from /api/feed")
    print("  3. Call /api/connect-history/{news_id}")
    print("="*60)