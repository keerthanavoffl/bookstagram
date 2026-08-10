from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes.books import router as books_router
from routes.search import router as search_router
from routes.recommend import router as recommend_router

from exceptions.custom_exceptions import (
    BookNotFoundException,
    DatabaseException,
    RecommendationException
)

from exceptions.handlers import (
    book_not_found_handler,
    database_exception_handler,
    recommendation_exception_handler,
    generic_exception_handler
)

app = FastAPI(
    title="Bookstagram API",
    description="AI Powered Book Recommendation System",
    version="1.0.0"
)

# -------------------------------
# CORS
# -------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # Change to frontend URL in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------
# Exception Handlers
# -------------------------------

app.add_exception_handler(
    BookNotFoundException,
    book_not_found_handler
)

app.add_exception_handler(
    DatabaseException,
    database_exception_handler
)

app.add_exception_handler(
    RecommendationException,
    recommendation_exception_handler
)

app.add_exception_handler(
    Exception,
    generic_exception_handler
)

# -------------------------------
# Routes
# -------------------------------

app.include_router(books_router)
app.include_router(search_router)
app.include_router(recommend_router)

# -------------------------------
# Home
# -------------------------------

@app.get("/")
def home():
    return {
        "success": True,
        "message": "Welcome to Bookstagram API",
        "version": "1.0.0",
        "status": "Running"
    }

# -------------------------------
# Health Check
# -------------------------------

@app.get("/health")
def health():
    return {
        "success": True,
        "status": "Healthy"
    }