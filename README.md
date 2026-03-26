# 🕰️ The Historical Lens — AI-Powered News Contextualizer

An intelligent news platform that connects today's headlines with up to 14 years of historical context using semantic search and RAG, explaining how we got here.

---

## ✨ Features

- 📰 **Smart News Feed** — Real-time news categorized into 7 sectors (Business, Tech, Sports, etc.)
- 🔗 **The Dot Connector** — AI analyzes current news and automatically fetches related historical articles from a 347k+ article dataset (2010–2024)
- ⏳ **Historical Resonance** — Visual timeline mapping the evolution of a story over the last decade
- 💬 **Contextual Chatbot** — RAG-based assistant that answers "Why is this happening?" using grounded historical facts, not hallucinations
- 🔍 **Semantic Search** — FAISS-powered similarity search finds thematic links between news eras even when keywords don't match

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Frontend** | React 18, TypeScript, Tailwind CSS |
| **Backend** | FastAPI, SQLAlchemy |
| **AI / ML** | PyTorch, Sentence-Transformers, Groq — Llama 3 |
| **Vector DB** | FAISS (high-speed similarity search) |
| **Data** | NewsSumm Dataset — 347k+ rows (2010–2024) |

---

## ⚡ Quick Start

### Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux/Mac
pip install -r requirements.txt
python preprocess_embeddings.py   # builds the FAISS index (run once)
uvicorn main:app --reload --port 8000
```

> ⚠️ You need the NewsSumm dataset CSV in `/data` before running the embedding script.

### Frontend
```bash
cd frontend
npm install
npm run dev    # http://localhost:3000
```

---

## 🔧 Environment Variables

Create a `.env` file in `/backend`:

| Variable | Required | Description |
|---|---|---|
| `GROQ_API_KEY` | ✅ | Free at [console.groq.com](https://console.groq.com) |
| `DATASET_PATH` | ✅ | Path to your NewsSumm CSV |
| `VECTOR_DB_PATH` | ✅ | Path where FAISS index is stored |

---

## 🧠 The Dot Connector Logic
```
Current news scraped → AI extracts key entities & themes
                                    ↓
                    FAISS vector search → queries 347k historical rows
                                    ↓
              Top matches ranked by Resonance Score (recency + relevance)
                                    ↓
              RAG summary → LLM synthesizes "The 14-Year Context"
                                    ↓
                    Timeline UI → history from 2010 to 2024
```

---

## ⚠️ Important Note on Dataset

The NewsSumm dataset (around 1GB) is **not included** in this repository due to GitHub's file size limits. The FAISS vector index is also excluded. You must bring your own copy of the dataset and run `preprocess_embeddings.py` locally to regenerate the index.

---

## 📧 Contact

**Rohit Kumar Choudhary**
- GitHub: [RohitKChoudhary](https://github.com/RohitKChoudhary)
- LinkedIn: [rohit-kumar-49a1a9331](https://www.linkedin.com/in/rohit-kumar-49a1a9331)

---

⭐ Star this repo if you found it useful!
