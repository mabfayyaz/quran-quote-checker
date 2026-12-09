import re
import sys
from rapidfuzz import fuzz, process, utils
from hybrid import hybrid_search, df

TEXT_BY_REF = dict(zip(df["ref"], df["english"]))
MATCH_CUTOFF = 0.5
EXACT_CUTOFF = 0.9

def parse_ref(ref):
    m = re.fullmatch(r"\s*(\d{1,3})\s*[:.]\s*(\d{1,3})\s*", str(ref or ""))
    return f"{int(m[1])}:{int(m[2])}" if m else None

def check_citation(quote, ref=None):
    results = hybrid_search(quote, k=5)
    top = results[0]
    claimed = parse_ref(ref)

    if top["score"] < MATCH_CUTOFF:
        verdict = "No match found"
    elif not ref:
        verdict = "found"
    elif claimed == top["ref"]:
        verdict = "correct"
    elif claimed in TEXT_BY_REF and TEXT_BY_REF[claimed] == top["english"]:
        verdict = "correct"
    else:
        verdict = "wrong reference"

    letter = fuzz.partial_ratio(quote, top["english"], processor=utils.default_process)/100
    return {
        "verdict": verdict,
        "claimed_ref": claimed,
        "best_ref": top["ref"],
        "score": top["score"],
        "wording": "exact" if letter >= EXACT_CUTOFF else "altered",
        "candidates": results,
    }

if __name__ == "__main__":
    quote = sys.argv[1] if len(sys.argv) > 1 else "no compulsion in religion"
    ref = sys.argv[2] if len(sys.argv) > 2 else None
    r = check_citation(quote, ref)
    print(f"Verdict: {r['verdict']}   wording: {r['wording']}   score: {r['score']}")
    print(f"Claimed: {r['claimed_ref']}   best match: {r['best_ref']}")

    for c in r["candidates"]:
        print(f"  {c['ref']:>8}  {c['score']:.3f}  {c['english'][:70]}")
          
                                                                             
                                                                            