import sys
from pathlib import Path
import numpy as np
from rapidfuzz import process, fuzz, utils
from sentence_transformers import SentenceTransformer
from load_data import load_quran


DATA = Path(__file__).parent / "data"
MODEL = "all-MiniLM-L6-v2"

df = load_quran()
verses = df["english"].tolist()
emb = np.load(DATA / "verse_embeddings.npy")
model = SentenceTransformer(MODEL)

def hybrid_search(quote, k=5, pool=20, w_fuzzy= 0.5):
    """Return the k best verses, scored by letters
    (fuzzy) and meaning (semantic)>"""
    q = model.encode(quote,
                     normalize_embeddings=True)
    semantic = emb @ q 
    # cosine similarity is in [-1, 1]

    top_semantic = np.argsort(-semantic)[:pool]
    top_fuzzy = process.extract(quote, verses,
                                scorer = fuzz.token_set_ratio,
                                processor = utils.default_process,
                                limit = pool)
    candidates = set(top_semantic) | {i for _, _, i in top_fuzzy}

    rows = []
    for i in candidates:
        f = fuzz.token_set_ratio(quote, verses[i], processor = utils.default_process)/100

        s = max(float(semantic[i]), 0.0)
        rows.append({
            "ref": df.iloc[i]["ref"],
            "score": round(w_fuzzy* f + (1 - w_fuzzy) * s, 3), 
            "fuzzy": round(f,2),
            "semantic": round(s,2),
            "english": verses[i],
        })
        rows.sort(key = lambda r: r["score"], reverse = True)
    return rows[:k]

if __name__ == "__main__":
    quote = " ".join(sys.argv[1:]) or "God does not burden a soul more than it can bear"
    for r in hybrid_search(quote):
        print(f"{r['ref']:>8}  {r['score']:.3f}  (fuzzy {r['fuzzy']}, meaning {r['semantic']})  {r['english'][:70]}")
         