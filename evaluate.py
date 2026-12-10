import pandas as pd
from check import check_citation


EXPECTED = {
    # type:          (verdict,           wording)
    "exact":         ("correct",         "exact"),
    "exact_no_ref":  ("found",           "exact"),
    "paraphrase":    ("correct",         "altered"),
    "wrong_ref":     ("wrong reference", "exact"),
    "fabricated":    ("No match found",  None),   # wording doesn't matter
    "edge_repeated": ("correct",         "exact"),
}


cases = pd.read_csv("eval/cases_50.tsv", sep="\t", dtype=str, encoding="utf-8-sig").fillna("")
rows = []
for _, c in cases.iterrows():
    r = check_citation(c["QUOTE"], c["CLAIMED_REF"])
    want_verdict, want_wording = EXPECTED[c["TYPE"]]
    ok = r["verdict"] == want_verdict and (want_wording is None or r["wording"] == want_wording)
    rows.append({
        "id": c["ID"],
        "type": c["TYPE"],
        "expected": want_verdict,
        "got": r["verdict"],
        "wording": r["wording"],
        "true_ref": c["TRUE_REF"],
        "best_ref": r["best_ref"],
        "score": r["score"],
        "ok": ok,
    })

out = pd.DataFrame(rows)
out.to_csv("eval/results.csv", index=False)
print(out[~out["ok"]].to_string(index=False))  # the failures
print("\nAccuracy by type:")
print(out.groupby("type")["ok"].agg(correct="sum", total="count"))
print(f"\nOverall: {out['ok'].sum()}/{len(out)}")
real = out[out["type"] != "fabricated"]["score"]
fake = out[out["type"] == "fabricated"]["score"]
print(f"Lowest real score: {real.min():.3f}   highest fabricated score: {fake.max():.3f}")