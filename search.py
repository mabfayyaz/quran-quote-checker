import sys
from rapidfuzz import process, fuzz, utils
from load_data import load_quran


df = load_quran()
verses = df["english"].tolist() 

def search(quote, k=5, scorer= fuzz.token_set_ratio):
    """Search for the most similar verses to the given quote.

    Parameters:
    quote (str): The quote to search for.
    k (int): The number of top matches to return. Default is 5.
    scorer (function): The scoring function to use for similarity. Default is fuzz.token_sort_ratio."""

    matches = process.extract(quote, verses, scorer= scorer, limit=k, processor= utils.default_process)
    return [
    {"ref": df.loc[i, "ref"], "score": round(score, 1), "english": text}
    for text, score, i in matches]

if __name__ == "__main__":
    quote = " ".join(sys.argv[1:]) or "no compulsion in religion"
    for r in search(quote):
        print(f"{r['ref']:>8} ({r['score']:>5}): {r['english'][:90]}")
