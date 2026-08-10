from fastapi import HTTPException


def validate_book_title(title: str):
    if title is None:
        raise HTTPException(
            status_code=400,
            detail="Book title is required."
        )

    title = title.strip()

    if len(title) == 0:
        raise HTTPException(
            status_code=400,
            detail="Book title cannot be empty."
        )

    if len(title) > 150:
        raise HTTPException(
            status_code=400,
            detail="Book title is too long."
        )

    return title