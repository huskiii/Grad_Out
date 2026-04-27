from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

nltk.download("stopwords")
nltk.download("punkt_tab")

stop_words = set(stopwords.words("english"))
ps = PorterStemmer()


def preprocess_text(text):
    """Clean natural language data - uses the same preprocessing applied to create the vector store"""
    text = text.lower()  # lower case
    tokens = word_tokenize(text)
    tokens = [word for word in tokens if word not in stop_words]  # remove stopwords
    tokens = [ps.stem(word) for word in tokens]  # stem words
    return " ".join(tokens)


def recommend_by_text(user_input: str | dict, id_vector_map: dict, vectorizer, top_k: int):
    """Processes user data and performs a vector search to return the top k relevant vectors"""
    if not id_vector_map:
        return []

    if type(user_input) == dict:  # recommender case
        raw_text = " ".join(str(v) for v in user_input.values() if v)
        text = preprocess_text(raw_text)
    elif type(user_input) == str:  # search string case
        text = preprocess_text(user_input)

    # print(user_input)

    user_vec = vectorizer.transform([text])

    ids = list(id_vector_map.keys())
    vectors = np.array(list(id_vector_map.values()))  # shape (n_records, n_features)

    scores = cosine_similarity(user_vec, vectors).flatten()

    # print(vectors)

    if type(user_input) == dict:  # recommender case
        top_indices = scores.argsort()[::-1][:top_k]
    elif type(user_input) == str:  # search string case
        top_indices = scores.argsort()[::-1]

    return [{"id": ids[i], "score": float(scores[i])} for i in top_indices if float(scores[i]) != 0.0]
