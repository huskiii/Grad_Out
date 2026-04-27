"""
used to embed datasets and save to a file to be used by the recommender system similarity search.
embeds unsw courses, jobs and testimonials
usage: python3 util/data_embedder.py testimonial util/testimonial.csv
"""

import sys
import pandas as pd
import pickle
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import TfidfVectorizer

nltk.download("stopwords")
nltk.download("punkt_tab")

stop_words = set(stopwords.words("english"))
ps = PorterStemmer()

# file config
FILE_TYPE = sys.argv[1]
INPUT_CSV = sys.argv[2]
OUTPUT_FILE = f"{INPUT_CSV}_vectors.pkl"

if FILE_TYPE == "testimonial":
    ID_COLUMN = "id"
    TEXT_COLUMNS = ["testimonial", "degree", "career"]
elif FILE_TYPE == "courses":
    ID_COLUMN = "id"
    TEXT_COLUMNS = ["code", "name", "faculty", "level", "terms", "delivery", "prerequisites", "overview"]
elif FILE_TYPE == "activity":
    ID_COLUMN = "id"
    TEXT_COLUMNS = ["title", "description", "type"]

# load data
df = pd.read_csv(INPUT_CSV)


# clean data and concatenate
def preprocess_text(text):
    text = text.lower()  # lower case
    tokens = word_tokenize(text)
    tokens = [word for word in tokens if word not in stop_words]  # remove stopwords
    tokens = [ps.stem(word) for word in tokens]  # stem words
    return " ".join(tokens)


df["text"] = df[TEXT_COLUMNS].fillna("").agg(" ".join, axis=1)
df["text"] = df["text"].apply(preprocess_text)

# vectorise
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df["text"])  # shape: (n_records, n_features)

# map IDs to vectors
id_vector_map = {str(row[ID_COLUMN]): X[i].toarray()[0] for i, row in df.iterrows()}

# save vectors to a flat file for app
with open(OUTPUT_FILE, "wb") as f:
    pickle.dump({"vectorizer": vectorizer, "vectors": id_vector_map}, f)

print(f"Vectorised {len(id_vector_map)} {INPUT_CSV}. Saved to {OUTPUT_FILE}")
