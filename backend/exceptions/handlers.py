from fastapi import Request
from fastapi.responses import JSONResponse

from exceptions.custom_exceptions import (
    BookNotFoundException,
    DatabaseException,
    RecommendationException
)


async def book_not_found_handler(
    request: Request,
    exc: BookNotFoundException
):
    return JSONResponse(
        status_code=404,
        content={
            "success": False,
            "message": exc.message
        }
    )


async def database_exception_handler(
    request: Request,
    exc: DatabaseException
):
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "message": exc.message
        }
    )


async def recommendation_exception_handler(
    request: Request,
    exc: RecommendationException
):
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "message": exc.message
        }
    )


async def generic_exception_handler(
    request: Request,
    exc: Exception
):
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "message": str(exc)
        }
    )