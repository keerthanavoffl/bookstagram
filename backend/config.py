import os
from dotenv import load_dotenv

load_dotenv()


class Settings:

    MONGODB_URI = os.getenv("MONGODB_URI")

    DATABASE_NAME = os.getenv("DATABASE_NAME", "bookstagram")

    COLLECTION_NAME = os.getenv("COLLECTION_NAME", "books")

    FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:5173")

    HOST = os.getenv("HOST", "0.0.0.0")

    PORT = int(os.getenv("PORT", 8000))


settings = Settings()