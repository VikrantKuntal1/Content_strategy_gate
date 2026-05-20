# Content Quality Gate

An AI-powered content strategy reviewer built with **LangGraph** that evaluates social media content strategies and scripts, then routes them to approval or rejection based on an AI-generated quality score.

---

## What It Does

Submit your content strategy and optional script for a chosen platform (YouTube, Instagram, TikTok). The app sends it through a **LangGraph state machine** powered by Google Gemini, which:

1. **Analyzes** the content against current social media best practices and assigns a score from 1–10
2. **Routes** the content conditionally — score ≥ 8 triggers the approval path; anything below triggers the rejection path
3. **Generates** a detailed professional report — either an encouraging approval message or a constructive rejection with a specific improvement plan

---

## Tech Stack

| Layer | Technology |
|---|---|
| AI Orchestration | [LangGraph](https://github.com/langchain-ai/langgraph) |
| LLM Integration | [LangChain Google GenAI](https://python.langchain.com/docs/integrations/chat/google_generative_ai/) |
| Language Model | Google Gemini 2.5 Flash |
| Frontend | [Streamlit](https://streamlit.io/) |
| Config | python-dotenv |

---

## How the Conditional Routing Works

```
┌─────────────┐
│   analyze   │  ← Entry point: scores content 1–10
└──────┬──────┘
       │
       ▼ route_content()
  score >= 8?
  ┌────┴────┐
 YES        NO
  ▼          ▼
approve    reject
  │          │
  └────┬─────┘
       ▼
      END
```

- **`analyze_content`** — sends strategy + script to Gemini, parses the `Score`, `Analysis`, and `Suggestions` from the response
- **`route_content`** — conditional edge function: returns `"approve"` if `score >= 8`, else `"reject"`
- **`approve_content`** — generates an encouraging approval report with improvement scope
- **`reject_content`** — generates a constructive rejection with a detailed improvement plan

The graph is compiled with `graph.compile()` and invoked with a typed `ContentState` dict.

---

## Setup & Running

### 1. Clone the repo

```bash
git clone <your-repo-url>
cd content-quality-gate
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate      # macOS/Linux
venv\Scripts\activate         # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your API key

Create a `.env` file in the project root:

```
GEMINI_API_KEY=your_google_gemini_api_key_here
```

Get your key from [Google AI Studio](https://aistudio.google.com/app/apikey).

### 5. Run the app

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`.

---

## Project Structure

```
content-quality-gate/
├── app.py              # Streamlit frontend
├── content_gate.py     # LangGraph graph definition and nodes
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Environment Variables

| Variable | Description |
|---|---|
| `GEMINI_API_KEY` | Your Google Gemini API key |
