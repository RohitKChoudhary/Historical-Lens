from fastapi import APIRouter
from pydantic import BaseModel
# ✅ Import updated to use Groq instead of Gemini
from app.services.groq_client import explain_news 

router = APIRouter()

class ExplainRequest(BaseModel):
    title: str
    summary: str | None = None
    content: str | None = None

@router.post("/explain")
def explain(req: ExplainRequest):
    """
    Historical Analyst: Get historical explanation for a news article
    
    Switched to Groq API for faster LPU-based inference.
    Maintains strict prompt for factual historical context.
    """
    # This now triggers the explain_news function in groq_client.py
    explanation = explain_news(
        title=req.title,
        summary=req.summary,
        content=req.content
    )
    
    return {
        "explanation": explanation,
        "title": req.title
    }