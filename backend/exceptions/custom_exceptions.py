class BookNotFoundException(Exception):
    def __init__(self, message="Book not found"):
        self.message = message


class DatabaseException(Exception):
    def __init__(self, message="Database Error"):
        self.message = message


class RecommendationException(Exception):
    def __init__(self, message="Recommendation Error"):
        self.message = message