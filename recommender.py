from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel

def create_similarity_matrix(df):
    summaries = df["summary"].fillna("").astype(str)

    tfidf = TfidfVectorizer(stop_words="english")
    tfidf_matrix = tfidf.fit_transform(summaries)

    return linear_kernel(tfidf_matrix, tfidf_matrix)

def recommend_books(title, df, sim_matrix, top_n=5):
    if title not in df["title"].values:
        return []

    idx = df.index[df["title"] == title][0]

    scores = list(enumerate(sim_matrix[idx]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)
    scores = scores[1: top_n + 1]

    indices = [i[0] for i in scores]
    return df["title"].iloc[indices].tolist()
