from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def build_recommendation_model(books):

    texts = []

    for book in books:

        title = str(book.get("title", ""))
        author = str(book.get("author", ""))
        category = str(book.get("category", ""))
        description = str(book.get("description", ""))


        # Feature weighting
        text = (
            (title + " ") * 5 +
            (author + " ") * 3 +
            (category + " ") * 3 +
            description
        )


        texts.append(text)



    vectorizer = TfidfVectorizer(
        stop_words="english",
        max_features=15000,
        ngram_range=(1,2)
    )


    tfidf_matrix = vectorizer.fit_transform(texts)


    return vectorizer, tfidf_matrix



def get_recommendations(
    book_title,
    books,
    limit=10
):

    titles = [
        book.get("title","").lower()
        for book in books
    ]


    # exact match
    try:
        index = titles.index(
            book_title.lower()
        )

    except ValueError:

        # partial search fallback
        matches = [
            i for i,title in enumerate(titles)
            if book_title.lower() in title
        ]

        if not matches:
            return []

        index = matches[0]



    vectorizer, tfidf_matrix = build_recommendation_model(
        books
    )


    similarity_scores = cosine_similarity(
        tfidf_matrix[index],
        tfidf_matrix
    )[0]



    similar_books = sorted(
        list(enumerate(similarity_scores)),
        key=lambda x:x[1],
        reverse=True
    )



    recommendations=[]


    for idx,score in similar_books:


        # skip itself
        if idx == index:
            continue


        book = books[idx].copy()


        # remove very weak matches
        if score < 0.15:
            continue


        book["similarity_score"] = round(
            float(score),
            3
        )


        recommendations.append(book)



        if len(recommendations) == limit:
            break



    return recommendations