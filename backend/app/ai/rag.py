from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class SimpleRAG:
    def __init__(self, docs: list[str]):
        self.vectorizer = TfidfVectorizer(stop_words="french")
        self.docs = docs
        self.X = self.vectorizer.fit_transform(docs)

    def ask(self, query: str):
        qv = self.vectorizer.transform([query])
        sims = cosine_similarity(qv, self.X)[0]
        idx = sims.argmax()
        return {"context": self.docs[idx], "similarity": float(sims[idx])}
