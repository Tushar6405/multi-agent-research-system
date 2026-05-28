# 🔬 ResearchMind — Multi-Agent AI Research System

A multi-agent AI pipeline that autonomously searches the web, scrapes content, writes a research report, and critiques it — all powered by LangChain, Groq, and Tavily.

---

## 🤖 How It Works

The system runs 4 specialized agents in sequence:

| Step | Agent | Role |
|------|-------|------|
| 01 | **Search Agent** | Queries the web for relevant sources using Tavily |
| 02 | **Reader Agent** | Scrapes and extracts deep content from top URLs |
| 03 | **Writer Chain** | Drafts a structured, detailed research report |
| 04 | **Critic Chain** | Reviews the report and provides improvement feedback |

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/Tushar6405/multi-agent-research-system.git 
cd multi-agent-research-system
```

### 2. Create and activate a virtual environment
```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
Create a `.env` file in the root folder:
```
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

### 5. Run the app
```bash
streamlit run app.py
```

Or run in terminal (no UI):
```bash
python pipeline.py
```

---

## 📁 Project Structure

```
multi-agent-system/
├── app.py              # Streamlit UI
├── pipeline.py         # Core pipeline logic
├── agents.py           # LangChain agent & chain definitions
├── tools.py            # Web search & scraping tools
├── requirements.txt    # Python dependencies
└── .env                # API keys (not uploaded to GitHub)
```

---

## 🛠 Tech Stack

- [LangChain](https://www.langchain.com/) — Agent orchestration
- [Groq](https://groq.com/) — LLM inference (fast!)
- [Tavily](https://tavily.com/) — Web search API
- [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/) — Web scraping
- [Streamlit](https://streamlit.io/) — UI framework

---

## 🔑 API Keys Required

- **GROQ_API_KEY** — Get it at [console.groq.com](https://console.groq.com)
- **TAVILY_API_KEY** — Get it at [app.tavily.com](https://app.tavily.com)

