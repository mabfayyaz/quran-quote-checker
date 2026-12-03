import pandas as pd
from search import search

cases = pd.read_csv("eval/cases.csv")
rows = []

for _,c in cases.iterrows():
    results = search(c["QUOTE"])
    top = results[0]
    rows.append({
        "id": c["ID"],
        "type": c["TYPE"],
        "true_ref": c["TRUE_REF"],
        "top_ref": top["ref"],
        "top_score": top["score"],
        "in_top1": top["ref"] == c["TRUE_REF"],
        "in_top5": c["TRUE_REF"] in [r["ref"] for r in results],
    })

out = pd.DataFrame(rows)
print(out.to_string(index=False))
real = out[out["type"] != "fabricated"]
print("\nTop-1 accuracy (real quotes):", round(real["in_top1"].mean(), 2))
print("\nTop-5 accuracy (real quotes):", round(real["in_top5"].mean(), 2))
print("Top scores for fabricated quotes:", out[out["type"] == "fabricated"]
["top_score"].to_list())