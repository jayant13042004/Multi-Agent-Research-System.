# 🔍 Multi-Agent Research System

An AI-powered multi-agent research application that searches the web, extracts relevant news content, and generates structured research reports using specialized AI agents.

## 🚀 Features

- **Search Agent:** Finds relevant news articles and web sources using the Tavily API.
- **Reader Agent:** Extracts and processes article content using BeautifulSoup.
- **Writer Agent:** Generates structured research reports using an LLM.
- **Critic Agent:** Reviews the generated reports for quality, accuracy, and relevance.
- **Multi-Agent Workflow:** Divides the research process into specialized tasks handled by different agents.

## ⚙️ How It Works

The system follows a sequential multi-agent workflow:

```text
User Research Query
        ↓
   Search Agent
        ↓
   Reader Agent
        ↓
   Writer Agent
        ↓
   Critic Agent
        ↓
 Final Research Report
```

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Core programming language |
| LangChain | LLM integration and agent orchestration |
| Groq | LLM inference |
| Tavily API | Web search |
| BeautifulSoup | Web content extraction |
| Pydantic | Structured data validation |
| Streamlit | Application interface |
| uv | Python package and environment management |

## 📁 Project Structure

```text
Multi-Agent-Research-System/
│
├── app.py
│
├── tools_and_agents/
│   ├── agents.py
│   ├── pipeline.py
│   └── tools.py
│
├── src/
│   └── multi_agent_research_system/
│
├── .env.example
├── .gitignore
├── pyproject.toml
├── uv.lock
└── requirements.txt
```

## 🔧 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/jayant13042004/Multi-Agent-Research-System.git
cd Multi-Agent-Research-System
```

### 2. Install Dependencies

Make sure you have Python 3.12 and [uv](https://docs.astral.sh/uv/) installed.

```bash
uv sync --locked
```

### 3. Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a reference.

Add your API keys:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

### 4. Run the Application

```bash
uv run streamlit run app.py
```

The application will open in your browser.

### Live Working Link
[Link](https://multi-agent-research-system-ggnqrcswp6m7sujgtapppku.streamlit.app/)

## 🎯 Objective

The objective of this project is to explore multi-agent AI systems by building a research workflow in which specialized agents collaborate to search, retrieve, analyze, generate, and evaluate information.

## 👨‍💻 Author

**Jayant Jagtap**

B.Tech Graduate — IIT Hyderabad

- GitHub: [@jayant13042004](https://github.com/jayant13042004)

---

*Built with Python, LangChain, and Groq.*
