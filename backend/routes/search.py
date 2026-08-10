from fastapi import APIRouter

from services.search_service import search_books
from utils.validators import validate_book_title

router = APIRouter(
    prefix="/search",
    tags=["Search"]
)


@router.get("/")
def search(query: str):
    validate_book_title(query)

    books = search_books(query)

    return {
        "success": True,
        "count": len(books),
        "data": books
    }