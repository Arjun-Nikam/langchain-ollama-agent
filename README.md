# LangChain Ollama Research Agent

An AI research assistant built using **LangChain, Ollama, FastAPI, and Streamlit** that can answer questions using multiple knowledge sources such as **Wikipedia, ArXiv research papers, and custom web documentation**.

The project uses a **LangChain multi-tool agent** combined with **Retrieval Augmented Generation (RAG)** using a **FAISS vector database** and runs using **local LLMs via Ollama**, meaning no paid API models are required.

---

# Features

- Multi-tool AI agent using LangChain
- Retrieval-Augmented Generation (RAG)
- Local LLM inference using Ollama
- Wikipedia knowledge search
- ArXiv research paper search
- Custom document retrieval using FAISS
- FastAPI backend for scalable inference
- Streamlit frontend for interactive chat
- LangSmith tracing support

---

# System Architecture

```
User (Streamlit UI)
        │
        ▼
FastAPI Backend
        │
        ▼
LangChain Agent
        │
 ┌──────┼─────────────┐
 ▼      ▼             ▼
Wikipedia   ArXiv    RAG Retriever
 Tool        Tool     (FAISS)
                       │
                       ▼
                Web Documentation
                       │
                       ▼
                Ollama LLM (Mistral)
                       │
                       ▼
                Final Response
```

---

# Technologies Used

### AI / LLM Stack
- LangChain
- Ollama
- Mistral LLM
- nomic-embed-text embeddings

### Retrieval System
- FAISS Vector Database
- Recursive Character Text Splitter
- Web Document Loader

### Backend
- FastAPI
- Pydantic

### Frontend
- Streamlit

### Observability
- LangSmith

---

# Agent Tools

The agent dynamically selects the appropriate tool depending on the user query.

### Wikipedia Tool
Fetches factual information from Wikipedia.

Example queries:
```
Who invented transformers in AI?
What is reinforcement learning?
```

### ArXiv Tool
Searches research papers from ArXiv.

Example queries:
```
Latest research on large language models
Diffusion models research papers
```

### LangSmith Documentation Retriever
Uses RAG to retrieve information from LangSmith documentation.

---

# Project Structure

```
langchain-ollama-agent
│
├── backend
│   ├── agent.py
│   └── server.py
│
├── frontend
│   └── app.py
│
├── requirements.txt
└── README.md
```

---

# Installation

## 1 Install Ollama

Download and install Ollama:

https://ollama.com

Verify installation:

```
ollama --version
```

---

## 2 Pull Required Models

```
ollama pull mistral
ollama pull nomic-embed-text
```

---

## 3 Clone Repository

```
git clone https://github.com/Arjun-Nikam/langchain-ollama-agent.git
cd langchain-ollama-agent
```

---

## 4 Install Dependencies

```
pip install -r requirements.txt
```

---

## 5 Setup Environment Variables

Create a `.env` file:

```
LANGCHAIN_API_KEY=your_langsmith_api_key
```

---

# Running the Application

### Start Backend

```
uvicorn backend.server:app --reload
```

Backend will run on:

```
http://127.0.0.1:8000
```

---

### Start Frontend

```
streamlit run frontend/app.py
```

Streamlit UI will open in your browser.

---

# Example Queries

```
What is LangSmith?
Explain reinforcement learning
Recent research on large language models
Who developed the transformer architecture?
```

---

# Learning Outcomes

This project demonstrates:

- Building AI agents using LangChain
- Multi-tool reasoning agents
- Retrieval Augmented Generation (RAG)
- Local LLM deployment with Ollama
- Vector database retrieval using FAISS
- Backend API integration with FastAPI
- AI application frontend using Streamlit

---

# Future Improvements

Possible extensions:

- Memory-enabled agents
- Multi-agent systems
- Vector databases like Chroma or Pinecone
- Web search tools
- Document upload for custom knowledge bases
- Streaming responses
- Docker deployment

---

# License

This project is open-source and available under the MIT License.
