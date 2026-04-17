from django.urls import path
from .views import (
    get_books,
    get_book_detail,
    rag_search,
    ask_question,
    recommend_books,
    book_insights
)

urlpatterns = [
    # 📚 Book APIs
    path('books/', get_books),
    path('books/<int:id>/', get_book_detail),

    # 🤖 AI / RAG APIs
    path('ask/', ask_question),
    path('rag-search/', rag_search),  # optional but useful

    # 📊 Insights & Recommendations
    path('recommend/<int:id>/', recommend_books),
    path('insights/<int:id>/', book_insights),
]