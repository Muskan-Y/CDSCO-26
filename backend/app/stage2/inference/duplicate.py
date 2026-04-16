from sklearn.metrics.pairwise import cosine_similarity

def is_duplicate(text1, text2, vectorizer):
    v = vectorizer.transform([text1, text2])
    return cosine_similarity(v)[0][1] > 0.9