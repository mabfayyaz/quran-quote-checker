from pathlib import Path
import numpy as np
from sentence_transformers import SentenceTransformer
from load_data import load_quran


MODEL = "all-MiniLM-L6-v2"
OUT = Path(__file__).parent / "data" / "verse_embeddings.npy"

df = load_quran()
model = SentenceTransformer(MODEL)
emb = model.encode(
    df["english"].to_list(),
    batch_size=64,
    normalize_embeddings=True,
    show_progress_bar=True
)
np.save(OUT, emb)
print("Saved", emb.shape, " to", OUT)