
import numpy as np
import pandas as pd

df = pd.read_csv("eval/features.csv", dtype={"best_ref": str})
fake = df["type"] == "fabricated"

results = []
for s in np.round(np.arange(0.40, 0.91, 0.02), 2):
    for c in np.round(np.arange(0.0, 1.01, 0.05), 2):
        flagged = (df["score"] < s) | (df["coverage"] < c)   # flagged = "not found"
        caught = int((flagged & fake).sum())
        kept = int((~flagged & ~fake).sum())
        results.append({"score_cut": s, "coverage_cut": c,
                        "fakes_caught": caught, "real_kept": kept, "right": caught + kept})

res = pd.DataFrame(results).sort_values(["right", "real_kept"], ascending=False)
print("Top 10 rules:")
print(res.head(10).to_string(index=False))

score_only = res[res["coverage_cut"] == 0].iloc[0]
print(f"\nBest with score alone:      score < {score_only['score_cut']:.2f}  ->  "
      f"{int(score_only['fakes_caught'])}/{fake.sum()} fakes caught, {int(score_only['real_kept'])}/{(~fake).sum()} real kept")
best = res.iloc[0]
print(f"Best with score + coverage: score < {best['score_cut']:.2f} or coverage < {best['coverage_cut']:.2f}  ->  "
      f"{int(best['fakes_caught'])}/{fake.sum()} fakes caught, {int(best['real_kept'])}/{(~fake).sum()} real kept")