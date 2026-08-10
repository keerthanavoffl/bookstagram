from fastapi import APIRouter

from services.recommendation_service import recommend_books
from utils.validators import validate_book_title

router = APIRouter(
    prefix="/recommend",
    tags=["Recommendation"]
)


@router.get("/")
def recommend(book: str):
    return recommend_books(book)

    books = recommend_books(title)

    return {
        "success": True,
        "count": len(books),
        "data": books
    }