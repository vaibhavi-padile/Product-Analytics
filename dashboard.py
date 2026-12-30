"""Builds images/dashboard.png from the CSVs. Run from the repo root."""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

f = pd.read_csv("data/funnel.csv")
r = pd.read_csv("data/retention.csv").pivot(index="cohort", columns="week_no", values="users")
pct = r.div(r[0], axis=0).iloc[:, 1:] * 100

fig = plt.figure(figsize=(14, 11))
grid = fig.add_gridspec(2, 2, height_ratios=[1, 1.35], hspace=.3, wspace=.25)
fig.suptitle("Product Analytics Dashboard", fontsize=18, fontweight="bold")

ax = fig.add_subplot(grid[0, 0])
top = f.users.max()
ax.barh(f.name, f.users, left=(top - f.users) / 2, color="#3b6fb6")
for i, row in f.iterrows():
    ax.text(top / 2, i + .52, f"{row.users:,}  ({row.pct_of_first:.1f}% of viewers)", ha="center", fontsize=9)
ax.set_ylim(3.75, -.5); ax.set_xticks([]); ax.spines[["top", "right", "bottom", "left"]].set_visible(False)
ax.set_title("GA4 ordered purchase funnel")

ax = fig.add_subplot(grid[0, 1])
bars = ax.bar(["Gate 30", "Gate 40"], [19.02, 18.20], color=["#3b6fb6", "#d9822b"])
ax.bar_label(bars, fmt="%.2f%%"); ax.set_ylim(0, 23); ax.spines[["top", "right"]].set_visible(False)
ax.set_title("Cookie Cats A/B test: day-7 retention")
ax.text(.5, .94, "-0.82 points, 95% CI -1.33 to -0.31, p = 0.0016", transform=ax.transAxes, ha="center", fontsize=9)

ax = fig.add_subplot(grid[1, :])
im = ax.imshow(pct, cmap="Blues", aspect="auto", vmin=0, vmax=6)
ax.set_xticks(range(pct.shape[1]), pct.columns); ax.set_yticks(range(len(pct)), pct.index)
for i in range(len(pct)):
    for j in range(pct.shape[1]):
        v = pct.iat[i, j]
        if pd.notna(v):
            ax.text(j, i, f"{v:.1f}", ha="center", va="center", fontsize=8, color="white" if v > 3.5 else "black")
ax.set_xlabel("Weeks since first visit"); ax.set_ylabel("First-visit week")
ax.set_title("GA4 weekly retention (%), new users")
fig.colorbar(im, ax=ax, pad=.01)
fig.savefig("images/dashboard.png", dpi=130, bbox_inches="tight")
