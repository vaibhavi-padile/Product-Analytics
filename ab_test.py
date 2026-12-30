"""Cookie Cats A/B test: gate at level 30 (control) vs level 40.
Usage: python ab_test.py cookie_cats.txt"""
import sys
import numpy as np
import pandas as pd
from scipy import stats

df = pd.read_csv(sys.argv[1])

print("Rows:", len(df), "| duplicate users:", df.userid.duplicated().sum(),
      "| missing values:", df.isna().sum().sum())
print("Zero rounds but marked retained:",
      ((df.sum_gamerounds == 0) & (df.retention_1 | df.retention_7)).sum())
print("Largest game-round counts:", df.sum_gamerounds.nlargest(3).tolist())

counts = df.version.value_counts()
print("\nGroup sizes:", counts.to_dict())
print(f"Sample ratio mismatch p-value (vs 50/50): {stats.chisquare(counts.values).pvalue:.4f}")

for metric in ["retention_1", "retention_7"]:
    g = df.groupby("version")[metric].agg(["sum", "count", "mean"])
    a, b = g.loc["gate_30"], g.loc["gate_40"]
    diff = b["mean"] - a["mean"]
    se = np.sqrt(sum(r["mean"] * (1 - r["mean"]) / r["count"] for r in (a, b)))
    pooled = (a["sum"] + b["sum"]) / (a["count"] + b["count"])
    z = diff / np.sqrt(pooled * (1 - pooled) * (1 / a["count"] + 1 / b["count"]))
    print(f"\n{metric}: gate_30 {a['mean']:.2%}, gate_40 {b['mean']:.2%}")
    print(f"  difference {diff*100:.2f} points, 95% CI "
          f"[{(diff-1.96*se)*100:.2f}, {(diff+1.96*se)*100:.2f}], p = {2*stats.norm.sf(abs(z)):.4f}")

rounds = [df.loc[df.version == v, "sum_gamerounds"] for v in ("gate_30", "gate_40")]
print("\nMedian rounds:", [r.median() for r in rounds],
      f"| Mann-Whitney p = {stats.mannwhitneyu(*rounds).pvalue:.3f}")
