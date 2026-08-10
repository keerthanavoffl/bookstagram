from pymongo import MongoClient
from pymongo.errors import PyMongoError

from config import settings

try:

    client = MongoClient(
        settings.MONGODB_URI,
        serverSelectionTimeoutMS=5000
    )

    client.admin.command("ping")

    print("MongoDB Connected")

except PyMongoError as e:

    print(f"MongoDB Connection Error : {e}")

    raise

db = client[settings.DATABASE_NAME]

books_collection = db[settings.COLLECTION_NAME]