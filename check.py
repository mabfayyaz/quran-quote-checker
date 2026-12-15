import re
import sys
from rapidfuzz import fuzz, utils
from hybrid import hybrid_search, df
from signals import coverage

TEXT_BY_REF = dict(zip(df["ref"], df["english"]))
MATCH_CUTOFF = 0.50     # below this score = not found. Set from tune.py on Wednesday.
COVERAGE_CUTOFF = 0.0   # below this coverage = not found. 0.0 = switched off. Set from tune.py.
EXACT_CUTOFF = 90       # letter-match score (0-100) needed to call the wording exact


def parse_ref(ref):
    """Turn '2:255', '2 : 255' or '2.255' into '2:255'. Anything else gives None."""
    m = re.fullmatch(r"\s*(\d{1,3})\s*[:.]\s*(\d{1,3})\s*", str(ref or ""))
    return f"{int(m[1])}:{int(m[2])}" if m else None


def check_citation(quote, ref=None):
    results = hybrid_search(quote, k=5)
    top = results[0]
    claimed = parse_ref(ref)
    cov = coverage(quote, top["english"])
    gap = top["score"] - results[1]["score"]

    if top["score"] < MATCH_CUTOFF or cov < COVERAGE_CUTOFF:
        verdict = "not found"
    elif not ref:
        verdict = "found"
    elif claimed == top["ref"]:
        verdict = "correct"
    elif claimed in TEXT_BY_REF and TEXT_BY_REF[claimed] == top["english"]:
        verdict = "correct"  # the same wording appears in more than one verse
    else:
        verdict = "wrong reference"

    letters = fuzz.partial_ratio(quote, top["english"], processor=utils.default_process)
    return {
        "verdict": verdict,
        "claimed_ref": claimed,
        "best_ref": top["ref"],
        "score": top["score"],
        "coverage": round(cov, 2),
        "gap": round(gap, 3),
        "wording": "exact" if letters >= EXACT_CUTOFF else "altered",
        "candidates": results,
    }


if __name__ == "__main__":
    # usage: python check.py "quote" 2:255
    quote = sys.argv[1]
    ref = sys.argv[2] if len(sys.argv) > 2 else None
    r = check_citation(quote, ref)
    print(f"Verdict: {r['verdict']}   wording: {r['wording']}   score: {r['score']}   "
          f"coverage: {r['coverage']}   gap: {r['gap']}")
    print(f"Claimed: {r['claimed_ref']}   best match: {r['best_ref']}")
    for c in r["candidates"]:
        print(f"  {c['ref']:>8}  {c['score']:.3f}  {c['english'][:70]}")