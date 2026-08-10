from database import books_collection
from exceptions.custom_exceptions import DatabaseException


def get_all_books(limit: int = 100):
    try:
        books = list(
            books_collection.find(
                {},
                {"_id": 0}
            ).limit(limit)
        )

        return books

    except Exception as e:
        raise DatabaseException(str(e))


def get_book_by_id(book_id: str):
    try:
        book = books_collection.find_one(
            {"book_id": book_id},
            {"_id": 0}
        )

        return book

    except Exception as e:
        raise DatabaseException(str(e))