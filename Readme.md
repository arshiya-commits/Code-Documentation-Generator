# 📄 Code Documentation Generator

An AI-powered documentation generator that takes a **GitHub repository URL**,
reads the code using **RAG (Retrieval Augmented Generation)**, and generates
clear documentation using **Groq's free LLM API**.

---

## 🚀 Features

- Paste any public GitHub repo URL and auto-fetch code files
- Chunks and embeds code using `sentence-transformers`
- Stores embeddings locally using `ChromaDB`
- Retrieves relevant code chunks based on your query
- Generates documentation using **Groq free API (Llama3)**
- Clean Streamlit UI with sidebar guide and download option

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Streamlit |
| Backend | FastAPI + Uvicorn |
| Embeddings | sentence-transformers (all-MiniLM-L6-v2) |
| Vector Database | ChromaDB |
| LLM | Groq API (Llama3-8b) |
| GitHub Fetching | requests |

> All libraries used are **free and open source**. No paid APIs required.

---

## 📁 Folder Structure
```
code-doc-generator/
│
├── backend/
│   ├── main.py              ← FastAPI app
│   ├── github_loader.py     ← Fetch code from GitHub
│   ├── chunker.py           ← Split code into chunks
│   ├── embedder.py          ← Embed chunks into ChromaDB
│   ├── retriever.py         ← Query ChromaDB
│   ├── llm.py               ← Call Groq LLM
│   └── requirements.txt
│
├── frontend/
│   ├── app.py               ← Streamlit UI
│   └── requirements.txt
│
├── .gitignore
└── README.md
```

---

## ⚙️ Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/your-username/code-doc-generator.git
cd code-doc-generator
```

### 2. Create and activate virtual environment
```bash
python -m venv myenv

# Windows
myenv\Scripts\activate

# Mac/Linux
source myenv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r backend/requirements.txt
pip install -r frontend/requirements.txt
```

### 4. Get a free Groq API key

1. Sign up at [console.groq.com](https://console.groq.com) — completely free
2. Go to **API Keys → Create API Key**
3. Copy the key
4. Create a `.env` file inside the `backend/` folder:
```
GROQ_API_KEY=gsk_your_groq_key_here
```

> ⚠️ Never share or push your `.env` file to GitHub. It is already excluded via `.gitignore`.

### 5. Run the backend
```bash
cd backend
uvicorn main:app --reload
```

Backend runs at `http://localhost:8000`

### 6. Run the frontend

Open a new terminal:
```bash
cd frontend
streamlit run app.py
```

Frontend opens at `http://localhost:8501`

---

## 🧪 How to Use

1. Open `http://localhost:8501` in your browser
2. Paste a public GitHub repo URL in Step 1
3. Click **Load Repository** and wait for indexing
4. Type a query like *"Explain all functions in this repo"*
5. Click **Generate Documentation**
6. Read the output and download it as a `.md` file

### Example queries to try
- *Explain all the functions in this repository*
- *What does the JavaScript code do?*
- *Summarize the CSS styles used in this project*
- *Generate documentation for the calculator project*

---

## 🔄 How RAG Works in This Project
```
GitHub Repo URL
      ↓
Fetch code files (HTML, CSS, JS, Python, etc.)
      ↓
Split into chunks (500 characters each)
      ↓
Embed chunks using sentence-transformers
      ↓
Store embeddings in ChromaDB (local)
      ↓
User types a query
      ↓
Retrieve top 5 relevant chunks from ChromaDB
      ↓
Send chunks + query to Groq LLM (Llama3)
      ↓
Return generated documentation
```

---

## 📌 Notes

- Only **public** GitHub repositories are supported
- Max **30 files** are fetched per repo for performance
- Files larger than **30KB** are skipped automatically
- Groq free tier is fast and reliable with no cold start delays
- If you hit Groq rate limits, wait 60 seconds and retry

---

## 🆚 Why Groq over HuggingFace

| Feature | HuggingFace Free | Groq Free |
|---|---|---|
| Speed | Slow (cold starts) | Very fast |
| Reliability | Models go to sleep | Always on |
| Models available | Mistral-7B | Llama3, Mixtral |
| Rate limit | Low | Generous |
| Setup | Complex | Simple |

---

## 🙌 Acknowledgements

- [Groq](https://groq.com) for free and fast LLM inference
- [ChromaDB](https://www.trychroma.com) for local vector storage
- [Sentence Transformers](https://www.sbert.net) for free embeddings
- [Streamlit](https://streamlit.io) for the UI framework
- [FastAPI](https://fastapi.tiangolo.com) for the backend framework

---

## 📬 Contact

Built by **your-name** — feel free to raise issues or contribute via pull requests.
