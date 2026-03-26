from groq import Groq
from app.config import GROQ_API_KEY # Importing from your updated config

# Initialize Groq client using your config variable
client = Groq(api_key=GROQ_API_KEY)
MODEL_NAME = "llama-3.3-70b-versatile"

SYSTEM_PROMPT = """You are a historical analyst providing factual explanations.
RULES:
- Explain the given news using historical context and facts
- Do NOT ask questions or add personal opinions
- ONLY provide factual historical explanation
- Keep explanation clear, concise, and informative."""

def explain_news(title: str, summary: str = None, content: str = None) -> str:
    """Get historical explanation using Groq SDK and your config key"""
    news_text = f"TITLE: {title}\n"
    if summary: news_text += f"SUMMARY: {summary}\n"
    if content: news_text += f"CONTENT: {content}\n"

    try:
        completion = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"Provide a historical explanation:\n\n{news_text}"}
            ],
            temperature=0.3
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        return f"Error connecting to Groq API: {str(e)}"