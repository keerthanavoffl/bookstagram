from database import books_collection

from exceptions.custom_exceptions import (
    BookNotFoundException,
    DatabaseException
)

from recommender import get_recommendations


def recommend_books(
    book_title: str,
    limit: int = 10
):

    try:

        books = list(
            books_collection.find(
                {},
                {
                    "_id": 0
                }
            )
        )


        if not books:
            raise DatabaseException(
                "No books found"
            )


        search_title = book_title.lower().strip()


        exists = False


        for book in books:

            title = book.get(
                "title",
                ""
            ).lower()


            if search_title in title:
                exists = True
                break



        if not exists:
            raise BookNotFoundException()



        recommendations = get_recommendations(
            book_title,
            books,
            limit
        )


        return {
            "success": True,
            "count": len(recommendations),
            "data": recommendations
        }



    except BookNotFoundException:
        raise


    except Exception as e:

        raise DatabaseException(
            str(e)
        )