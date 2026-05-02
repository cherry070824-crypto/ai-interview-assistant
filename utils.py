from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_score(answer, keywords):
    text = " ".join(keywords)

    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform([answer, text])

    similarity = cosine_similarity(vectors[0:1], vectors[1:2])
    return round(similarity[0][0] * 100, 2)


def find_missing_keywords(answer, keywords):
    answer_words = set(answer.lower().split())
    missing = [word for word in keywords if word not in answer_words]
    return missing