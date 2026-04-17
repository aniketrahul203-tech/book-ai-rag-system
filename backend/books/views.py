from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Book
from .serializers import BookSerializer
from .rag import query_books, generate_answer


# =========================
# 📚 BOOK APIs
# =========================

# ✅ GET all books
@api_view(['GET'])
def get_books(request):
    books = Book.objects.all()
    serializer = BookSerializer(books, many=True)
    return Response(serializer.data)


# ✅ GET single book
@api_view(['GET'])
def get_book_detail(request, id):
    try:
        book = Book.objects.get(id=id)
        serializer = BookSerializer(book)
        return Response(serializer.data)
    except Book.DoesNotExist:
        return Response({"error": "Book not found"}, status=404)


# =========================
# 🤖 AI / RAG APIs
# =========================

# 🔥 MAIN Q&A API (RAG)
@api_view(['POST'])
def ask_question(request):
    question = request.data.get('question')

    if not question:
        return Response({"error": "Question required"}, status=400)

    try:
        answer = generate_answer(question)
        return Response({
            "question": question,
            "answer": answer
        })
    except Exception as e:
        return Response({
            "error": "AI failed",
            "details": str(e)
        }, status=500)


# ✅ RAG Search (optional debug/search API)
@api_view(['GET'])
def rag_search(request):
    query = request.GET.get('q', '')

    if not query:
        return Response({"error": "Query required"}, status=400)

    results = query_books(query)

    return Response({
        "query": query,
        "results": results
    })


# =========================
# 📊 INSIGHTS APIs
# =========================

# ✅ Recommendation API
@api_view(['GET'])
def recommend_books(request, id):
    try:
        book = Book.objects.get(id=id)
        results = query_books(book.title)

        return Response({
            "book": book.title,
            "recommendations": results[:5]
        })
    except Book.DoesNotExist:
        return Response({"error": "Book not found"}, status=404)


# =========================
# 🧠 HELPER FUNCTIONS
# =========================

def generate_summary(text):
    if not text:
        return "No description available"
    return text[:120] + "..."


def classify_genre(text):
    if not text:
        return "Unknown"

    text = text.lower()

    if "love" in text or "romance" in text:
        return "Romance"
    elif "war" in text or "history" in text:
        return "History"
    elif "mystery" in text or "detective" in text:
        return "Mystery"
    elif "science" in text or "technology" in text:
        return "Science"
    elif "fantasy" in text:
        return "Fantasy"

    return "General"


# =========================
# 🔥 FINAL INSIGHTS API (IMPORTANT)
# =========================

@api_view(['GET'])
def book_insights(request, id):
    try:
        book = Book.objects.get(id=id)

        recommendations = query_books(book.title)

        return Response({
            "title": book.title,
            "summary": generate_summary(book.description),
            "genre": classify_genre(book.description),
            "recommendations": recommendations[:3]  # 👈 important for frontend
        })

    except Book.DoesNotExist:
        return Response({"error": "Book not found"}, status=404)