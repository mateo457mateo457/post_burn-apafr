"""Figure 8: median leaf and stem length by days post burn, top 12 species."""
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("data/processed/postburn.csv", parse_dates=["Date", "BurnDate"])
df["DPB_calc"] = (df["Date"] - df["BurnDate"]).dt.days
df = df[df["DPB_calc"] >= 0]
df["Bin"] = (df["DPB_calc"] // 30) * 30

top = df["Species"].value_counts().head(12).index

fig, axes = plt.subplots(4, 3, figsize=(11, 11), sharex=True)
for ax, sp in zip(axes.flat, top):
    g = df[df["Species"] == sp].groupby("Bin")
    ax.plot(g["LeafLength"].median(), marker="o", ms=3, color="seagreen", label="Leaf")
    ax.plot(g["StemLength"].median(), marker="o", ms=3, color="saddlebrown", label="Stem")
    ax.set_title(sp, fontsize=9, style="italic")
    ax.set_xlim(0, 700)
for ax in axes[-1]:
    ax.set_xlabel("Days post burn")
for ax in axes[:, 0]:
    ax.set_ylabel("Median length")
axes.flat[0].legend(fontsize=8)
fig.tight_layout()
fig.savefig("figures/Figure_8_growth_over_time.png", dpi=200)
plt.show()