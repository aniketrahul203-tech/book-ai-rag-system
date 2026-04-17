# books/rag.py

import os
import django
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
from .ai import ask_ai

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from .models import Book

# Load model
model = SentenceTransformer('all-MiniLM-L6-v2')


def build_index():
    books = Book.objects.all()

    texts = []
    for book in books:
        texts.append(f"{book.title}. {book.description}")

    if not texts:
        return None, None

    embeddings = model.encode(texts)

    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(np.array(embeddings))

    return index, texts


def query_books(query):
    index, texts = build_index()

    if index is None:
        return ["No data available"]

    query_embedding = model.encode([query])
    D, I = index.search(np.array(query_embedding), k=3)

    results = [texts[i] for i in I[0]]
    return results


# 🔥 FINAL AI ANSWER
def generate_answer(query):
    results = query_books(query)

    if not results:
        return "No relevant books found."

    # take top 3 results
    results = results[:3]

    # clean context (VERY IMPORTANT)
    cleaned = []
    for r in results:
        text = str(r)
        cleaned.append(text[:300])  # limit size

    context = "\n\n".join(cleaned)

    # 🔥 AI Prompt
    prompt = f"""
    You are a book recommendation assistant.

    Use the context below to answer the question.

    Context:
    {context}

    Question:
    {query}

    Give a helpful, human-like answer.
    """

    return ask_ai(prompt)