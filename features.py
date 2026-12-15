import pandas as pd
from check import check_citation

CASES_FILE = "eval/cases_50.tsv"

cases = pd.read_csv(CASES_FILE, sep="\t", dtype=str, encoding="utf-8").fillna("")
cases.columns = cases.columns.str.strip().str.upper()

rows = []
for _, c in cases.iterrows():
    r = check_citation(c["QUOTE"], c["CLAIMED_REF"] or None)
    rows.append({
        "id": c["ID"], "type": c["TYPE"], "best_ref": r["best_ref"],
        "score": r["score"], "coverage": r["coverage"], "gap": r["gap"],
    })   

    out = pd.DataFrame(rows)
out.to_csv("eval/features.csv", index=False)

out["group"] = out["type"].where(out["type"] == "fabricated", "real")
print(out.groupby("group")[["score", "coverage", "gap"]].agg(["min", "median", "max"]).round(2).T)
print("\nFabricated cases:")
print(out[out["type"] == "fabricated"][["id", "best_ref", "score", "coverage", "gap"]].to_string(index=False))
print("\nSaved to eval/features.csv")