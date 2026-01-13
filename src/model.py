from sklearn.feature_extraction.text import TfidfVectorizer
from scipy.sparse import hstack

def build_tfidf_features(text_team1, text_team2, max_features=5000):
    # TF-IDF for team1
    vec_team1 = TfidfVectorizer(
        max_features=max_features,
        ngram_range=(1, 2),
        stop_words="english"
    )

    # TF-IDF for team2
    vec_team2 = TfidfVectorizer(
        max_features=max_features,
        ngram_range=(1, 2),
        stop_words="english"
    )

    # Fit-transform texts
    X1 = vec_team1.fit_transform(text_team1)
    X2 = vec_team2.fit_transform(text_team2)

    # Concatenate features
    X = hstack([X1, X2])

    return X, vec_team1, vec_team2
