import sys
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


FILE = sys.argv[1] if len(sys.argv) > 1 else "eval/results.csv"
COLUMNS = sys.argv[2] if len(sys.argv) > 2 else "score"

df = pd.read_csv(FILE, dtype={"true_ref": str, "best_ref":str})
fake = df[df["type"] == "fabricated"][COLUMNS]
real = df[df["type"] != "fabricated"][COLUMNS]

rows = []
for cut in np.round(np.arange(0.0, 1.001, 0.02), 2):
    caught = int((fake < cut).sum())
    kept = int((real >= cut).sum())

    rows.append({"cutoff": cut, "fake_caught": caught, "real_kept": kept, "total_right": caught + kept})

sweep = pd.DataFrame(rows)
print(sweep[sweep["cutoff"] >= 0.4].to_string(index=False))


best = sweep.loc[sweep["total_right"].idxmax()]
print(f"\nBest cut-off on these {len(df)} cases: {best['cutoff']:.2f} "
      f"({int(best['fake_caught'])}/{len(fake)} fake caught, {int(best['real_kept'])}/{len(real)} real quotes kept)")

plt.figure(figsize=(7, 4))
plt.plot(sweep["cutoff"], sweep["fake_caught"] / len(fake) * 100, label="Fake quotes caught (%)")
plt.plot(sweep["cutoff"], sweep["real_kept"] / len(real) * 100, label="Real quotes kept (%)")
plt.xlabel(f"Cut-off on {COLUMNS}")
plt.ylabel("% of cases")
plt.title(f"Every cut-off on {COLUMNS} trades one error for another")
plt.legend()
plt.grid(alpha=0.3)
out = f"eval/sweep_{COLUMNS}.png"
plt.savefig(out, dpi=150, bbox_inches="tight")
print(f"Chart saved to {out}")
