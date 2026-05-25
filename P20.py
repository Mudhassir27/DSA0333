# TF-IDF Information Retrieval
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
documents = [
    "Python is a programming language",
    "Machine learning uses Python",
    "Artificial Intelligence is growing"
]
query = input("Enter search query: ")
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(documents + [query])
similarity = cosine_similarity(tfidf_matrix[-1], tfidf_matrix[:-1])
print("\nDocument Rankings:\n")
for i, score in enumerate(similarity[0]):
    print("Document", i+1, "Score:", score)
