# 📚 Book AI Document Intelligence Platform

A full-stack AI-powered system that processes book data and enables intelligent querying using a Retrieval-Augmented Generation (RAG) pipeline.

---

## 🚀 Objective

To build a full-stack web application that:

- Collects book data using automation  
- Stores and manages it in a backend  
- Generates AI-based insights  
- Supports intelligent question-answering  
- Exposes functionality via REST APIs  
- Provides a simple and interactive frontend  

---

## 🧠 Key Features

### 📚 Backend (Django REST Framework)
- GET all books  
- GET book details  
- Recommend related books  
- POST API for AI-based question answering  
- RAG-based search and response generation  

---

### 🤖 AI & RAG Pipeline

This project implements a complete Retrieval-Augmented Generation system:

1. **Embedding Generation**  
   - Sentence Transformers used to convert text into vectors  

2. **Similarity Search**  
   - FAISS used for efficient vector search  

3. **Context Retrieval**  
   - Relevant book chunks retrieved based on query  

4. **Answer Generation**  
   - Local LLM (LM Studio) generates contextual answers  

---

### 📊 AI Insight Generation

The system generates multiple insights:

- ✅ Summary of books  
- ✅ Genre classification  
- ✅ Recommendation logic ("If you like X, you'll like Y")  

---

### 💻 Frontend (ReactJS)

- 📖 Dashboard (Book Listing)
- 🔍 Book Detail View
- 💬 Q&A Interface (Chat system)
- 📊 Insight display (summary, genre, recommendations)

---

## 🛠 Tech Stack

| Layer | Technology |
|------|-----------|
| Backend | Django REST Framework |
| Frontend | ReactJS |
| Database | SQLite |
| Vector DB | FAISS |
| AI Model | LM Studio (Local LLM) |
| Embeddings | Sentence Transformers |
| Automation | Python |

---

## 📂 Project Structure
book-ai-rag-system/
├── backend/
├── frontend/
├── screenshots/
├── README.md
└── .gitignore


---

## 🔗 API Endpoints

### 📚 Books
- `GET /api/books/` → List all books  
- `GET /api/books/<id>/` → Book details  

### 🤖 AI
- `POST /api/ask/` → Ask questions about books  
- `GET /api/rag-search/?q=` → Semantic search  

### 📊 Insights
- `GET /api/insights/<id>/` → Summary + Genre + Recommendations  
- `GET /api/recommend/<id>/` → Related books  

---

## 📸 Screenshots

### 📖 Dashboard
![Dashboard](screenshots/dashboard.png)

### 💬 Chat Interface
![Chat](screenshots/chat.png)

### 📊 Book Insights
![Insights](screenshots/insights.png)

---

## ⚙️ Setup Instructions

### 🔹 Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py runserver


## 📸 Screenshots

### 📖 Dashboard
![Dashboard](screenshots/dashboard.png)

### 💬 Chat Interface
![Chat](screenshots/chat.png)

### 📊 Book Insights
![Insights](screenshots/insights.png)