from pydantic import BaseModel
from typing import Optional


class Book(BaseModel):
    book_id: str
    title: str
    author: str
    cover_image: Optional[str] = None
    description: Optional[str] = None
    category: Optional[str] = None
    published_year: Optional[str] = None
    average_rating: Optional[str] = None