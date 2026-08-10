from database import books_collection

count = books_collection.count_documents({})

print("Connected Successfully!")
print("Books:", count)

book = books_collection.find_one()

print(book)