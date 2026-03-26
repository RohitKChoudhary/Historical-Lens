import requests
import time
from app.config import GEMINI_API_KEY

# Use Gemini 2.0 Flash Lite - better rate limits
MODEL_NAME = "gemini-2.0-flash-lite"
BASE_URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL_NAME}:generateContent"

SYSTEM_PROMPT = """You are a historical analyst providing factual explanations.

RULES:
- Explain the given news using historical context and facts
- Do NOT ask questions
- Do NOT mention yourself or your capabilities
- Do NOT add personal opinions
- Do NOT use phrases like "I think" or "In my opinion"
- ONLY provide factual historical explanation
- Keep explanation clear, concise, and informative
- Focus on relevant historical events, precedents, or patterns

Provide a direct explanation without preamble."""

def explain_news(title: str, summary: str = None, content: str = None, retry_count: int = 2) -> str:
    """
    Get historical explanation for a news article using Gemini REST API
    
    Args:
        title: News headline
        summary: Brief summary of the news
        content: Full content of the news
        retry_count: Number of retries if rate limited
        
    Returns:
        Historical explanation from Gemini
    """
    news_text = f"TITLE: {title}\n"
    
    if summary:
        news_text += f"SUMMARY: {summary}\n"
    
    if content:
        news_text += f"CONTENT: {content}\n"
    
    prompt = f"""{SYSTEM_PROMPT}

{news_text}

Provide a historical explanation:"""

    for attempt in range(retry_count):
        try:
            payload = {
                "contents": [{
                    "parts": [{
                        "text": prompt
                    }]
                }]
            }
            
            response = requests.post(
                BASE_URL,
                params={"key": GEMINI_API_KEY},
                json=payload,
                headers={"Content-Type": "application/json"},
                timeout=30
            )
            
            # Handle rate limiting
            if response.status_code == 429:
                if attempt < retry_count - 1:
                    wait_time = 2 ** attempt  # Exponential backoff: 1s, 2s, 4s
                    print(f"Rate limit hit, waiting {wait_time}s...")
                    time.sleep(wait_time)
                    continue
                else:
                    return "Service temporarily unavailable due to high demand. Please try again in a moment."
            
            if response.status_code == 200:
                data = response.json()
                text = data['candidates'][0]['content']['parts'][0]['text']
                return text.strip()
            else:
                error_data = response.json()
                error_msg = error_data.get('error', {}).get('message', 'Unknown error')
                return f"Unable to generate explanation: {error_msg}"
        
        except Exception as e:
            if attempt < retry_count - 1:
                time.sleep(1)
                continue
            return f"Error connecting to Gemini API: {str(e)}"
    
    return "Unable to generate explanation after multiple attempts."