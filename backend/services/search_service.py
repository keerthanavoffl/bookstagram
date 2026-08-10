import re

from database import books_collection
from exceptions.custom_exceptions import DatabaseException


def search_books(query: str, limit: int = 20):
    try:
        books = list(
            books_collection.find(
                {
                    "$or": [
                        {
                            "title": {
                                "$regex": re.escape(query),
                                "$options": "i"
                            }
                        },
                        {
                            "author": {
                                "$regex": re.escape(query),
                                "$options": "i"
                            }
                        },
                        {
                            "category": {
                                "$regex": re.escape(query),
                                "$options": "i"
                            }
                        }
                    ]
                },
                {"_id": 0}
            ).limit(limit)
        )

        return books

    except Exception as e:
        raise DatabaseException(str(e))