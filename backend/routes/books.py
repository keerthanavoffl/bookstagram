from fastapi import APIRouter

from services.book_service import (
    get_all_books,
    get_book_by_id
)

router = APIRouter(
    prefix="/books",
    tags=["Books"]
)


@router.get("/")
def fetch_books(limit: int = 100):
    return {
        "success": True,
        "count": limit,
        "data": get_all_books(limit)
    }


@router.get("/{book_id}")
def fetch_book(book_id: str):
    book = get_book_by_id(book_id)

    if not book:
        return {
            "success": False,
            "message": "Book not found"
        }

    return {
        "success": True,
        "data": book
    }